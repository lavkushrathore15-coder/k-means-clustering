k-means clustering:
               K-Means Clustering is an unsupervised learning algorithm used to divide a dataset into K distinct groups..

To find optimal k value:
              Using Elbow method
              <img width="571" height="455" alt="image" src="https://github.com/user-attachments/assets/b4caecfa-495d-45ea-aa78-de9853af5282" />

Algorithm:
step1: Choose the number of clusters K.
step2: Randomly initialize K centroids.
step3: Assign each data point to the nearest centroid.
step4: Recalculate the centroid by taking the mean of all points in the cluster.
step5: Repeat steps 3 and 4 until centroids stop changing (convergence).


procedure(flow of centroid towards the datapoints):
Process:
Step 1 – Initialization
          Randomly select K centroids.
Step 2 – Assignment
          Each data point is assigned to the nearest centroid.
Step 3 – Update
          The centroid is recalculated as the mean of all points in the cluster.
Step 4 – Repeat
          Steps 2 and 3 repeat until:

Centroids stop changing, or
Maximum iterations are reached.
