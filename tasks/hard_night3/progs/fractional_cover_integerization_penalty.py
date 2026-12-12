import itertools
import random

SPEC = '''
fractional_cover_integerization_penalty(x, constraints)

x is a list of n floats in [0, 1]. constraints is a list of inclusive integer intervals [l, r], where 1 <= l <= r <= n.

Choose an integral covering solution z of length n with z_i in {0, 1} such that every constraint [l, r] contains at least one selected index i with z_i = 1.

The additive penalty is sum_i abs(z_i - x_i). Return the minimum possible penalty as a float.

Input limits: 0 <= n <= 2000; 0 <= len(constraints) <= 2000; each constraint satisfies 1 <= l <= r <= n; each x_i is in [0, 1]. The solution must handle the largest sizes in about one second.

Worked example:
x = [0.2, 0.8, 0.5]
constraints = [[1, 2], [2, 3]]
returns 0.9
'''

ENTRY = "fractional_cover_integerization_penalty"

def brute(x, constraints):
    n = len(x)
    best = None
    for z in itertools.product([0, 1], repeat=n):
        ok = True
        for c in constraints:
            l, r = c[0], c[1]
            if not any(z[i - 1] == 1 for i in range(l, r + 1)):
                ok = False
                break
        if not ok:
            continue
        penalty = sum(abs(z[i] - x[i]) for i in range(n))
        if best is None or penalty < best:
            best = penalty
    return 0.0 if best is None else best

def gen_small(rng):
    cases = [
        ([], []),
        ([0.5], []),
        ([0.2], [[1, 1]]),
        ([0.8], [[1, 1]]),
        ([0.5, 0.5], [[1, 2]]),
        ([0.0, 0.0], [[1, 2]]),
        ([1.0, 1.0], [[1, 2]]),
        ([0.2, 0.8, 0.5], [[1, 2], [2, 3]]),
        ([0.9, 0.1, 0.9], [[1, 3]]),
        ([0.25, 0.75, 0.5, 0.1], [[1, 2], [3, 4]]),
        ([0.6, 0.4, 0.6, 0.4], [[1, 4]]),
        ([0.1, 0.9, 0.1, 0.9, 0.5], [[1, 2], [3, 5]]),
    ]
    while len(cases) < 25:
        n = rng.randint(1, 6)
        x = [rng.random() for _ in range(n)]
        constraints = []
        for _ in range(rng.randint(0, 4)):
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            constraints.append([l, r])
        cases.append((x, constraints))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1500
        x = [rng.random() for _ in range(n)]
        constraints = []
        for _ in range(1500):
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            constraints.append([l, r])
        cases.append((x, constraints))
    return cases
