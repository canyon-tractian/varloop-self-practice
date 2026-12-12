SPEC = '''
metric_digit_constraint_window_count(s, allowed, required, max_digit_sum, max_distinct)

Count nonempty contiguous substrings of the digit string s whose digit string satisfies all of the following:

1. Every digit in the substring belongs to `allowed`.
2. The number of distinct digits in the substring is at most `max_distinct`.
3. The sum of the digit values in the substring is at most `max_digit_sum`.
4. Every digit in `required` appears at least once in the substring.

Substrings are counted by their digit string; leading zeros are not special.

Return one integer: the number of valid substrings.

Input limits:
- `s`: string of length n, 1 <= n <= 200000, digits '0'-'9'.
- `allowed`: nonempty string of distinct digits, length at most 4.
- `required`: nonempty string of distinct digits, length at most 2, and every digit of `required` is in `allowed`.
- `max_digit_sum`: integer 0 <= max_digit_sum <= 6.
- `max_distinct`: integer 1 <= max_distinct <= min(3, len(allowed)).

The solution must handle the largest sizes in about a second.

Worked example:
metric_digit_constraint_window_count("012", "01", "1", 2, 2) == 2

The valid substrings are "1" and "01".
'''

ENTRY = "metric_digit_constraint_window_count"


def brute(s, allowed, required, max_digit_sum, max_distinct):
    allowed_set = set(allowed)
    required_set = set(required)
    n = len(s)
    count = 0
    for i in range(n):
        for j in range(i + 1, n + 1):
            t = s[i:j]
            if any(ch not in allowed_set for ch in t):
                continue
            distinct = set(t)
            if len(distinct) > max_distinct:
                continue
            if sum(int(ch) for ch in t) > max_digit_sum:
                continue
            if not required_set <= distinct:
                continue
            count += 1
    return count


def gen_small(rng):
    cases = [
        ("0", "0", "0", 0, 1),
        ("1", "1", "1", 0, 1),
        ("1", "1", "1", 1, 1),
        ("01", "01", "1", 2, 2),
        ("012", "01", "1", 2, 2),
        ("00", "0", "0", 0, 1),
        ("00", "0", "0", 1, 1),
        ("11", "1", "1", 2, 1),
        ("11", "1", "1", 1, 1),
        ("10", "01", "1", 1, 1),
        ("10", "01", "01", 1, 2),
        ("10", "01", "01", 0, 2),
        ("12", "12", "2", 3, 1),
        ("123", "123", "12", 6, 2),
        ("121", "12", "12", 4, 2),
        ("000", "0", "0", 0, 1),
        ("000", "0", "0", 1, 1),
        ("111", "1", "1", 2, 1),
        ("111", "1", "1", 1, 1),
        ("12", "12", "1", 3, 1),
        ("12", "12", "1", 1, 2),
        ("12", "12", "12", 3, 2),
        ("12", "12", "12", 2, 2),
        ("123", "123", "13", 4, 2),
        ("131", "13", "13", 4, 2),
        ("10", "01", "0", 1, 1),
    ]
    for _ in range(30):
        n = rng.randint(1, 5)
        s = ''.join(rng.choice('012') for _ in range(n))
        digits = list('012')
        rng.shuffle(digits)
        allowed = ''.join(sorted(digits[:rng.randint(1, 3)]))
        required = ''.join(sorted(rng.sample(allowed, rng.randint(1, min(2, len(allowed))))))
        max_digit_sum = rng.randint(0, 4)
        max_distinct = rng.randint(1, min(3, len(allowed)))
        cases.append((s, allowed, required, max_digit_sum, max_distinct))
    return cases


def gen_large(rng):
    s1 = ''.join(rng.choice('01') for _ in range(200000))
    s2 = ''.join(rng.choice('012') for _ in range(200000))
    s3 = ''.join(rng.choice('0123') for _ in range(200000))
    return [
        (s1, "01", "1", 4, 2),
        (s2, "012", "12", 6, 2),
        (s3, "0123", "13", 5, 2),
    ]
