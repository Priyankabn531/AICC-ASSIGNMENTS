# Dataset Detective

import pandas as pd

# Create a sample dataset
data = {
    "Name": ["Ravi", "Sita", "Arun", "Meena", "John"],
    "Math": [85, 92, 78, 88, None],
    "Science": [90, 95, 70, None, 80],
    "English": [75, 85, 72, 80, 78]
}

df = pd.DataFrame(data)

# Display top rows
print("Top Rows of Dataset:\n")
print(df.head())

# Find colum
