import platform
import sys
from core.logger import get_logger

logger = get_logger(__name__)

def get_system_info():
    info = {
        "OS": platform.system(),
        "OS Version": platform.version(),
        "Machine": platform.machine(),
        "Processor": platform.processor(),
        "Python": sys.version.split()[0],
    }
    return info

def show_system_info():
    logger.info("System Info opened")
    print("\n--- SYSTEM INFO ---")
    for key, value in get_system_info().items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    show_system_info()
    print("SYSTEM INFO OK")