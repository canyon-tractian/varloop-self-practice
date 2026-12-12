import random
import itertools

SPEC = '''
minimum_bottleneck_xor_matching(left, right, forbidden)

You are given two lists left and right of equal length n. The edge weight between left index i and right index j is left[i] ^ right[j]. The list forbidden contains forbidden pairs [i, j] that may not be used.

A perfect matching is a permutation perm of range(n) such that (i, perm[i]) is not forbidden for every i. The bottleneck of a matching is the maximum edge weight among its n matched edges. Return the minimum bottleneck over all valid perfect matchings. If no valid perfect matching exists, return None. For n = 0, return 0.

Rules:
- Indices are 0-based.
- left and right contain nonnegative integers.
- forbidden contains lists or tuples of two integers.
- Return a plain integer or None.
- Input size limits: n <= 60, integer values < 2^20, forbidden size <= 200.
- The solution must handle the largest allowed sizes in about a second.

Worked example:
minimum_bottleneck_xor_matching([1, 2], [3, 1], [])
The valid matchings have bottlenecks 3 for perm [0, 1] and 1 for perm [1, 0], so the return value is 1.
'''

ENTRY = "minimum_bottleneck_xor_matching"


def brute(left, right, forbidden):
    n = len(left)
    if n == 0:
        return 0
    forb = set((int(p[0]), int(p[1])) for p in forbidden)
    best = None
    for perm in itertools.permutations(range(n)):
        ok = True
        vals = []
        for i in range(n):
            j = perm[i]
            if (i, j) in forb:
                ok = False
                break
            vals.append(left[i] ^ right[j])
        if not ok:
            continue
        b = max(vals)
        if best is None or b < best:
            best = b
    return best


def gen_small(rng):
    tuples = [
        ([], [], []),
        ([5], [7], []),
        ([5], [7], [[0, 0]]),
        ([0], [0], []),
        ([3, 5], [5, 3], []),
        ([1, 1], [1, 1], []),
        ([1, 2], [3, 4], [[0, 0], [0, 1], [1, 0], [1, 1]]),
        ([2, 4, 6], [6, 4, 2], []),
        ([7, 7, 7], [7, 7, 7], []),
        ([2 ** 20 - 1, 0], [2 ** 20 - 1, 2 ** 20 - 1], []),
        ([9, 3, 8, 1], [1, 8, 3, 9], [[0, 0]]),
        ([4, 5, 6, 7], [7, 6, 5, 4], [[0, 3], [1, 2], [2, 1], [3, 0]]),
        ([2 ** 20 - 1], [2 ** 20 - 1], []),
        ([8, 15], [15, 8], [[0, 1], [1, 0]]),
        ([1, 2, 3], [4, 5, 6], [[0, 0], [1, 1], [2, 2]]),
        ([10, 20, 30, 40, 50], [50, 40, 30, 20, 10], []),
        ([0, 0, 0], [0, 0, 0], [[0, 0], [1, 1], [2, 2]]),
        ([2, 3], [3, 2], [[0, 1]]),
        ([6, 1, 4], [4, 6, 1], [[0, 1], [1, 2], [2, 0]]),
        ([13, 11, 7], [7, 13, 11], []),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 4)
        left = [rng.randint(0, 15) for _ in range(n)]
        right = [rng.randint(0, 15) for _ in range(n)]
        forbidden = []
        for i in range(n):
            for j in range(n):
                if rng.random() < 0.18:
                    forbidden.append([i, j])
        tuples.append((left, right, forbidden))
    return tuples


def gen_large(rng):
    n = 60
    tuples = []
    for _ in range(3):
        left = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        right = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        forbidden = [[i, (i + 1) % n] for i in range(0, n, 9)]
        tuples.append((left, right, forbidden))
    return tuples
