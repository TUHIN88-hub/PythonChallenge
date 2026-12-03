"""
HackerRank - Class 2 - Find the Torsional Angle
Difficulty: Easy
Category: Classes

Problem:
    Given four points A, B, C, and D in a 3-dimensional Cartesian coordinate
    system, calculate and print the angle (in degrees, rounded to two decimal
    places) between the plane formed by A, B, C and the plane formed by B, C, D.

Time Complexity: O(1) for vector subtraction, dot product, cross product, and angle calculation
Space Complexity: O(1)
"""

import math


class Points:
    """Represents a 3D point or vector with subtraction, dot, cross, and magnitude operations."""

    def __init__(self, x: float, y: float, z: float) -> None:
        self.x = x
        self.y = y
        self.z = z

    def __sub__(self, no: "Points") -> "Points":
        return Points(self.x - no.x, self.y - no.y, self.z - no.z)

    def dot(self, no: "Points") -> float:
        return (self.x * no.x) + (self.y * no.y) + (self.z * no.z)

    def cross(self, no: "Points") -> "Points":
        return Points(
            (self.y * no.z) - (self.z * no.y),
            (self.z * no.x) - (self.x * no.z),
            (self.x * no.y) - (self.y * no.x),
        )

    def absolute(self) -> float:
        return pow((self.x ** 2 + self.y ** 2 + self.z ** 2), 0.5)


if __name__ == "__main__":
    points = [list(map(float, input().strip().split())) for _ in range(4)]
    a, b, c, d = (Points(*p) for p in points)

    x = (b - a).cross(c - b)
    y = (c - b).cross(d - c)
    angle = math.acos(x.dot(y) / (x.absolute() * y.absolute()))

    print(f"{math.degrees(angle):.2f}")
