from core.logger import get_logger

logger = get_logger(__name__)

def calculate_expr(expr):
    try:
        parts = expr.replace("calculate", "").strip().split()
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
                return "0-aala divide panna mudiyaadhu Bro"
            result = a / b
        else:
            return "Wrong operator, + - * / mattum podu"

        logger.info(f"Calculated: {expr} = {result}")
        return f"Answer: {result:g}"

    except (IndexError, ValueError):
        return "Wrong format Bro, example: 10 + 5"

def calculate():
    print("\n--- CALCULATOR ---")
    expr = input("Calculation podu: ").strip()
    print(calculate_expr(expr))

if __name__ == "__main__":
    print(calculate_expr("10 + 5"))
    print("CALCULATOR OK")