import geopandas as gpd
import pandas as pd
import os

input_file = "data/raw/dehradun_retail_osm.geojson"
output_file = "data/processed/stores.csv"

os.makedirs("data/processed", exist_ok=True)

# Load dataset
data = gpd.read_file(input_file)

print("Dataset loaded successfully!")
print("Total records:", len(data))

# Convert coordinates
if data.crs is None:
    data = data.set_crs("EPSG:4326")
else:
    data = data.to_crs("EPSG:4326")

points = data.geometry.representative_point()

# Extract latitude and longitude
data["latitude"] = points.y
data["longitude"] = points.x

# Create CSV
clean_data = pd.DataFrame({
    "store_name": data["name"] if "name" in data.columns else "",
    "category": data["shop"] if "shop" in data.columns else "",
    "amenity": data["amenity"] if "amenity" in data.columns else "",
    "latitude": data["latitude"],
    "longitude": data["longitude"]
})

clean_data = clean_data.dropna(
    subset=["latitude", "longitude"]
)

clean_data = clean_data.drop_duplicates()

clean_data.to_csv(output_file, index=False)

print("CSV created successfully!")
print(clean_data.head())
print("Total cleaned records:", len(clean_data))