from core.logger import get_logger

logger = get_logger(__name__)

def calculate():
    print("\n--- CALCULATOR ---")
    print("Example: 10 + 5")

    expr = input("Calculation podu: ").strip()

    try:
        parts = expr.split()
        a = float(parts[0])
        op = parts[1]
        b = float(parts[2])

        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "*":
            result = a * b
        elif op == "/":
            if b == 0:
                print("0-aala divide panna mudiyaadhu Bro")
                return
            result = a / b
        else:
            print("Wrong operator, + - * / mattum podu")
            return

        logger.info(f"Calculated: {expr} = {result}")
        print(f"Answer: {result}")

    except (IndexError, ValueError):
        print("Wrong format Bro, example: 10 + 5")

if __name__ == "__main__":
    calculate()
    print("CALCULATOR OK")