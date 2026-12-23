
import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

def fit_kmeans(X, k, random_state=42):
    return KMeans(
        n_clusters=k,
        random_state=random_state,
        n_init=10
    ).fit(X)

def evaluate_clusters(X, labels):
    return float(silhouette_score(X, labels))

def summarize_clusters(data, labels):
    df = data.drop(columns=["Customer_ID"], errors="ignore").copy()
    df["Cluster"] = np.asarray(labels)
    return df.groupby("Cluster").mean(numeric_only=True)
