import itertools

SPEC = '''
lex_minimal_balanced_zero_sequence(n, allowed)

Construct a sequence s of length n such that:
- every element s[i] is a value from allowed;
- the bitwise xor of all elements of s is 0;
- the imbalance is minimal.

Imbalance is defined using 0-based positions:
- even positions are 0, 2, 4, ...;
- odd positions are 1, 3, 5, ...;
- imbalance = abs(sum(s[i] for even i) - sum(s[i] for odd i)).

Among all sequences satisfying the xor rule and having the minimal imbalance, return the lexicographically smallest sequence. Lexicographic order compares sequences element by element. If no such sequence exists, return None.

Input limits:
- 0 <= n <= 2000;
- allowed is a nonempty list for n > 0, with at most 50 values;
- allowed values are positive integers up to 10^9;
- for n = 0, return [].

A solution must handle the largest allowed inputs in about one second.

Worked example:
lex_minimal_balanced_zero_sequence(2, [2, 1]) returns [1, 1].
'''

ENTRY = "lex_minimal_balanced_zero_sequence"


def brute(n, allowed):
    if n < 0:
        return None
    if n == 0:
        return []
    vals = list(dict.fromkeys(allowed))
    if not vals:
        return None

    best = None
    for seq in itertools.product(vals, repeat=n):
        x = 0
        for v in seq:
            x ^= v
        if x != 0:
            continue
        even_sum = sum(seq[i] for i in range(0, n, 2))
        odd_sum = sum(seq[i] for i in range(1, n, 2))
        imbalance = abs(even_sum - odd_sum)
        key = (imbalance, seq)
        if best is None or key < best:
            best = key
    if best is None:
        return None
    return list(best[1])


def gen_small(rng):
    cases = [
        (0, [1, 2]),
        (1, [1]),
        (2, [1, 2]),
        (2, [2, 3]),
        (3, [1, 2, 3]),
        (4, [1, 2]),
        (4, [2, 3]),
        (5, [1, 2, 3, 4]),
        (6, [1, 2, 3]),
        (2, [1]),
        (3, [1, 1]),
        (4, [1, 3]),
        (6, [1, 2, 3, 4, 5]),
        (1, [2]),
        (0, []),
        (2, []),
        (3, [2, 4]),
        (4, [1, 2, 3]),
        (5, [1, 2, 3, 4, 5]),
        (6, [1, 2, 3, 4, 5, 6]),
        (7, [1, 2, 3]),
        (8, [1, 2]),
        (2, [3, 5]),
        (4, [3, 5]),
        (5, [2, 4]),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 5)
        size = rng.randint(1, 3)
        allowed = [rng.randint(1, 4) for _ in range(size)]
        cases.append((n, allowed))
    return cases


def gen_large(rng):
    return [
        (2000, [1, 2, 3, 4, 5]),
        (1000, [1, 3, 5, 7]),
        (500, [1, 2, 3, 4, 5, 6]),
    ]
