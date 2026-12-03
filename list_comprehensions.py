"""
HackerRank - List Comprehensions
Difficulty: Easy
Category: Basic Data Types

Problem:
    Given three integers x, y, and z representing the dimensions of a cuboid along
    with an integer n, print a list of all possible coordinates given by (i, j, k)
    on a 3D grid where the sum of i + j + k is not equal to n.

Time Complexity: O((x + 1) * (y + 1) * (z + 1))
Space Complexity: O((x + 1) * (y + 1) * (z + 1))
"""


def get_valid_coordinates(x: int, y: int, z: int, n: int) -> list[list[int]]:
    """Return coordinates [i, j, k] in lexicographic order whose sum != n."""
    return [
        [i, j, k]
        for i in range(x + 1)
        for j in range(y + 1)
        for k in range(z + 1)
        if (i + j + k) != n
    ]


if __name__ == "__main__":
    x = int(input().strip())
    y = int(input().strip())
    z = int(input().strip())
    n = int(input().strip())

    print(get_valid_coordinates(x, y, z, n))
