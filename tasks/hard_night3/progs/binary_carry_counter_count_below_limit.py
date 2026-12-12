import itertools

SPEC = '''
binary_carry_counter_count_below_limit(n, q, limit)

Given a binary-string length n, an alphabet size q, and a carry-chain limit given as a q-ary digit string, count binary strings whose increment counter is below the limit.

Rules:
- n is a nonnegative integer: the length of each binary string.
- q is an integer from 2 to 16: the alphabet size used to read the limit string.
- limit is a nonempty string of length at most 20 over digits 0..q-1 (for q > 10, lowercase hex digits a-f are allowed). It has no leading zero unless it is exactly "0". It represents a nonnegative integer L in base q.
- For a binary string s of length n, increment_counter(s) is the number of trailing "1" characters in s. For the empty string, increment_counter("") is 0. This equals the number of carries when incrementing s as an n-bit binary counter, with wraparound.
- Return the number of binary strings s of length n such that increment_counter(s) < L. Return a Python int.

Input size limits:
- 0 <= n <= 80.
- 2 <= q <= 16.
- 1 <= len(limit) <= 20.
- The three largest cases must be solvable in about one second total.

Worked example:
binary_carry_counter_count_below_limit(3, 2, "11") == 7
'''

ENTRY = "binary_carry_counter_count_below_limit"


def brute(n, q, limit):
    L = int(limit, q)
    count = 0
    for bits in itertools.product("01", repeat=n):
        s = "".join(bits)
        c = 0
        for ch in reversed(s):
            if ch == "1":
                c += 1
            else:
                break
        if c < L:
            count += 1
    return count


def gen_small(rng):
    cases = [
        (0, 2, "0"),
        (0, 2, "1"),
        (1, 2, "1"),
        (1, 2, "10"),
        (2, 2, "11"),
        (2, 2, "10"),
        (3, 2, "11"),
        (3, 2, "100"),
        (4, 3, "2"),
        (4, 3, "10"),
        (4, 4, "3"),
        (5, 2, "101"),
        (5, 2, "11111"),
        (6, 2, "1000000"),
        (2, 4, "33"),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        q = rng.randint(2, 4)
        m = rng.randint(1, 3)
        digits = "0123456789abcdef"[:q]
        if m == 1:
            limit = rng.choice(digits)
        else:
            first = rng.choice(digits[1:])
            rest = "".join(rng.choice(digits) for _ in range(m - 1))
            limit = first + rest
        cases.append((n, q, limit))
    return cases


def gen_large(rng):
    return [
        (80, 2, "101"),
        (80, 10, "100"),
        (80, 16, "f"),
    ]
