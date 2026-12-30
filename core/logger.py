import logging
from config import LOGS_DIR

LOG_FILE = LOGS_DIR / "app.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler(),
    ],
)

def get_logger(name):
    return logging.getLogger(name)

if __name__ == "__main__":
    logger = get_logger("test")
    logger.info("Logger working Bro")
    print("LOGGER OK")