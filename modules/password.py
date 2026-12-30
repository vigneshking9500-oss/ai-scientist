import secrets
import string
from core.logger import get_logger

logger = get_logger(__name__)

def generate_password_text(length=12):
    length = max(8, min(20, int(length)))
    characters = string.ascii_letters + string.digits + "!@#$%"
    password = "".join(secrets.choice(characters) for _ in range(length))
    logger.info("Password generated")
    return f"Un password: {password}"

def generate_password():
    try:
        length = int(input("Password evlo letters Bro? (8-20): "))
    except ValueError:
        length = 12
    print(generate_password_text(length))

if __name__ == "__main__":
    print(generate_password_text(12))
    print("PASSWORD OK")