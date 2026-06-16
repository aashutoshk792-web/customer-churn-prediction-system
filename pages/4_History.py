import streamlit as st
from src.database_utils import fetch_prediction_history
from src.pdf_utils import generate_pdf_report

st.set_page_config(
    page_title="History",
    page_icon="📋",
    layout="wide"
)

st.title("📋 Prediction History")

history_df = fetch_prediction_history()

# Contract Filter
search_contract = st.selectbox(
    "Filter By Contract",
    [
        "All",
        "Month-to-month",
        "One year",
        "Two year"
    ]
)

if search_contract != "All":

    history_df = history_df[
        history_df["contract"]
        == search_contract
    ]

# Prediction Filter
prediction_filter = st.selectbox(
    "Filter By Prediction",
    [
        "All",
        "Churn",
        "Loyal"
    ]
)

if prediction_filter == "Churn":

    history_df = history_df[
        history_df["prediction"] == 1
    ]

elif prediction_filter == "Loyal":

    history_df = history_df[
        history_df["prediction"] == 0
    ]

# Search Box
search_text = st.text_input(
    "Search Contract / Date"
)

if search_text:

    history_df = history_df[
        history_df.astype(str)
        .apply(
            lambda row:
            row.str.contains(
                search_text,
                case=False
            ).any(),
            axis=1
        )
    ]

# Display Data
if len(history_df) > 0:

    st.dataframe(
        history_df,
        use_container_width=True
    )

    csv = history_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📥 Download Prediction History CSV",
        data=csv,
        file_name="prediction_history.csv",
        mime="text/csv"
    )

    pdf_path = "outputs/churn_report.pdf"

    generate_pdf_report(
        history_df,
        pdf_path
    )

    with open(
        pdf_path,
        "rb"
    ) as pdf_file:

        st.download_button(
            label="📄 Download PDF Report",
            data=pdf_file,
            file_name="churn_report.pdf",
            mime="application/pdf"
        )

else:

    st.info(
        "No prediction history available."
    )