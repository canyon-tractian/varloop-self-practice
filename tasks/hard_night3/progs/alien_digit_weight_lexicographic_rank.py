import random
import itertools

SPEC = '''
alien_digit_weight_lexicographic_rank(s, max_len, digit_budget)

Alphabet: '0', '1', '2'.
A valid string is a string over the alphabet whose length is between 0 and max_len inclusive and whose digit weight, the sum of its digit values, is at most digit_budget. The empty string is valid with digit weight 0.

Ordering: compare strings first by digit weight ascending, then by standard lexicographic order of the strings, where a shorter string that is a prefix of a longer string comes first.

Return value: the 1-based rank of s among all valid strings under this ordering. If s is not valid (contains a character outside '0'-'2', has length greater than max_len, or has digit weight greater than digit_budget), return -1.

Limits: 0 <= max_len <= 25, 0 <= digit_budget <= 40, and |s| <= 25. The largest cases must be solvable in about one second.

Worked example: alien_digit_weight_lexicographic_rank("01", 2, 1) == 4.
'''

ENTRY = "alien_digit_weight_lexicographic_rank"

def brute(s, max_len, digit_budget):
    alphabet = '012'

    def weight(t):
        return sum(int(ch) for ch in t)

    def valid(t):
        return all(ch in alphabet for ch in t) and len(t) <= max_len and weight(t) <= digit_budget

    if not valid(s):
        return -1

    strings = []
    for length in range(0, max_len + 1):
        for tup in itertools.product(alphabet, repeat=length):
            t = ''.join(tup)
            if weight(t) <= digit_budget:
                strings.append(t)

    strings.sort(key=lambda t: (weight(t), t))
    return strings.index(s) + 1

def gen_small(rng):
    cases = [
        ("", 0, 0),
        ("", 1, 0),
        ("0", 1, 0),
        ("1", 1, 1),
        ("2", 1, 2),
        ("01", 2, 1),
        ("10", 2, 1),
        ("00", 2, 0),
        ("11", 2, 2),
        ("02", 2, 1),
        ("12", 2, 3),
        ("000", 3, 0),
        ("001", 3, 1),
        ("010", 3, 1),
        ("100", 3, 1),
        ("111", 3, 3),
        ("222", 3, 6),
        ("abc", 2, 5),
        ("3", 2, 5),
        ("12", 1, 5),
        ("1", 0, 5),
        ("0", 0, 0),
        ("2", 2, 1),
        ("11", 2, 1),
        ("00", 2, 1),
        ("01", 2, 2),
    ]
    while len(cases) < 25:
        max_len = rng.randint(0, 3)
        budget = rng.randint(0, 4)
        length = rng.randint(0, max_len)
        s = ''.join(rng.choice('012') for _ in range(length))
        cases.append((s, max_len, budget))
    return cases

def gen_large(rng):
    return [
        ("0" * 25, 25, 40),
        ("1" * 20 + "0" * 5, 25, 40),
        ("2" * 20 + "0" * 5, 25, 40),
    ]
