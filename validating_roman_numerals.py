"""
HackerRank - Validating Roman Numerals
Difficulty: Easy
Category: Regex and Parsing

Problem:
    Given a string of Roman characters, validate whether it represents a valid
    Roman numeral between 1 and 3999 (both included) using a regular expression.

Regex Breakdown:
    - ^M{0,3}          : Thousands (0 to 3000: "", M, MM, MMM)
    - (CM|CD|D?C{0,3}) : Hundreds  (900, 400, or 0-300 / 500-800)
    - (XC|XL|L?X{0,3}) : Tens      (90, 40, or 0-30 / 50-80)
    - (IX|IV|V?I{0,3})$: Ones      (9, 4, or 0-3 / 5-8)

Time Complexity: O(L) where L is the length of the input string
Space Complexity: O(1)
"""

import re

REGEX_PATTERN = r"^M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$"


def is_valid_roman(numeral: str) -> bool:
    """Return True if the string is a valid Roman numeral (1 to 3999)."""
    return bool(re.match(REGEX_PATTERN, numeral))


if __name__ == "__main__":
    print(is_valid_roman(input().strip()))
