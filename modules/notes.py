from config import DATA_DIR
from core.logger import get_logger

logger = get_logger(__name__)
NOTES_FILE = DATA_DIR / "notes.txt"

def add_note():
    note = input("Note type pannu: ").strip()
    if not note:
        print("Empty note save panna mudiyaadhu")
        return

    with open(NOTES_FILE, "a", encoding="utf-8") as file:
        file.write(note + "\n")

    logger.info("Note saved")
    print("Note saved Bro")

def show_notes():
    if not NOTES_FILE.exists():
        print("Innum notes illa Bro")
        return

    print("\n--- MY NOTES ---")
    with open(NOTES_FILE, "r", encoding="utf-8") as file:
        notes = file.readlines()

    for i, note in enumerate(notes, start=1):
        print(f"{i}. {note.strip()}")

if __name__ == "__main__":
    add_note()
    show_notes()
    print("NOTES OK")