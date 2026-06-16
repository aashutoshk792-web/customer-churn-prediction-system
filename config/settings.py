from dotenv import load_dotenv
import os

load_dotenv()


def get_env_variable(variable_name):

    value = os.getenv(variable_name)

    if not value:

        raise ValueError(
            f"Missing Environment Variable: {variable_name}"
        )

    return value


MODEL_PATH = get_env_variable(
    "MODEL_PATH"
)

FEATURE_PATH = get_env_variable(
    "FEATURE_PATH"
)

DATABASE_PATH = get_env_variable(
    "DATABASE_PATH"
)

LOG_FILE = get_env_variable(
    "LOG_FILE"
)