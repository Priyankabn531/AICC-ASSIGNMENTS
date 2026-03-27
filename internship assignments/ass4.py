import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Step 1: Create dataset manually
data = {
    'Hours Studied': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Sleep Hours': [7, 6, 6, 5, 7, 8, 5, 6, 7, 8],
    'Previous Score': [50, 55, 60, 65, 70, 75, 80, 85, 90, 95],
    'Final Score': [52, 57, 63, 67, 72, 78, 82, 87, 92, 96]
}

df = pd.DataFrame(data)

print("Dataset:\n", df)

# Step 2: Identify features and label
X = df[['Hours Studied', 'Sleep Hours', 'Previous Score']]
y = df['Final Score']

# Step 3: Train-test split (70-30)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Step 4: Train Linear Regression model
model = LinearRegression()
model.fit(X_train, y_train)

# Step 5: Predictions
y_pred = model.predict(X_test)

# Step 6: Evaluation
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\nPredictions:", y_pred)
print("\nMAE:", mae)
print("MSE:", mse)
print("R2 Score:", r2)
