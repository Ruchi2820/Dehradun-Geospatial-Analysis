import pandas as pd
from math import radians, sin, cos, sqrt, atan2
import os

# Load store data
df = pd.read_csv("data/processed/store_clusters.csv")

# Remove rows with missing coordinates
df = df.dropna(subset=["latitude", "longitude"])
df = df.reset_index(drop=True)

# Function to calculate distance in metres
def calculate_distance(lat1, lon1, lat2, lon2):

    earth_radius = 6371000

    lat1 = radians(lat1)
    lon1 = radians(lon1)
    lat2 = radians(lat2)
    lon2 = radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        sin(dlat / 2) ** 2
        + cos(lat1) * cos(lat2)
        * sin(dlon / 2) ** 2
    )

    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    return earth_radius * c


# Check nearby store pairs
results = []

for i in range(len(df)):

    for j in range(i + 1, len(df)):

        store1 = df.iloc[i]
        store2 = df.iloc[j]

        distance = calculate_distance(
            store1["latitude"],
            store1["longitude"],
            store2["latitude"],
            store2["longitude"]
        )

        if distance <= 500:

            results.append({
                "store_1": store1.get("store_name", "Store 1"),
                "store_2": store2.get("store_name", "Store 2"),
                "distance_meters": round(distance, 2),
                "cluster_1": store1.get("cluster", -1),
                "cluster_2": store2.get("cluster", -1),
                "potential_overlap": "Yes"
            })


# Save results
os.makedirs("data/processed", exist_ok=True)

result_df = pd.DataFrame(results)

output_file = "data/processed/cannibalization_results.csv"

result_df.to_csv(output_file, index=False)

print("Cannibalization proximity analysis completed!")

print("Total stores:", len(df))
print("Nearby store pairs:", len(result_df))

print("Results saved at:", output_file)

print("\nFirst five results:")
print(result_df.head())