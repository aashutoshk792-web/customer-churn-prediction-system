import streamlit as st
import pandas as pd
import plotly.express as px

from src.database_utils import fetch_prediction_history

st.set_page_config(
    page_title="Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Customer Churn Dashboard")

history_df = fetch_prediction_history()

if len(history_df) > 0:

    total_predictions = len(history_df)

    churn_customers = (
        history_df["prediction"].sum()
    )

    loyal_customers = (
        total_predictions - churn_customers
    )

    avg_probability = (
        history_df["probability"].mean()
    )

    high_risk = len(
        history_df[
            history_df["probability"] >= 70
        ]
    )

    medium_risk = len(
        history_df[
            (history_df["probability"] >= 40)
            &
            (history_df["probability"] < 70)
        ]
    )

    low_risk = len(
        history_df[
            history_df["probability"] < 40
        ]
    )

    latest_prediction = (
        history_df["prediction_date"]
        .max()
    )

    st.subheader(
        "Business KPIs"
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Predictions",
        total_predictions
    )

    col2.metric(
        "Churn Customers",
        int(churn_customers)
    )

    col3.metric(
        "Loyal Customers",
        int(loyal_customers)
    )

    col4.metric(
        "Avg Churn %",
        round(avg_probability, 2)
    )

    st.divider()

    col5, col6, col7, col8 = st.columns(4)

    col5.metric(
        "High Risk",
        high_risk
    )

    col6.metric(
        "Medium Risk",
        medium_risk
    )

    col7.metric(
        "Low Risk",
        low_risk
    )

    col8.metric(
        "Latest Prediction",
        latest_prediction
    )

    st.divider()

    chart_col1, chart_col2 = st.columns(2)

    # Pie Chart

    pie_df = pd.DataFrame(
        {
            "Category": [
                "Loyal",
                "Churn"
            ],
            "Count": [
                loyal_customers,
                churn_customers
            ]
        }
    )

    pie_fig = px.pie(
        pie_df,
        names="Category",
        values="Count",
        title="Customer Distribution"
    )

    chart_col1.plotly_chart(
        pie_fig,
        use_container_width=True
    )

    # Risk Distribution

    risk_df = pd.DataFrame(
        {
            "Risk": [
                "High",
                "Medium",
                "Low"
            ],
            "Count": [
                high_risk,
                medium_risk,
                low_risk
            ]
        }
    )

    risk_fig = px.bar(
        risk_df,
        x="Risk",
        y="Count",
        title="Risk Distribution"
    )

    chart_col2.plotly_chart(
        risk_fig,
        use_container_width=True
    )

else:

    st.info(
        "No prediction data available."
    )