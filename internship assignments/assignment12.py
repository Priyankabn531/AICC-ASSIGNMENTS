# House Price Predictor

import numpy as np
from sklearn.linear_model import LinearRegression

# Dataset: House size (sq ft) vs Price
house_size = np.array([[500], [800], [1000], [1200], [1500]])
price = np.array([100000, 150000, 200000, 250000, 300000])

# Train Linear Regression model
model = LinearRegression()
model.fit(house_size, price)

# Predict price for a new house
new_size = np.array([[1100]])
predicted_price = model.predict(new_size)

# Print dataset
print("House Sizes:", house_size.flatten())
print("Prices:", price)

print("\nNew House Size:", new_size[0][0], "sq ft")
print("Predicted Price:", int(predicted_price[0]))
