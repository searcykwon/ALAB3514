"""
#Searcy Kwon ALAB 351.4 basic functions
"""


def greet_user(name=""):
    """Print a greeting. The name parameter defaults to an empty string."""
    if name:
        print(f"Hello, {name}! Welcome!")
    else:
        print("Hello! Welcome!")


def add_two_numbers(a, b):
    """Return the sum of the two numbers provided."""
    return a + b


def is_even(num):
    """Return True when num is evenly divisible by 2; otherwise return False."""
    return num % 2 == 0


if __name__ == "__main__":
    # Call the greeting function with a name and with no name.
    greet_user("Searcy")
    greet_user()

    # Store the returned sum in a variable, then display it.
    total = add_two_numbers(12, 8)
    print(f"The sum of 12 and 8 is: {total}")

    # Store and display the Boolean values returned by is_even().
    even_result = is_even(4)
    odd_result = is_even(7)

    print(f"4 is even: {even_result}")
    print(f"7 is even: {odd_result}")
