"""
#Searcy Kwon ALAB 351.4 tuples_dicts.py
"""

# A tuple containing the twelve months of the year.
months = (
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
)

print("First month:", months[0])
print("Last month:", months[-1])

# Tuples are immutable, so assigning a new value raises a TypeError.
try:
    months[0] = "NewMonth"
except TypeError as error:
    print(f"Tuples are immutable, error: {error}")

# Student names are dictionary keys; grades are their associated values.
students = {
    "Alice": 90,
    "Ben": 84,
    "Carlos": 78,
    "Dina": 95
}

# Add a new key-value pair.
students["Evan"] = 88

print("\nAll students and grades:")
for name, grade in students.items():
    print(f"{name}: {grade}")

# Update an existing student's grade.
students["Ben"] = 89
print(f"\nBen's updated grade: {students['Ben']}")

# Loop through the dictionary again to show the current grades.
print("\nUpdated student grades:")
for name, grade in students.items():
    print(f"{name}: {grade}")
