import joblib
import sys
from src.custom_exception import CustomException

from config.settings import (
    MODEL_PATH,
    FEATURE_PATH
)

from src.logger import logger


def load_model():

    try:

        model = joblib.load(
            MODEL_PATH
        )

        feature_names = joblib.load(
            FEATURE_PATH
        )

        logger.info(
            "Model Loaded Successfully"
        )

        return model, feature_names

    except Exception as e:

     logger.error(
        f"Model Loading Error: {e}"
    )

    raise CustomException(
        e,
        sys
    )