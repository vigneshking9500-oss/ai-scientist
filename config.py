from pathlib import Path

APP_NAME = "AI Scientist"
VERSION = "0.1.0"

BASE_DIR = Path(__file__).resolve().parent
CORE_DIR = BASE_DIR / "core"
MODULES_DIR = BASE_DIR / "modules"
DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"
OUTPUT_DIR = BASE_DIR / "output"
TESTS_DIR = BASE_DIR / "tests"

for folder in [CORE_DIR, MODULES_DIR, DATA_DIR, LOGS_DIR, OUTPUT_DIR, TESTS_DIR]:
    folder.mkdir(exist_ok=True)

if __name__ == "__main__":
    print(f"{APP_NAME} v{VERSION}")
    print(f"Base: {BASE_DIR}")
    print("CONFIG OK")