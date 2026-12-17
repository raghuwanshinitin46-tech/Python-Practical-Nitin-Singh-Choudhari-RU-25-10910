# Name: Nitin Singh Choudhari
# Roll Number: RU-25-10910
# Unit: 2
# Question: 2.3

import math

history = []


class NegativeSqrtError(Exception):
    pass


def square_root(x):
    if x < 0:
        raise NegativeSqrtError("Cannot take the square root of a negative number.")
    return math.sqrt(x)


two_inputs = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
    "pow": math.pow,
}
one_input = {
    "sqrt": square_root,
    "log": math.log,
    "sin": lambda d: math.sin(math.radians(d)),
    "cos": lambda d: math.cos(math.radians(d)),
    "tan": lambda d: math.tan(math.radians(d)),
}

while True:
    print("\nOperations:", ", ".join([*two_inputs, *one_input]), "| history | exit")
    op = input("Operation: ").strip().lower()
    if op == "exit":
        break
    if op == "history":
        print("\n".join(history) or "No calculations yet.")
        continue
    if op not in two_inputs and op not in one_input:
        print("Unknown operation.")
        continue

    status = "FAILED"
    try:
        a = float(input("First number (degrees for sin/cos/tan): "))
        if op in two_inputs:
            b = float(input("Second number: "))
            result = two_inputs[op](a, b)
            entry = f"{a} {op} {b} = {result}"
        else:
            result = one_input[op](a)
            entry = f"{op}({a}) = {result}"
    except NegativeSqrtError as e:
        print("Error:", e)
    except ZeroDivisionError:
        print("Error: division by zero.")
    except OverflowError:
        print("Error: result is too large.")
    except ValueError:
        print("Error: invalid value (log needs a positive number).")
    else:
        print("Result:", result)
        history.append(entry)
        status = "SUCCESS"
    finally:
        print(f"Audit: operation '{op}' {status}")
