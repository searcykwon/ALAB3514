"""
#Searcy Kwon ALAB 351.4 data processing
"""


def get_average_grade(grades_tuple):
    """Return the average grade, or None if the tuple is empty."""
    try:
        return sum(grades_tuple) / len(grades_tuple)
    except ZeroDivisionError:
        # len(grades_tuple) is zero when the tuple is empty.
        return None


course_grades = {
    "Math": (85, 90, 81, 88),
    "Science": (92, 87, 89),
    "History": (78, 84, 80, 86),
    "Art": ()  # Edge case: no grades have been entered for this course.
}


if __name__ == "__main__":
    for course, grades in course_grades.items():
        average = get_average_grade(grades)

        if average is None:
            print(f"No grades are available for {course}; average cannot be calculated.")
        else:
            print(f"The average grade for {course} is {average:.1f}")
