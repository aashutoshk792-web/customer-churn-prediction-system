import logging
import os

from config.settings import LOG_FILE

os.makedirs(
    "logs",
    exist_ok=True
)

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

logger.info(
    "Application Started"
)