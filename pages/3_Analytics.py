import streamlit as st
import pandas as pd
import plotly.express as px

from src.database_utils import fetch_prediction_history

from src.analytics_utils import (
    calculate_dashboard_metrics,
    get_risk_customers,
    customer_segmentation
)

st.set_page_config(
    page_title="Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Analytics Dashboard")

history_df = fetch_prediction_history()
if len(history_df) > 0:

    churn_count = history_df["prediction"].value_counts()

    chart_df = pd.DataFrame({
        "Category": ["Loyal", "Churn"],
        "Count": [
            churn_count.get(0, 0),
            churn_count.get(1, 0)
        ]
    })

    fig = px.pie(
        chart_df,
        names="Category",
        values="Count",
        title="Customer Churn Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("🚨 Top Risk Customers")

    risk_df = get_risk_customers(history_df)

    st.dataframe(
        risk_df[
            [
                "prediction_date",
                "contract",
                "probability"
            ]
        ].head(10),
        use_container_width=True
    )

    st.subheader("👥 Customer Segmentation")

    high_risk, medium_risk, low_risk = customer_segmentation(history_df)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.error(f"🔴 High Risk\n\n{high_risk}")

    with c2:
        st.warning(f"🟠 Medium Risk\n\n{medium_risk}")

    with c3:
        st.success(f"🟢 Low Risk\n\n{low_risk}")

else:

    st.info("No analytics data available.")