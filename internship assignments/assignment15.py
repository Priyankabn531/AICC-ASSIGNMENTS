# Customer Segmentation using K-Means

import numpy as np
from sklearn.cluster import KMeans

# Sample dataset: [Age, Annual Income]
data = np.array([
    [22, 20000],
    [25, 22000],
    [45, 60000],
    [52, 65000],
    [23, 21000],
    [48, 62000]
])

# Apply K-Means clustering
kmeans = KMeans(n_clusters=2, random_state=0)
kmeans.fit(data)

# Cluster labels
labels = kmeans.labels_

print("Customer Data (Age, Income):")
print(data)

print("\nCluster Assignment:")
print(labels)
