SPEC = '''
Task: level_broom_peak_minimum_flip(a, m)

Given an integer list a and an integer modulus m (2 <= m <= 5), you may flip any entry at most once. A flip replaces the entry's value v by (v + 1) mod m. After all flips, every value is in [0, m - 1].

For the flipped list x, an index i (1 <= i <= n - 2) is a peak if x[i] > x[i - 1] and x[i] > x[i + 1], and a valley if x[i] < x[i - 1] and x[i] < x[i + 1]. Ties are not extrema. Let P be the list of x[i] at peaks in increasing i and V the list of x[i] at valleys in increasing i. The flipped list is valid iff P is nondecreasing as integers and V is nonincreasing as integers.

Return the minimum number of entries that must be flipped to make the list valid, or -1 if no choice of flips works.

Limits: 0 <= len(a) <= 2000; 2 <= m <= 5; entries of a are arbitrary integers. A solution must handle the largest sizes in about a second.

Worked example: level_broom_peak_minimum_flip([0, 2, 0, 1, 0], 3) returns 1. Flipping index 1 changes it from 2 to 0; the remaining peak at index 3 has value 1, so P = [1] and V is empty, which is valid. Zero flips leaves P = [2, 1], which is invalid.
'''

ENTRY = "level_broom_peak_minimum_flip"

def brute(a, m):
    def valid(x):
        n = len(x)
        last_peak = None
        last_valley = None
        for i in range(1, n - 1):
            if x[i] > x[i - 1] and x[i] > x[i + 1]:
                v = x[i]
                if last_peak is not None and v < last_peak:
                    return False
                last_peak = v
            elif x[i] < x[i - 1] and x[i] < x[i + 1]:
                v = x[i]
                if last_valley is not None and v > last_valley:
                    return False
                last_valley = v
        return True

    n = len(a)
    best = None
    for mask in range(1 << n):
        flips = mask.bit_count()
        if best is not None and flips >= best:
            continue
        x = [(a[i] + ((mask >> i) & 1)) % m for i in range(n)]
        if valid(x):
            if best is None or flips < best:
                best = flips
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        ([], 2),
        ([7], 3),
        ([5, 9], 4),
        ([1, 1, 1], 2),
        ([0, 1, 0], 2),
        ([1, 0, 1], 2),
        ([0, 2, 0, 1, 0], 3),
        ([2, 0, 2], 3),
        ([0, 1, 2, 1, 0], 3),
        ([1, 2, 3, 2, 1], 4),
        ([3, 1, 3, 1, 3], 4),
        ([0, 1, 0, 1, 0], 2),
        ([2, 2, 2, 2], 3),
        ([1, 0, 1, 0, 1], 2),
        ([0, 2, 1, 2, 0], 3),
        ([1, 2, 1, 2, 1], 3),
        ([2, 1, 0, 1, 2], 3),
        ([0, 0, 1, 0, 0], 2),
        ([1, 0, 0, 1], 2),
        ([2, 0, 1, 0, 2], 3),
        ([1, 1, 0, 1, 1], 3),
        ([0, 1, 1, 0], 2),
        ([2, 1, 2, 1, 2], 3),
        ([1, 2, 2, 1], 3),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        m = rng.randint(2, 4)
        a = [rng.randint(-2, 4) for _ in range(n)]
        cases.append((a, m))
    return cases

def gen_large(rng):
    n = 2000
    a1 = [rng.randint(0, 3) for _ in range(n)]
    a2 = [i % 5 for i in range(n)]
    a3 = [0] * n
    return [(a1, 4), (a2, 5), (a3, 5)]
