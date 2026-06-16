import sqlite3
import pandas as pd

from config.settings import DATABASE_PATH
from src.logger import logger


def create_database():

    conn = sqlite3.connect(DATABASE_PATH)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        prediction_date TEXT,
        tenure INTEGER,
        monthly_charges REAL,
        total_charges REAL,
        contract TEXT,
        prediction INTEGER,
        probability REAL
    )
    """)

    conn.commit()
    conn.close()

    logger.info(
    "Database Created Successfully"
)


def save_prediction(
    prediction_date,
    tenure,
    monthly_charges,
    total_charges,
    contract,
    prediction,
    probability
):

    conn = sqlite3.connect(DATABASE_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO predictions(
            prediction_date,
            tenure,
            monthly_charges,
            total_charges,
            contract,
            prediction,
            probability
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            prediction_date,
            tenure,
            monthly_charges,
            total_charges,
            contract,
            prediction,
            probability
        )
    )

    conn.commit()
    conn.close()

    logger.info(
    "Prediction Inserted Into Database"
)


def get_all_predictions():

    conn = sqlite3.connect(DATABASE_PATH)

    query = """
    SELECT *
    FROM predictions
    ORDER BY id DESC
    """

    df = pd.read_sql_query(
        query,
        conn
    )

    conn.close()

    logger.info(
    f"{len(df)} Records Loaded From Database"
)

    return df