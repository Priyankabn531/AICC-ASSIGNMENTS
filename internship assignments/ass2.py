import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# Step 1: Create dataset
data = {
    'Age': [19, 21, 20, 23, 31, 22, 35, 40, 60, 48],
    'Annual Income': [15, 16, 17, 18, 19, 20, 35, 40, 60, 80],
    'Spending Score': [39, 81, 6, 77, 40, 76, 6, 94, 3, 14]
}

df = pd.DataFrame(data)

print("Dataset:\n", df)

# Step 2: Select features (Income & Spending Score)
X = df[['Annual Income', 'Spending Score']]

# Step 3: Apply KMeans
kmeans = KMeans(n_clusters=3, random_state=0)
df['Cluster'] = kmeans.fit_predict(X)

# Step 4: Display centroids
print("\nCentroids:\n", kmeans.cluster_centers_)

# Step 5: Plot clusters
plt.scatter(df['Annual Income'], df['Spending Score'], c=df['Cluster'])
plt.scatter(kmeans.cluster_centers_[:, 0],
            kmeans.cluster_centers_[:, 1],
            marker='X', s=200)

plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.title("Customer Segments")
plt.show()
