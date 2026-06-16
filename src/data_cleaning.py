import pandas as pd

# Load Dataset
df = pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")

print("===== BEFORE CLEANING =====")
print(df.info())

# Convert TotalCharges to numeric
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

print("\n===== AFTER CLEANING =====")
print(df.info())

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())