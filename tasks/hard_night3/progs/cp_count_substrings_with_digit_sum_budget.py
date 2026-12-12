SPEC = '''Implement cp_count_substrings_with_digit_sum_budget(s, b).

Given a string s consisting only of decimal digits '0' through '9', count the number of nonempty contiguous substrings of s whose sum of digit values is at most b.

Rules:
- s may be empty; then return 0.
- b is an integer between 0 and 10^9 inclusive.
- The digit value of a digit character is its integer value.
- Return a single integer: the count of qualifying substrings.
- Input size limits: |s| <= 200000, and b <= 10^9. A correct solution must handle the largest inputs in about a second.

Worked example:
cp_count_substrings_with_digit_sum_budget("123", 3) == 4
The qualifying substrings are "1", "2", "3", and "12".
'''

ENTRY = "cp_count_substrings_with_digit_sum_budget"

def brute(s, b):
    n = len(s)
    total = 0
    for i in range(n):
        acc = 0
        for j in range(i, n):
            acc += ord(s[j]) - ord('0')
            if acc <= b:
                total += 1
    return total

def gen_small(rng):
    cases = [
        ("", 0), ("", 5),
        ("0", 0), ("0", 1),
        ("9", 9), ("9", 8),
        ("10", 1), ("10", 0),
        ("19", 10),
        ("99", 18), ("99", 17),
        ("123", 3), ("123", 2),
        ("111", 3), ("111", 2),
        ("999", 27), ("999", 26),
        ("000", 0), ("000", 5),
        ("5", 0), ("5", 5), ("5", 4),
        ("12", 3), ("12", 2),
        ("21", 3), ("21", 2),
    ]
    for _ in range(12):
        n = rng.randint(0, 8)
        s = "".join(rng.choice("0123456789") for _ in range(n))
        b = rng.randint(0, 20)
        cases.append((s, b))
    return cases

def gen_large(rng):
    def rand_digits(n):
        return "".join(rng.choice("0123456789") for _ in range(n))
    return [
        (rand_digits(200000), 10000),
        (rand_digits(200000), 1800000),
        (rand_digits(200000), 10**9),
    ]
