
import numpy as np

def assign_clusters(X, centroids):
    X = np.asarray(X, dtype=float)
    c = np.asarray(centroids, dtype=float)
    distances = np.sum((X[:, None, :] - c[None, :, :])**2, axis=2)
    return np.argmin(distances, axis=1)

def update_centroids(X, labels, old_centroids):
    X = np.asarray(X, dtype=float)
    labels = np.asarray(labels)
    c = np.array(old_centroids, dtype=float, copy=True)

    for i in range(len(c)):
        group = X[labels == i]
        if len(group) > 0:
            c[i] = group.mean(axis=0)

    return c

def compute_wcss(X, labels, centroids):
    X = np.asarray(X, dtype=float)
    labels = np.asarray(labels, dtype=int)
    c = np.asarray(centroids, dtype=float)
    return float(np.sum((X - c[labels])**2))

def kmeans_manual(X, initial_centroids, max_iter=100):
    if max_iter < 1:
        raise ValueError

    c = np.array(initial_centroids, dtype=float, copy=True)

    for _ in range(max_iter):
        labels = assign_clusters(X, c)
        new = update_centroids(X, labels, c)
        if np.allclose(new, c):
            c = new
            break
        c = new

    return assign_clusters(X, c), c
