import pandas as pd
import joblib

# Load Model
model = joblib.load("outputs/churn_model.pkl")

# Load Dataset
df = pd.read_csv("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")

# Cleaning
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

df = df.dropna()

# Remove customerID
df = df.drop("customerID", axis=1)

# Target Encoding
df["Churn"] = df["Churn"].map({
    "No": 0,
    "Yes": 1
})

# One Hot Encoding
df = pd.get_dummies(df, drop_first=True)

# Take First Customer
sample_customer = df.drop("Churn", axis=1).iloc[[0]]

# Prediction
prediction = model.predict(sample_customer)

print("\nPrediction Result:")

if prediction[0] == 1:
    print("Customer Will Churn")
else:
    print("Customer Will Stay")