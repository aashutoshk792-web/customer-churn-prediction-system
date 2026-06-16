from database import(
    save_prediction,
    get_all_predictions
)

from src.logger import logger
import sys
from src.custom_exception import CustomException


def save_customer_prediction(
    prediction_date,
    tenure,
    monthly_charges,
    total_charges,
    contract,
    prediction,
    probability
):

    try:

        save_prediction(
            prediction_date,
            tenure,
            monthly_charges,
            total_charges,
            contract,
            prediction,
            probability
        )

        logger.info(
            "Prediction Saved Successfully"
        )

    except Exception as e:

        logger.error(
            f"Database Save Error: {e}"
        )

        raise


def fetch_prediction_history():

    try:

        return get_all_predictions()

    except Exception as e:

     logger.error(
        f"Database Save Error: {e}"
    )

    raise CustomException(
        e,
        sys
    )