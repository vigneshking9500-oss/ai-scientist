import platform
import sys
from core.logger import get_logger

logger = get_logger(__name__)

def get_system_info():
    return {
        "OS": platform.system(),
        "OS Version": platform.version(),
        "Machine": platform.machine(),
        "Processor": platform.processor(),
        "Python": sys.version.split()[0],
    }

def get_system_info_text():
    logger.info("System Info opened")
    return "\n".join(f"{key}: {value}" for key, value in get_system_info().items())

def show_system_info():
    print("\n--- SYSTEM INFO ---")
    print(get_system_info_text())

if __name__ == "__main__":
    print(get_system_info_text())
    print("SYSTEM INFO OK")