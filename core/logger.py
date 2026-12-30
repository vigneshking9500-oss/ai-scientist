import logging
from config import LOGS_DIR

LOG_FILE = LOGS_DIR / "app.log"

file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
file_handler.setLevel(logging.INFO)

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.WARNING)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[file_handler, console_handler],
)

def get_logger(name):
    return logging.getLogger(name)

if __name__ == "__main__":
    logger = get_logger("test")
    logger.info("Logger working Bro")
    print("LOGGER OK")