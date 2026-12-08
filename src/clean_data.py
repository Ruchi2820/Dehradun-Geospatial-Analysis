import pandas as pd

# Load original dataset
df = pd.read_csv("data/processed/stores.csv")

# Remove duplicate records
df = df.drop_duplicates(
    subset=["latitude", "longitude"]
).copy()

# Clean text columns
for col in ["store_name", "category", "amenity"]:
    df[col] = df[col].fillna("").astype(str).str.strip()

# Preserve unnamed locations
df["store_name"] = df["store_name"].replace(
    "", "Unnamed OSM feature"
)

# Use category or amenity where available
df["final_category"] = df["category"]

df.loc[
    df["final_category"] == "",
    "final_category"
] = df["amenity"]

df["final_category"] = df["final_category"].replace(
    "", "Unknown"
)

# Save cleaned dataset
df.to_csv(
    "data/processed/clean_stores.csv",
    index=False
)

print("Data cleaning completed!")
print("Total records:", len(df))
print("\nCategory counts:")
print(df["final_category"].value_counts())

print("\nSaved: data/processed/clean_stores.csv")