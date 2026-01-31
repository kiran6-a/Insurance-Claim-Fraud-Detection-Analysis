import pandas as pd
from sklearn.preprocessing import LabelEncoder

# Load cleaned data
file_path = r"C:\Users\asus\Desktop\insurance_claim_fraud_detection\data\processed\insurance_claims_cleaned.csv"
df = pd.read_csv(file_path)

print("Initial shape:", df.shape)


# 1. Drop ID & Date Columns

drop_cols = [
    'policy_number',
    'policy_bind_date',
    'incident_date',
    'incident_location'
]

df = df.drop(columns=drop_cols)
print("After dropping columns:", df.shape)


# 2. Encode Categorical Features

label_encoders = {}
categorical_cols = df.select_dtypes(include='object').columns

for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    label_encoders[col] = le

print("Encoded categorical columns:", list(categorical_cols))


# 3. Split Features & Target

X = df.drop('fraud_reported', axis=1)
y = df['fraud_reported']

print("Features shape:", X.shape)
print("Target shape:", y.shape)


# 4. Save Feature Dataset

output_path = r"C:\Users\asus\Desktop\insurance_claim_fraud_detection\data\processed\insurance_claims_features.csv"
df.to_csv(output_path, index=False)

print("✅ Feature-engineered dataset saved!")
print("Saved at:", output_path)
