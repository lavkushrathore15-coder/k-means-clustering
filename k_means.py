# Import libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.cluster import KMeans

# Load Iris dataset
iris = load_iris()
X = iris.data[:, [0, 2]]   # Using Sepal Length and Petal Length

# Apply K-Means clustering
kmeans = KMeans(n_clusters=3, random_state=0)
kmeans.fit(X)

# Get cluster labels
labels = kmeans.labels_

# Get centroids
centroids = kmeans.cluster_centers_

# Plot clusters
plt.scatter(X[:,0], X[:,1], c=labels, cmap='viridis')

# Plot centroids
plt.scatter(centroids[:,0], centroids[:,1], 
            s=200, c='red', marker='X')

# Labels
plt.xlabel("Sepal Length")
plt.ylabel("Petal Length")
plt.title("K-Means Clustering on Iris Dataset")

plt.show()