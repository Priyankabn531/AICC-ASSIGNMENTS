from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

# Load dataset
data = load_breast_cancer()
X = data.data
y = data.target

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Store accuracy
k_values = range(1, 16)
euclidean_acc = []
manhattan_acc = []

# Try different K values
for k in k_values:
    # Euclidean distance
    knn_eu = KNeighborsClassifier(n_neighbors=k, metric='euclidean')
    knn_eu.fit(X_train, y_train)
    y_pred_eu = knn_eu.predict(X_test)
    euclidean_acc.append(accuracy_score(y_test, y_pred_eu))
    
    # Manhattan distance
    knn_ma = KNeighborsClassifier(n_neighbors=k, metric='manhattan')
    knn_ma.fit(X_train, y_train)
    y_pred_ma = knn_ma.predict(X_test)
    manhattan_acc.append(accuracy_score(y_test, y_pred_ma))

# Print results
print("K   Euclidean   Manhattan")
for i in range(len(k_values)):
    print(f"{k_values[i]}   {euclidean_acc[i]:.2f}       {manhattan_acc[i]:.2f}")

# Plot Accuracy vs K
plt.plot(k_values, euclidean_acc, marker='o', label='Euclidean')
plt.plot(k_values, manhattan_acc, marker='s', label='Manhattan')
plt.xlabel("K Value")
plt.ylabel("Accuracy")
plt.title("Accuracy vs K")
plt.legend()
plt.show()
