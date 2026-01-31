import pandas as pd

# Load dataset (absolute path for now)
file_path = r"C:\Users\asus\Desktop\insurance_claim_fraud_detection\data\raw\insurance_claims.xlsx"
df = pd.read_excel(file_path)

print("Initial Shape:", df.shape)

# ✅ Duplicate Check (NEW - Professional Practice)
duplicates = df.duplicated().sum()
print("Duplicate rows:", duplicates)

if duplicates > 0:
    df = df.drop_duplicates()
    print("Duplicates removed. New shape:", df.shape)


# 1. Handle Missing Values

# authorities_contacted has missing values → fill with 'Unknown'
df['authorities_contacted'] = df['authorities_contacted'].fillna('Unknown')


# 2. Target Variable Encoding

# fraud_reported: Y -> 1, N -> 0
df['fraud_reported'] = df['fraud_reported'].map({'Y': 1, 'N': 0})


# 3. Check After Cleaning

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nTarget variable distribution:")
print(df['fraud_reported'].value_counts())


# 4. Save Cleaned Data

output_path = r"C:\Users\asus\Desktop\insurance_claim_fraud_detection\data\processed\insurance_claims_cleaned.csv"
df.to_csv(output_path, index=False)

print("\n✅ Cleaned dataset saved successfully!")
print("Saved at:", output_path)
