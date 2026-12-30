import json
from config import DATA_DIR
from core.logger import get_logger

logger = get_logger(__name__)
MEMORY_FILE = DATA_DIR / "memory.json"

def load_memory():
    if not MEMORY_FILE.exists():
        return {}
    try:
        return json.loads(MEMORY_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}

def remember(key, value):
    data = load_memory()
    data[key.lower().strip()] = value.strip()
    MEMORY_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")
    logger.info(f"Remembered: {key}")
    return f"Nyabagam vechuten Bro: {key} = {value}"

def recall(key):
    return load_memory().get(key.lower().strip())

def forget(key):
    data = load_memory()
    removed = data.pop(key.lower().strip(), None)
    MEMORY_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")
    return f"Marandhuten Bro: {key}" if removed else "Adhu en memory-laye illa Bro"

def show_memory():
    data = load_memory()
    if not data:
        return "Innum edhuvum nyabagam illa Bro"
    return "\n".join(f"{key}: {value}" for key, value in data.items())

if __name__ == "__main__":
    print(remember("name", "Vignesh"))
    print("Recall:", recall("name"))
    print(show_memory())
    print("MEMORY OK")