"""
#Searcy Kwon ALAB 351.4 calc with functions
"""


def add(a, b):
    """Return the sum of a and b."""
    return a + b


def subtract(a, b):
    """Return a minus b."""
    return a - b


def multiply(a, b):
    """Return the product of a and b."""
    return a * b


def divide(a, b):
    """Return a divided by b. Raise an error if b is zero."""
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def calculate(a, b, op):
    """Run the requested operation and return its result."""
    if op == "+":
        return add(a, b)
    elif op == "-":
        return subtract(a, b)
    elif op == "*":
        return multiply(a, b)
    elif op == "/":
        return divide(a, b)
    else:
        raise ValueError("Invalid operation. Choose +, -, * or /.")


if __name__ == "__main__":
    try:
        first_number = float(input("Enter the first number: "))
        second_number = float(input("Enter the second number: "))
        operator = input("Choose an operation (+, -, *, /): ").strip()

        answer = calculate(first_number, second_number, operator)
        print(f"Result: {answer}")

    except ValueError as error:
        # This catches invalid number input and unsupported operators.
        print(f"Input error: {error}")
    except ZeroDivisionError as error:
        # This catches an attempt to divide by zero.
        print(f"Math error: {error}")
