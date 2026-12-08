import pandas as pd
import numpy as np
from sklearn.cluster import DBSCAN

# Load cleaned dataset
df = pd.read_csv("data/processed/clean_stores.csv")

# Select latitude and longitude
coordinates = df[["latitude", "longitude"]].to_numpy()

# Convert coordinates into radians
coordinates_rad = np.radians(coordinates)

# DBSCAN parameters
earth_radius = 6371000
radius_meters = 500

dbscan = DBSCAN(
    eps=radius_meters / earth_radius,
    min_samples=5,
    metric="haversine",
    algorithm="ball_tree"
)

# Perform clustering
df["cluster"] = dbscan.fit_predict(coordinates_rad)

# Save results
df.to_csv(
    "data/processed/store_clusters.csv",
    index=False
)

# Display results
clusters = set(df["cluster"])
clusters.discard(-1)

print("DBSCAN completed successfully!")
print("Total locations:", len(df))
print("Number of clusters:", len(clusters))
print("Noise locations:", (df["cluster"] == -1).sum())

print("\nCluster-wise store count:")
print(df[df["cluster"] != -1]["cluster"].value_counts().sort_index())

print("\nSaved: data/processed/store_clusters.csv")