#Import Libraries
from sklearn.datasets import fetch_california_housing
#----------------------------------------------------

# Load California housing data

housing = fetch_california_housing()

#X Data
X = housing.data
print('X Data is \n' , X[:10])
print('X shape is ' , X.shape)
print('X Features are \n' , housing.feature_names)

#y Data
y = housing.target
print('y Data is \n' , y[:10])
print('y shape is ' , y.shape)