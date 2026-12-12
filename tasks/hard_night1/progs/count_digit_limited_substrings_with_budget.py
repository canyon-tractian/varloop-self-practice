SPEC = """count_digit_limited_substrings_with_budget(s: str, b: int) -> int

Given a digit-encoded string s, return the number of nonempty contiguous substrings of s whose sum of decimal digit values is at most b.

Rules:
- s consists only of the characters '0' through '9'.
- s may be empty.
- b is an integer with 0 <= b <= 10^9.
- The digit sum of a substring is the sum of int(ch) for each character ch in that substring.
- Only nonempty contiguous substrings are counted.
- The answer can be larger than 32 bits; return a Python integer.

Input size limits:
- 0 <= len(s) <= 200000.
- 0 <= b <= 10^9.
- A solution must handle the largest sizes in about a second.

Worked example:
- s = "123", b = 4
- Substrings with digit sum at most 4 are "1", "2", "3", and "12".
- Return 4.
"""

ENTRY = "count_digit_limited_substrings_with_budget"

def brute(s, b):
    n = len(s)
    total = 0
    for i in range(n):
        acc = 0
        for j in range(i, n):
            acc += ord(s[j]) - ord('0')
            if acc <= b:
                total += 1
            else:
                break
    return total

def gen_small(rng):
    return [
        ("", 0),
        ("", 10),
        ("0", 0),
        ("0", 5),
        ("9", 0),
        ("9", 9),
        ("9", 10),
        ("00", 0),
        ("00", 1),
        ("11", 2),
        ("11", 1),
        ("12", 3),
        ("12", 2),
        ("123", 4),
        ("123", 3),
        ("999", 27),
        ("999", 26),
        ("123456789", 45),
        ("123456789", 44),
        ("000000", 0),
        ("000000", 1),
        ("987654321", 45),
        ("987654321", 44),
        ("5", 5),
        ("5", 4),
    ]

def gen_large(rng):
    n = 200000
    s1 = ''.join(str(rng.randrange(10)) for _ in range(n))
    s2 = ''.join(str(rng.randrange(10)) for _ in range(n))
    s3 = ''.join(str(rng.randrange(10)) for _ in range(n))
    return [(s1, 0), (s2, 100000), (s3, 10**9)]
