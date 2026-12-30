from config import APP_NAME, VERSION, BASE_DIR
from core.logger import get_logger
from modules.system_info import show_system_info
from modules.notes import add_note, show_notes
from modules.calculator import calculate
from modules.todo import add_todo, view_todos, delete_todo
from modules.password import generate_password
logger = get_logger(__name__)

def show_banner():
    print("=" * 40)
    print(f"{APP_NAME} v{VERSION}")
    print(f"Base: {BASE_DIR}")
    print("=" * 40)

def show_menu():
    print("\n1. System Info")
    print("2. Add Note")
    print("3. Show Notes")
    print("4. Calculator")
    print("5. Add Todo")
    print("6. View Todos")
    print("7. Delete Todo")
    print("8. Password Generator")
    print("0. Exit")

def main():
    logger.info("AI Scientist started")
    show_banner()

    while True:
        show_menu()
        choice = input("\nChoice: ").strip()

        if choice == "1":
            show_system_info()
        elif choice == "2":
            add_note()
        elif choice == "3":
            show_notes()
        elif choice == "4":
            calculate()
        elif choice == "5":
            add_todo()
        elif choice == "6":
            view_todos()
        elif choice == "7":
            delete_todo()
        elif choice == "8":
            generate_password()    
        elif choice == "0":
            logger.info("AI Scientist closed")
            print("Bye Bro!")
            break
        else:
            print("Wrong choice, 1 to 7 or 0 podu")

if __name__ == "__main__":
    main()