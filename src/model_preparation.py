import pandas as pd

# Load Dataset
df = pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Clean TotalCharges
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

df = df.dropna()

# Remove Customer ID
df = df.drop("customerID", axis=1)

# Convert Target Variable
df["Churn"] = df["Churn"].map({
    "No": 0,
    "Yes": 1
})

# Convert Categorical Columns
df = pd.get_dummies(df, drop_first=True)

print("Dataset Shape:")
print(df.shape)

print("\nFirst 5 Rows:")
print(df.head())