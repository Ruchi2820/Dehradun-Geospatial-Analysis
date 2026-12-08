import pandas as pd
import folium
import os
from branca.element import Element

# 1. Load DBSCAN results
df = pd.read_csv("data/processed/store_clusters.csv")

# 2. Check required columns
required = ["latitude", "longitude", "cluster"]

for col in required:
    if col not in df.columns:
        raise ValueError(f"Missing column: {col}")

df = df.dropna(subset=["latitude", "longitude"])

# 3. Create Dehradun map
m = folium.Map(
    location=[30.3165, 78.0322],
    zoom_start=12,
    tiles="OpenStreetMap"
)

# 4. Cluster colours
colors = [
    "red", "blue", "green", "purple",
    "orange", "darkred", "cadetblue"
]

# 5. Add store locations
for _, row in df.iterrows():

    cluster = int(row["cluster"])

    if cluster == -1:
        color = "gray"
        cluster_name = "Noise"
    else:
        color = colors[cluster % len(colors)]
        cluster_name = f"Cluster {cluster}"

    store_name = row.get("store_name", "Store")
    category = row.get("category", "Not available")

    if pd.isna(store_name):
        store_name = "Unnamed Store"

    if pd.isna(category):
        category = "Not available"

    popup_text = f"""
    <b>Store:</b> {store_name}<br>
    <b>Category:</b> {category}<br>
    <b>Cluster:</b> {cluster_name}<br>
    <b>Latitude:</b> {row['latitude']}<br>
    <b>Longitude:</b> {row['longitude']}
    """

    folium.CircleMarker(
        location=[row["latitude"], row["longitude"]],
        radius=7,
        color=color,
        fill=True,
        fill_color=color,
        fill_opacity=0.8,
        popup=folium.Popup(popup_text, max_width=300),
        tooltip=str(store_name)
    ).add_to(m)

# 6. Cluster summary
cluster_values = df["cluster"].unique()
real_clusters = [x for x in cluster_values if x != -1]

noise_count = int((df["cluster"] == -1).sum())

summary = f"""
<div style="
position: fixed;
top: 10px;
right: 10px;
z-index: 9999;
background: white;
padding: 12px;
border: 2px solid #555;
border-radius: 8px;
font-size: 13px;
">
<h4>Dehradun Hotspot Analysis</h4>
<b>Total stores:</b> {len(df)}<br>
<b>Total clusters:</b> {len(real_clusters)}<br>
<b>Noise locations:</b> {noise_count}
</div>
"""

m.get_root().html.add_child(Element(summary))

# 7. Colour legend
legend = """
<div style="
position: fixed;
bottom: 30px;
left: 10px;
z-index: 9999;
background: white;
padding: 12px;
border: 2px solid grey;
border-radius: 8px;
">
<b>Map Legend</b><br>
<span style="color:blue;">●</span> Cluster locations<br>
<span style="color:gray;">●</span> Noise locations
</div>
"""

m.get_root().html.add_child(Element(legend))

# 8. Save map
os.makedirs("data/processed", exist_ok=True)

m.save("data/processed/dehradun_hotspot_map.html")

print("Professional map created successfully!")
print("Total stores:", len(df))
print("Total clusters:", len(real_clusters))
print("Noise locations:", noise_count)