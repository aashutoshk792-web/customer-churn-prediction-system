import pandas as pd

# Load Dataset
df = pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Convert TotalCharges to Numeric
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

print("Rows Before Cleaning:", df.shape)

# Remove Missing Values
df = df.dropna()

print("Rows After Cleaning:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())