import json
from datetime import datetime
from config import DATA_DIR
from core.logger import get_logger

logger = get_logger(__name__)
UPGRADE_FILE = DATA_DIR / "upgrade_requests.json"

def load_requests():
    if not UPGRADE_FILE.exists():
        return []
    try:
        return json.loads(UPGRADE_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return []

def save_requests(data):
    UPGRADE_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")

def add_request(idea):
    idea = idea.strip()
    if not idea:
        return "Enna upgrade venum nu sollu Bro"
    data = load_requests()
    data.append({
        "idea": idea,
        "status": "waiting_for_your_approval",
        "date": datetime.now().strftime("%d-%m-%Y %I:%M %p"),
    })
    save_requests(data)
    logger.info(f"Upgrade requested: {idea}")
    return "Upgrade idea save panniten Bro. Un approval-ku wait pannuren."

def list_requests():
    data = load_requests()
    if not data:
        return "Innum upgrade idea edhuvum illa Bro"
    return "\n".join(
        f"{i}. {item['idea']} [{item['status']}]"
        for i, item in enumerate(data, 1)
    )

def set_status(number, status):
    data = load_requests()
    if number < 1 or number > len(data):
        return "Wrong upgrade number Bro"
    data[number - 1]["status"] = status
    save_requests(data)
    return f"Upgrade {number}: {status}"

def approve_request(number):
    return set_status(number, "approved")

def reject_request(number):
    return set_status(number, "rejected")

if __name__ == "__main__":
    print(add_request("Voice-la pesu"))
    print(list_requests())
    print("SELF UPGRADE OK")