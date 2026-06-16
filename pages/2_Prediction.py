import streamlit as st
import pandas as pd
from datetime import datetime

from src.model_utils import load_model
from src.database_utils import save_customer_prediction
from src.logger import logger
from src.validator import validate_input

# Load Model
model, feature_names = load_model()

st.set_page_config(
    page_title="Prediction",
    page_icon="🔮",
    layout="wide"
)

st.title("🔮 Customer Churn Prediction")

# Inputs

tenure = st.slider(
    "Tenure (Months)",
    1,
    72,
    12
)

monthly_charges = st.number_input(
    "Monthly Charges",
    min_value=0.0,
    value=70.0
)

total_charges = st.number_input(
    "Total Charges",
    min_value=0.0,
    value=1000.0
)

contract = st.selectbox(
    "Contract Type",
    [
        "Month-to-month",
        "One year",
        "Two year"
    ]
)

# Prediction

if st.button("Predict Churn"):

    validation_errors = validate_input(
        tenure,
        monthly_charges,
        total_charges
    )

    if validation_errors:

        for error in validation_errors:
            st.error(error)

        st.stop()

    try:

    

        input_data = pd.DataFrame(
            0,
            index=[0],
            columns=feature_names
        )

        input_data["tenure"] = tenure
        input_data["MonthlyCharges"] = monthly_charges
        input_data["TotalCharges"] = total_charges

        if contract == "One year":
            input_data["Contract_One year"] = 1

        elif contract == "Two year":
            input_data["Contract_Two year"] = 1

        prediction = model.predict(input_data)[0]

        probability = (
            model.predict_proba(input_data)[0][1]
            * 100
        )

        logger.info(
            f"Prediction Generated | "
            f"Tenure={tenure} | "
            f"MonthlyCharges={monthly_charges} | "
            f"Contract={contract} | "
            f"Prediction={prediction} | "
            f"Probability={probability:.2f}"
        )


        save_customer_prediction(
            datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            ),
            tenure,
            monthly_charges,
            total_charges,
            contract,
            int(prediction),
            float(probability)
        )

        logger.info(
            "Prediction saved successfully into database."
        )

        st.subheader("Prediction Result")

        if prediction == 1:

            st.error(
                f"⚠ Customer Will Churn ({probability:.2f}%)"
            )

        else:

            st.success(
                f"✅ Customer Will Not Churn ({100 - probability:.2f}%)"
            )

    except Exception as e:

        logger.error(
            f"Prediction Error: {e}"
        )

        st.error(
            f"Error: {e}"
        )