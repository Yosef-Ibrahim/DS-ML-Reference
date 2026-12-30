"""Price tracker: parse a product page -> store price history -> alert on drops.

Default mode is offline: pass a saved HTML file with --html (or use --url for
a live page with requests). History is a CSV; a run appends one row and prints
an alert when the price falls by at least --threshold-pct or reaches --target.

Examples:
  python tracker.py --html fixtures/product.html --history data/price_history.csv
  python tracker.py --url https://example.com/product --history data/price_history.csv --threshold-pct 10 --target 1000
"""
from __future__ import annotations

import argparse
import csv
import json
import logging
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path

try:
    from bs4 import BeautifulSoup  # type: ignore

    BS4_AVAILABLE = True
except ImportError:  # parser needs bs4; keep import lazy so price tests run without it
    BS4_AVAILABLE = False

HISTORY_FIELDS = ["run_date", "product_id", "title", "price", "currency", "in_stock", "source"]


def parse_price(text: str) -> float:
    """Convert strings like 'EGP 1,299.00' or '$12.50' into 1299.0 / 12.5.

    Supports comma thousands separators and dot decimals. Raises ValueError if
    no valid positive number is found.
    """
    if text is None:
        raise ValueError("empty price text")
    cleaned = text.replace("\xa0", " ").strip()
    if re.search(r"-\s*\d", cleaned):
        raise ValueError(f"negative price: {text!r}")
    match = re.search(r"(\d[\d,\s]*\.\d{1,2}|\d[\d,\s]*)", cleaned)
    if not match:
        raise ValueError(f"no number found in price: {text!r}")
    number = re.sub(r"[,\s]", "", match.group(1))
    value = float(number)
    if value <= 0:
        raise ValueError(f"price must be positive: {text!r}")
    return value


def parse_product(html: str, source: str = "") -> dict:
    """Extract title, price, currency, stock, product_id from product HTML."""
    if not BS4_AVAILABLE:
        raise RuntimeError("beautifulsoup4 is not installed. Run: pip install beautifulsoup4")
    soup = BeautifulSoup(html, "html.parser")

    article = soup.select_one("[data-product-id]") or soup
    product_id = article.get("data-product-id", "unknown") if hasattr(article, "get") else "unknown"

    title_el = soup.select_one(".product__title") or soup.find("h1")
    title = title_el.get_text(" ", strip=True) if title_el else "unknown"

    price_el = soup.select_one(".price--current") or soup.select_one(".price")
    if price_el is None:
        raise ValueError("price element (.price--current or .price) not found on page")
    price_text = price_el.get_text(" ", strip=True)
    price = parse_price(price_text)

    currency = "EGP" if "EGP" in price_text.upper() else ("$" if "$" in price_text else "")

    stock_el = soup.select_one(".stock")
    stock_text = stock_el.get_text(" ", strip=True).lower() if stock_el else ""
    if stock_text:
        in_stock = any(word in stock_text for word in ["in stock", "available", "ships"])
    else:
        in_stock = True  # unknown -> assume purchasable, recorded for review

    return {
        "product_id": product_id,
        "title": title,
        "price": price,
        "currency": currency,
        "in_stock": in_stock,
        "source": source,
    }


def load_history(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def append_history(path: Path, row: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    exists = path.exists()
    with path.open("a", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=HISTORY_FIELDS)
        if not exists:
            writer.writeheader()
        writer.writerow({k: row.get(k, "") for k in HISTORY_FIELDS})


def check_alert(history_before: list[dict], new_price: float, threshold_pct: float, target: float | None) -> dict:
    """Return {'alert': bool, 'reason': str, 'drop_pct': float|None}."""
    previous = None
    for row in reversed(history_before):
        try:
            previous = float(row["price"])
            break
        except (KeyError, TypeError, ValueError):
            continue
    if previous is None:
        return {"alert": False, "reason": "first observation, no baseline", "drop_pct": None}

    drop_pct = (previous - new_price) / previous * 100 if previous > 0 else 0.0
    if new_price >= previous:
        reason = "price unchanged or higher"
        alert = bool(target is not None and new_price <= target)
        if alert:
            reason = f"price {new_price} is at or below target {target}"
        return {"alert": alert, "reason": reason, "drop_pct": round(drop_pct, 2)}

    reasons = []
    if drop_pct >= threshold_pct:
        reasons.append(f"dropped {drop_pct:.1f}% (threshold {threshold_pct}%)")
    if target is not None and new_price <= target:
        reasons.append(f"at or below target {target}")
    return {"alert": bool(reasons), "reason": "; ".join(reasons) or "drop below threshold", "drop_pct": round(drop_pct, 2)}


def fetch_html(url: str, timeout: int = 15) -> str:
    import requests  # imported lazily so offline mode needs no dependency

    response = requests.get(
        url,
        timeout=timeout,
        headers={"User-Agent": "Mozilla/5.0 (price-tracker demo; contact: youssefibrahimelisely@gmail.com)"},
    )
    response.raise_for_status()
    return response.text


def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s", datefmt="%H:%M:%S", stream=sys.stdout)
    parser = argparse.ArgumentParser(description="Track a product price from HTML or a URL.")
    src = parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--html", type=Path, help="path to a saved product HTML file")
    src.add_argument("--url", help="live product URL (needs requests + network)")
    parser.add_argument("--history", type=Path, default=Path("data/price_history.csv"), help="CSV history path")
    parser.add_argument("--threshold-pct", type=float, default=10.0, help="alert when price drops by this %% vs previous run")
    parser.add_argument("--target", type=float, default=None, help="alert when price <= target")
    parser.add_argument("--run-date", default=None, help="override run date (YYYY-MM-DD) for reproducible demo")
    args = parser.parse_args(argv)

    if args.html:
        if not args.html.exists():
            logging.error("HTML file not found: %s", args.html)
            return 1
        html = args.html.read_text(encoding="utf-8")
        source = str(args.html)
    else:
        try:
            html = fetch_html(args.url)
        except Exception as exc:  # network errors should fail loudly
            logging.error("fetch failed: %s", exc)
            return 1
        source = args.url

    try:
        product = parse_product(html, source=source)
    except ValueError as exc:
        logging.error("parse failed: %s", exc)
        return 1

    history_before = load_history(args.history)
    alert = check_alert(history_before, product["price"], args.threshold_pct, args.target)

    run_date = args.run_date or datetime.now(timezone.utc).date().isoformat()
    row = {
        "run_date": run_date,
        "product_id": product["product_id"],
        "title": product["title"],
        "price": f"{product['price']:.2f}",
        "currency": product["currency"],
        "in_stock": str(product["in_stock"]).lower(),
        "source": product["source"],
    }
    append_history(args.history, row)

    print(json.dumps({**product, "run_date": run_date, "alert": alert, "history_rows": len(history_before) + 1}, indent=2, ensure_ascii=False))
    if alert["alert"]:
        logging.warning("PRICE ALERT: %s — %s", product["title"], alert["reason"])
    else:
        logging.info("no alert: %s", alert["reason"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
