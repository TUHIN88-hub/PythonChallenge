"""
HackerRank - Regex Substitution
Difficulty: Medium
Category: Regex and Parsing

Problem:
    Given N lines of text containing && and || symbols surrounded by spaces,
    replace '&&' with 'and' and '||' with 'or' without modifying occurrences
    that lack spaces on both sides (or appear inside comments/strings without
    surrounding spaces).

Time Complexity: O(N * L) where N is the number of lines and L is line length
Space Complexity: O(L) to process and store each line
"""

import re


def replace_logical_operators(line: str) -> str:
    """Replace space-delimited '&&' with 'and' and '||' with 'or'."""
    line = re.sub(r"(?<= )&&(?= )", "and", line)
    line = re.sub(r"(?<= )\|\|(?= )", "or", line)
    return line


if __name__ == "__main__":
    n = int(input().strip())
    for _ in range(n):
        print(replace_logical_operators(input()))
