import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
file_path = r"C:\Users\asus\Desktop\insurance_claim_fraud_detection\data\processed\insurance_claims_cleaned.csv"
df = pd.read_csv(file_path)


# 1. Fraud Distribution

fraud_counts = df['fraud_reported'].value_counts()
print("Fraud Distribution:\n", fraud_counts)

fraud_counts.plot(kind='bar')
plt.title("Fraud vs Non-Fraud Claims")
plt.xlabel("Fraud Reported (0 = No, 1 = Yes)")
plt.ylabel("Number of Claims")
plt.show()


# 2. Fraud by Incident Severity

severity_fraud = pd.crosstab(df['incident_severity'], df['fraud_reported'])
print("\nFraud by Incident Severity:\n", severity_fraud)

severity_fraud.plot(kind='bar', stacked=True)
plt.title("Fraud by Incident Severity")
plt.xlabel("Incident Severity")
plt.ylabel("Count")
plt.show()


# 3. Fraud by Number of Vehicles

vehicles_fraud = pd.crosstab(df['number_of_vehicles_involved'], df['fraud_reported'])
print("\nFraud by Vehicles Involved:\n", vehicles_fraud)

vehicles_fraud.plot(kind='bar', stacked=True)
plt.title("Fraud by Vehicles Involved")
plt.xlabel("Number of Vehicles")
plt.ylabel("Count")
plt.show()
