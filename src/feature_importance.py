import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# Load Dataset
df = pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Cleaning
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

df = df.dropna()

# Remove Customer ID
df = df.drop("customerID", axis=1)

# Encode Target
df["Churn"] = df["Churn"].map({
    "No": 0,
    "Yes": 1
})

# One Hot Encoding
df = pd.get_dummies(df, drop_first=True)

# Features & Target
X = df.drop("Churn", axis=1)
y = df["Churn"]

# Random Forest
model = RandomForestClassifier(random_state=42)

model.fit(X, y)

# Feature Importance
importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\n===== TOP 10 IMPORTANT FEATURES =====\n")

print(importance.head(10))