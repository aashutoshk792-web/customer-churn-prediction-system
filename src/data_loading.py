import pandas as pd

# Dataset Load Karna
df = pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# First 5 Rows
print("===== FIRST 5 ROWS =====")
print(df.head())

# Dataset Shape
print("\n===== DATASET SHAPE =====")
print(df.shape)

print("\n===== DATASET INFO =====")
print(df.info())

print("\n===== DATASET DESCRIPTION =====")
print(df.describe())