"""
#Searcy Kwon ALAB 351.4 exception_demo
"""


def safe_divide(a, b):
    """Return a / b, or raise ValueError when the divisor is zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


if __name__ == "__main__":
    # Test a normal division and a division by zero.
    test_values = [(10, 2), (10, 0)]

    for numerator, denominator in test_values:
        try:
            result = safe_divide(numerator, denominator)
            print(f"{numerator} / {denominator} = {result}")
        except ValueError as error:
            print(f"Error: {error}")
        finally:
            # finally runs whether an exception happened or not.
            print("Division operation completed.\n")

    # Demonstrate catching a different exception.
    try:
        invalid_number = int("not-a-number")
        print(invalid_number)
    except Exception as error:
        print(f"An unexpected error occurred: {error}")
