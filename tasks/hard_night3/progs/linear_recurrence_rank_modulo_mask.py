SPEC = '''linear_recurrence_rank_modulo_mask(coeffs, initial, n, mask) -> int

Given a linear recurrence of rank r = len(coeffs), with coefficients coeffs[0..r-1] and initial values initial[0..r-1], define:

x_0 = initial[0], ..., x_{r-1} = initial[r-1]
x_k = (sum_{i=1..r} coeffs[i-1] * x_{k-i}) mod mask   for k >= r

Return x_n mod mask.

Rules:
- coeffs and initial are nonempty lists of nonnegative integers.
- r is between 1 and 7 inclusive.
- n is between 0 and 10^18 inclusive.
- mask is between 1 and 10^9 + 7 inclusive.
- If n < r, return initial[n] mod mask.
- All arithmetic is modulo mask.
- The solution must handle the largest allowed inputs in about one second.

Worked example:
linear_recurrence_rank_modulo_mask([1, 1], [0, 1], 10, 1000) == 55
'''

ENTRY = "linear_recurrence_rank_modulo_mask"

def brute(coeffs, initial, n, mask):
    r = len(coeffs)
    if mask == 0:
        raise ValueError("mask must be positive")
    if n < r:
        return initial[n] % mask
    xs = [v % mask for v in initial]
    for k in range(r, n + 1):
        total = 0
        for i in range(r):
            total += (coeffs[i] % mask) * xs[k - 1 - i]
        xs.append(total % mask)
    return xs[n] % mask

def gen_small(rng):
    cases = [
        ([1], [5], 0, 7),
        ([1], [5], 1, 7),
        ([2], [3], 5, 1),
        ([0, 0], [4, 9], 10, 13),
        ([1, 1], [0, 1], 20, 100),
        ([3, 2], [1, 2], 7, 5),
        ([5], [10], 3, 4),
        ([1, 2, 3], [1, 2, 3], 6, 11),
        ([7, 7, 7, 7], [1, 2, 3, 4], 8, 9),
        ([1, 1, 1, 1, 1], [0, 0, 0, 0, 1], 12, 17),
        ([2, 3, 4, 5, 6, 7], [1, 1, 1, 1, 1, 1], 9, 23),
        ([9, 8, 7, 6, 5, 4, 3, 2], [1, 2, 3, 4, 5, 6, 7, 8], 10, 29),
    ]
    while len(cases) < 30:
        r = rng.randint(1, 4)
        mask = rng.choice([2, 3, 5, 7, 10, 13, 17, 100])
        coeffs = [rng.randint(0, mask - 1) for _ in range(r)]
        initial = [rng.randint(0, mask - 1) for _ in range(r)]
        n = rng.randint(0, 25)
        cases.append((coeffs, initial, n, mask))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        r = rng.choice([5, 6, 7])
        mask = 10**9 + 7
        coeffs = [rng.randint(0, mask - 1) for _ in range(r)]
        initial = [rng.randint(0, mask - 1) for _ in range(r)]
        n = 10**18 + rng.randint(0, 10**6)
        cases.append((coeffs, initial, n, mask))
    return cases
