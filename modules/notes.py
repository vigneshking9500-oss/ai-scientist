from config import DATA_DIR
from core.logger import get_logger

logger = get_logger(__name__)
NOTES_FILE = DATA_DIR / "notes.txt"

def add_note_text(note):
    note = note.strip()
    if not note:
        return "Empty note save panna mudiyaadhu"
    with open(NOTES_FILE, "a", encoding="utf-8") as file:
        file.write(note + "\n")
    logger.info("Note saved")
    return "Note saved Bro"

def get_notes_text():
    if not NOTES_FILE.exists():
        return "Innum notes illa Bro"
    with open(NOTES_FILE, "r", encoding="utf-8") as file:
        notes = [line.strip() for line in file if line.strip()]
    if not notes:
        return "Innum notes illa Bro"
    return "\n".join(f"{i}. {note}" for i, note in enumerate(notes, 1))

def add_note():
    print(add_note_text(input("Note type pannu: ")))

def show_notes():
    print("\n--- MY NOTES ---")
    print(get_notes_text())

if __name__ == "__main__":
    print(add_note_text("Final version test note"))
    print(get_notes_text())
    print("NOTES OK")