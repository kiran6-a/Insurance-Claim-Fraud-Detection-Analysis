import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

# Load data
file_path = r"C:\Users\asus\Desktop\insurance_claim_fraud_detection\data\processed\insurance_claims_features.csv"
df = pd.read_csv(file_path)

X = df.drop('fraud_reported', axis=1)
y = df['fraud_reported']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)


# 1. FEATURE SCALING

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)


# 2. IMPROVED LOGISTIC REGRESSION

lr_balanced = LogisticRegression(
    max_iter=3000,
    class_weight='balanced'
)

lr_balanced.fit(X_train_scaled, y_train)
y_pred_lr = lr_balanced.predict(X_test_scaled)

print("\n Improved Logistic Regression")
print("Accuracy:", accuracy_score(y_test, y_pred_lr))
print(confusion_matrix(y_test, y_pred_lr))
print(classification_report(y_test, y_pred_lr))


# 3. TUNED RANDOM FOREST

rf_tuned = RandomForestClassifier(
    n_estimators=300,
    max_depth=12,
    min_samples_split=5,
    min_samples_leaf=3,
    class_weight='balanced',
    random_state=42
)

rf_tuned.fit(X_train, y_train)
y_pred_rf = rf_tuned.predict(X_test)

print("\n uned Random Forest")
print("Accuracy:", accuracy_score(y_test, y_pred_rf))
print(confusion_matrix(y_test, y_pred_rf))
print(classification_report(y_test, y_pred_rf))
