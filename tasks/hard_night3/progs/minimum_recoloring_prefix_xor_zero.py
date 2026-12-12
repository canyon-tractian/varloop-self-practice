import random

SPEC = '''
minimum_recoloring_prefix_xor_zero(a, limits, checkpoints)

Given a binary array a of length n (each element 0 or 1), a list limits of length n where limits[i] is the maximum number of times position i may be recolored, and a sorted list checkpoints of prefix lengths s in [1, n]. A recoloring flips one bit. The prefix xor of length s is the xor of a[0:s]. Choose minimum total recolorings so that, for every s in checkpoints, the prefix xor of the recolored array equals 0. Return the minimum number of recolorings, or -1 if no choice satisfies all constraints.

Rules:
- Extra flips at the same position are never useful.
- limits[i] is a nonnegative integer; a position with limits[i] == 0 cannot be flipped.
- checkpoints contains distinct prefix lengths from 1 to n.
- Input limits: 0 <= n <= 200, 0 <= limits[i] <= 2, checkpoints is a subset of {1, ..., n}. A solution must handle n = 200 in about a second.

Worked example:
minimum_recoloring_prefix_xor_zero([1, 0, 1, 1], [1, 1, 1, 1], [1, 2, 4]) == 1
'''

ENTRY = "minimum_recoloring_prefix_xor_zero"


def brute(a, limits, checkpoints):
    n = len(a)
    best = None
    for mask in range(1 << n):
        y = [(mask >> i) & 1 for i in range(n)]
        if any(y[i] > limits[i] for i in range(n)):
            continue
        p = [0] * (n + 1)
        for i in range(n):
            p[i + 1] = p[i] ^ a[i] ^ y[i]
        if any(p[s] != 0 for s in checkpoints):
            continue
        cost = sum(y)
        if best is None or cost < best:
            best = cost
    return -1 if best is None else best


def gen_small(rng):
    tuples = [
        ([], [], []),
        ([0], [1], [1]),
        ([1], [1], [1]),
        ([1], [0], [1]),
        ([1], [1], []),
        ([1, 1], [1, 1], [1, 2]),
        ([1, 0], [0, 1], [1, 2]),
        ([0, 1, 1], [1, 0, 1], [2, 3]),
        ([1, 1, 1, 1], [1, 1, 1, 1], [1, 2, 3, 4]),
        ([1, 0, 1, 0, 1], [1, 1, 1, 1, 1], [5]),
        ([1, 1, 0, 0], [0, 1, 1, 1], [2, 4]),
        ([0, 0, 0], [0, 0, 0], [1, 2, 3]),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 5)
        a = [rng.randint(0, 1) for _ in range(n)]
        limits = [rng.randint(0, 1) for _ in range(n)]
        if n == 0:
            checkpoints = []
        else:
            k = rng.randint(0, n)
            checkpoints = sorted(rng.sample(list(range(1, n + 1)), k))
        tuples.append((a, limits, checkpoints))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 80
        a = [rng.randint(0, 1) for _ in range(n)]
        limits = [rng.randint(0, 1) for _ in range(n)]
        k = rng.randint(n // 2, n)
        checkpoints = sorted(rng.sample(list(range(1, n + 1)), k))
        tuples.append((a, limits, checkpoints))
    return tuples
