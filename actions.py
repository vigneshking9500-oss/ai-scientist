import re
from datetime import datetime

from core.memory import remember, recall, show_memory
from core.self_upgrade import add_request, list_requests, approve_request, reject_request
from modules.calculator import calculate_expr
from modules.notes import add_note_text, get_notes_text
from modules.todo import add_todo_text, get_todos_text, delete_todo_number
from modules.password import generate_password_text
from modules.system_info import get_system_info_text

_model = None

def predict_mark():
    global _model
    if _model is None:
        import numpy as np
        from sklearn.ensemble import RandomForestRegressor
        np.random.seed(42)
        hours = np.random.uniform(0.5, 8, 200)
        attendance = np.random.uniform(40, 100, 200)
        previous = np.random.uniform(30, 95, 200)
        final = np.clip(hours*6 + attendance*0.25 + previous*0.3 + np.random.normal(0, 3, 200), 0, 100)
        _model = RandomForestRegressor(n_estimators=200, random_state=42)
        _model.fit(np.column_stack([hours, attendance, previous]), final)
    h = float(input("Study hours: "))
    a = float(input("Attendance %: "))
    p = float(input("Previous mark: "))
    result = min(100, max(0, _model.predict([[h, a, p]])[0]))
    return f"Predicted mark: {round(result, 1)}, {'Pass' if result >= 40 else 'Fail'}"

def run_action(text):
    raw = text.strip()
    text = raw.lower()
    if text in ("help", "enna panna mudiyum", "commands"):
        return (
            "Ennala idhellam mudiyum Bro:\n"
            "vanakkam | time\n"
            "10 + 5 (calculator)\n"
            "note: unga note | notes\n"
            "todo: unga vela | todos | delete todo 1\n"
            "password 16 | system info\n"
            "en peru Vignesh | en peru enna | memory\n"
            "remember city = Nattam\n"
            "upgrade: pudhu idea | upgrade list | approve 1\n"
            "mark predict | exit"
        )

    if text in ("vanakkam", "hello", "hi"):
        name = recall("name")
        return f"Vanakkam {name} Bro, enna help venum?" if name else "Vanakkam Bro, enna help venum?"
    if "time" in text or "mani" in text:
        return "Ippo time: " + datetime.now().strftime("%I:%M %p")
    if text.startswith("note:"):
        return add_note_text(raw[5:])
    if text in ("notes", "en notes", "notes kaattu"):
        return get_notes_text()
    if text.startswith("todo:"):
        return add_todo_text(raw[5:])
    if text in ("todo", "todos", "en vela", "vela list"):
        return get_todos_text()
    match = re.fullmatch(r"delete todo (\d+)", text)
    if match:
        return delete_todo_number(int(match.group(1)))
    match = re.fullmatch(r"password ?(\d*)", text)
    if match:
        return generate_password_text(int(match.group(1) or 12))
    if text in ("system info", "system", "laptop info"):
        return get_system_info_text()
    match = re.fullmatch(r"remember (.+?) = (.+)", text)
    if match:
        return remember(match.group(1), raw.split("=", 1)[1])
    if text in ("en peru enna", "en peru enna?"):
        name = recall("name")
        return f"Un peru {name} Bro" if name else "Innum un peru sollala Bro"
    if text.startswith("en peru "):
        return remember("name", raw[8:])
    if text in ("memory", "nyabagam", "enna nyabagam irukku"):
        return show_memory()
    if text.startswith("upgrade:"):
        return add_request(raw[8:])
    if text in ("upgrades", "upgrade list"):
        return list_requests()
    match = re.fullmatch(r"approve (\d+)", text)
    if match:
        return approve_request(int(match.group(1)))
    match = re.fullmatch(r"reject (\d+)", text)
    if match:
        return reject_request(int(match.group(1)))
    if "mark" in text:
        return predict_mark()
    if re.fullmatch(r"[\d.]+\s*[+\-*/]\s*[\d.]+", text):
        return calculate_expr(text)
    return None