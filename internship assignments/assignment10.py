# Build Your First Dataset

import pandas as pd

# Creating dataset
data = {
    "Study Hours": [1, 2, 3, 4, 5, 6],
    "Marks": [35, 40, 50, 60, 70, 85]
}

df = pd.DataFrame(data)

# Display dataset
print("Dataset:\n")
print(df)

# Identify features and labels
features = df["Study Hours"]
labels = df["Marks"]

print("\nFeature (Input): Study Hours")
print(features)

print("\nLabel (Output): Marks")
print(labels)

# Simple relationship prediction
print("\nRelationship Insight:")
print("As study hours increase, marks also increase.")
