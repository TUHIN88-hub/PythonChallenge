"""
HackerRank - Finding the percentage
Difficulty: Easy
Category: Basic Data Types

Problem:
    The provided code stub will read in a dictionary containing key/value pairs
    of name:[marks] for a list of students. Print the average of the marks array
    for the student name provided, showing 2 places after the decimal.

Time Complexity: O(1) dictionary lookup and average calculation over 3 marks (O(k) for k marks)
Space Complexity: O(n) to store n student records in a dictionary
"""


def calculate_average(student_marks: dict[str, list[float]], query_name: str) -> float:
    """Return the arithmetic mean of marks for the queried student."""
    marks = student_marks[query_name]
    return sum(marks) / len(marks)


if __name__ == "__main__":
    n = int(input().strip())
    student_marks = {}
    for _ in range(n):
        name, *line = input().strip().split()
        scores = list(map(float, line))
        student_marks[name] = scores
    query_name = input().strip()

    average = calculate_average(student_marks, query_name)
    print(f"{average:.2f}")
