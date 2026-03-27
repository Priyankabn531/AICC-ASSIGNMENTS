# Data Doctor - Data Cleaning Example

import pandas as pd

# Creating a sample dataset with issues
data = {
    "Name": ["Ravi", "Sita", "Arun", "Sita", "Meena", None],
    "City": ["Delhi", "Mumbai", "delhi", "Mumbai", "Chennai", "Delhi"],
    "Marks": [85, 90, None, 90, 75, 80]
}

df = pd.DataFrame(data)

print("Original Dataset:\n")
print(df)

# Handling missing values
df["Name"].fillna("Unknown", inplace=True)
df["Marks"].fillna(df["Marks"].mean(), inplace=True)

# Removing duplicate rows
df = df.drop_duplicates()

# Standardizing text (City names)
df["City"] = df["City"].str.title()

print("\nCleaned Dataset:\n")
print(df)
