"""
HackerRank - Nested Lists
Difficulty: Easy
Category: Basic Data Types

Problem:
    Given the names and grades for each student in a class of N students, store
    them in a nested list and print the name(s) of any student(s) having the
    second lowest grade, ordered alphabetically.

Time Complexity: O(n log n) due to sorting unique scores and matching names
Space Complexity: O(n) to store student records and unique scores
"""


def get_second_lowest_students(records: list[list[str | float]]) -> list[str]:
    """Return alphabetically sorted names of students with the second-lowest score."""
    second_lowest = sorted({score for _, score in records})[1]
    return sorted(name for name, score in records if score == second_lowest)


if __name__ == "__main__":
    records = []
    for _ in range(int(input().strip())):
        name = input().strip()
        score = float(input().strip())
        records.append([name, score])

    for student in get_second_lowest_students(records):
        print(student)
