import pandas as pd

df = pd.read_csv("data/processed/stores.csv")

print("FIRST 5 RECORDS:")
print(df.head())

print("\nDATASET SHAPE:")
print(df.shape)

print("\nCOLUMN NAMES:")
print(df.columns)

print("\nMISSING VALUES:")
print(df.isnull().sum())

print("\nDATA INFORMATION:")
print(df.info())