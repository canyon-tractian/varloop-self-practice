import itertools

SPEC = '''
recursive_digit_substitution_sum_divisible(s, k)

Given a partial encrypted number s, count the assignments of digits 0-9 to every '?' in s such that the recursive digit substitution sum of the resulting string is divisible by k.

Definitions:
- digit_weight(d) for a digit d is defined recursively by digit_weight(0) = 0 and digit_weight(d) = (d & 1) + digit_weight(d >> 1).
- recursive_digit_substitution_sum(t), where t is a string of digits, is the sum of digit_weight(d) over all digits d in t.
- For each assignment of digits to the '?' positions in s, form the resulting string and compute recursive_digit_substitution_sum of it. If that sum is divisible by k, count one assignment.

Return the number of valid assignments modulo 1000000007. Leading '?' may be assigned 0; leading zeros do not change the digit sum.

Input limits:
- 1 <= len(s) <= 2000.
- Every character of s is '0'-'9' or '?'.
- 2 <= k <= 9.
- The largest cases have about 2000 '?' positions and must be handled in about a second.

Worked example:
recursive_digit_substitution_sum_divisible("?1", 2) == 5
'''

ENTRY = "recursive_digit_substitution_sum_divisible"


def brute(s, k):
    def digit_weight(d):
        if d == 0:
            return 0
        return (d & 1) + digit_weight(d >> 1)

    positions = [i for i, ch in enumerate(s) if ch == "?"]
    count = 0
    for tup in itertools.product("0123456789", repeat=len(positions)):
        chars = list(s)
        for i, ch in zip(positions, tup):
            chars[i] = ch
        total = 0
        for ch in chars:
            total += digit_weight(ord(ch) - ord("0"))
        if total % k == 0:
            count += 1
    return count % 1000000007


def gen_small(rng):
    cases = [
        ("0", 2),
        ("9", 2),
        ("?", 2),
        ("?", 9),
        ("??", 2),
        ("???", 3),
        ("????", 5),
        ("?0", 2),
        ("0?", 2),
        ("?", 8),
        ("??", 9),
        ("???", 2),
        ("????", 9),
        ("?1?", 2),
        ("1?1", 3),
        ("??", 2),
        ("????", 2),
        ("?", 5),
        ("??", 7),
        ("???", 4),
        ("????", 6),
        ("?", 3),
        ("??", 3),
        ("???", 9),
        ("????", 4),
    ]
    for _ in range(20):
        n = rng.randint(1, 4)
        s = "".join(rng.choice("0123456789?") for _ in range(n))
        k = rng.randint(2, 9)
        cases.append((s, k))
    return cases


def gen_large(rng):
    n = 2000
    s1 = "?" * n
    s2 = "".join(str((i * 7 + 5) % 10) if i % 3 == 0 else "?" for i in range(n))
    s3 = "".join("?" if i % 2 == 0 else str((i * 3 + 1) % 10) for i in range(n))
    return [(s1, 9), (s2, 7), (s3, 2)]
