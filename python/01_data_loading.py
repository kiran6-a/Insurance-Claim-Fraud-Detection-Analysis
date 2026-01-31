import pandas as pd

file_path = r"C:\Users\asus\Desktop\insurance_claim_fraud_detection\data\raw\insurance_claims.xlsx"

df = pd.read_excel(file_path)

print("✅ Dataset loaded successfully")
print("Rows & Columns:", df.shape)

print("\n📌 Columns:")
print(df.columns.tolist())

print("\n📊 First 5 rows:")
print(df.head())

print("\nℹ️ Dataset Info:")
print(df.info())

print("\n❗ Missing values:")
print(df.isnull().sum())
