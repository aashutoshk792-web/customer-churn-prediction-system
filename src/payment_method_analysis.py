import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Convert TotalCharges
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

# Remove Missing Values
df = df.dropna()

# Payment Method vs Churn
result = pd.crosstab(
    df["PaymentMethod"],
    df["Churn"]
)

print("\n===== PAYMENT METHOD VS CHURN =====\n")
print(result)

# Graph
plt.figure(figsize=(10,5))

sns.countplot(
    x="PaymentMethod",
    hue="Churn",
    data=df
)

plt.xticks(rotation=20)
plt.title("Payment Method vs Customer Churn")

plt.show()