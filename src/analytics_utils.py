import pandas as pd

def calculate_dashboard_metrics(history_df):

    total_predictions = len(history_df)

    churn_customers = history_df["prediction"].sum()

    loyal_customers = (
        total_predictions - churn_customers
    )

    avg_probability = (
        history_df["probability"].mean()
    )

    return {
        "total_predictions": total_predictions,
        "churn_customers": churn_customers,
        "loyal_customers": loyal_customers,
        "avg_probability": avg_probability
    }


def get_risk_customers(history_df):

    return history_df.sort_values(
        by="probability",
        ascending=False
    )


def customer_segmentation(history_df):

    high_risk = len(
        history_df[
            history_df["probability"] >= 80
        ]
    )

    medium_risk = len(
        history_df[
            (history_df["probability"] >= 50)
            &
            (history_df["probability"] < 80)
        ]
    )

    low_risk = len(
        history_df[
            history_df["probability"] < 50
        ]
    )

    return (
        high_risk,
        medium_risk,
        low_risk
    )