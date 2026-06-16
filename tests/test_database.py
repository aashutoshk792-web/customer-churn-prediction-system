from src.database_utils import (
    fetch_prediction_history
)


def test_database_connection():

    history_df = (
        fetch_prediction_history()
    )

    assert history_df is not None