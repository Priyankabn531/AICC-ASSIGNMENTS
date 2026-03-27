# Import libraries
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# -----------------------------
# Step 1: Create sample dataset
# -----------------------------
data = {
    'Annual Income (k$)': [15,15,16,16,17,18,19,20,21,22,25,30,35,40,45],
    'Spending Score (1-100)': [39,81,6,77,40,76,6,94,3,72,60,65,70,20,15]
}

df = pd.DataFrame(data)

print("Original Data:\n")
print(df)

# -----------------------------
# Step 2: Apply K-Means
# -----------------------------
kmeans = KMeans(n_clusters=3, random_state=0)

df['Cluster'] = kmeans.fit_predict(df)

# -----------------------------
# Step 3: Print Output
# -----------------------------
print("\nCluster Centers:\n", kmeans.cluster_centers_)

print("\nClustered Data:\n")
print(df)

# -----------------------------
# Step 4: Visualization
# -----------------------------
plt.scatter(df['Annual Income (k$)'], df['Spending Score (1-100)'], c=df['Cluster'])

plt.xlabel('Annual Income')
plt.ylabel('Spending Score')
plt.title('Customer Segmentation')

plt.show()
