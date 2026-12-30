"""Tests for tracker.py (parser, price formats, history, alert logic)."""
import sys
from pathlib import Path

import pytest

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT))

import tracker  # noqa: E402

FIXTURE = (PROJECT / "fixtures" / "product.html").read_text(encoding="utf-8")


@pytest.mark.parametrize(
    "text,expected",
    [
        ("EGP 1,299.00", 1299.0),
        ("1,299.00 EGP", 1299.0),
        ("$ 12.50", 12.5),
        ("950", 950.0),
        ("2,499.00", 2499.0),
        ("Price: 79.99", 79.99),
    ],
)
def test_parse_price_formats(text, expected):
    assert tracker.parse_price(text) == expected


@pytest.mark.parametrize("bad", ["", None, "free", "0", "-10"])
def test_parse_price_rejects_bad_values(bad):
    with pytest.raises(ValueError):
        tracker.parse_price(bad)


def test_parse_fixture():
    product = tracker.parse_product(FIXTURE)
    assert product["product_id"] == "SKU-4821"
    assert product["title"] == "Wireless Noise-Cancelling Headphones"
    assert product["price"] == 1299.0
    assert product["currency"] == "EGP"
    assert product["in_stock"] is True


def test_parse_missing_price_raises():
    with pytest.raises(ValueError, match="price element"):
        tracker.parse_product("<html><body><h1>No price</h1></body></html>")


def test_out_of_stock_detection():
    html = FIXTURE.replace("In stock", "Out of stock")
    assert tracker.parse_product(html)["in_stock"] is False


def test_history_append_and_reload(tmp_path):
    path = tmp_path / "history.csv"
    row = {"run_date": "2026-12-01", "product_id": "SKU-1", "title": "X", "price": "100.00", "currency": "EGP", "in_stock": "true", "source": "fixture"}
    tracker.append_history(path, row)
    tracker.append_history(path, {**row, "run_date": "2026-12-02", "price": "90.00"})
    history = tracker.load_history(path)
    assert len(history) == 2
    assert history[-1]["price"] == "90.00"


def test_alert_on_large_drop():
    hist = [{"price": "1299.00"}, {"price": "1200.00"}]
    result = tracker.check_alert(hist, 1000.0, threshold_pct=10, target=None)
    assert result["alert"] is True
    assert result["drop_pct"] == pytest.approx(16.67, abs=0.01)


def test_no_alert_on_small_drop():
    hist = [{"price": "1000.00"}]
    result = tracker.check_alert(hist, 970.0, threshold_pct=10, target=None)
    assert result["alert"] is False


def test_alert_on_target_even_without_big_drop():
    hist = [{"price": "1000.00"}]
    result = tracker.check_alert(hist, 990.0, threshold_pct=10, target=995.0)
    assert result["alert"] is True
    assert "target" in result["reason"]


def test_first_observation_never_alerts():
    result = tracker.check_alert([], 500.0, threshold_pct=10, target=600.0)
    assert result["alert"] is False
    assert result["drop_pct"] is None
