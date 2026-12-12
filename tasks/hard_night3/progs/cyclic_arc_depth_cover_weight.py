SPEC = '''
cyclic_arc_depth_cover_weight(n, depths, candidates)

You are given a ring of n arcs, indexed 0, 1, ..., n-1 clockwise. Each arc i has a prescribed nonnegative integer depth depths[i].

A circular arc candidate is a tuple (start, length, weight), where start is an arc index, length is an integer between 1 and n, and weight is a nonnegative integer. The candidate covers the consecutive arcs

    (start + j) mod n

for j = 0, 1, ..., length - 1.

Choose a subset of the candidate arcs, each candidate at most once, so that every arc i is covered by at least depths[i] chosen arcs. Minimize the sum of the weights of the chosen candidates.

Return the minimum total weight as an integer. Return -1 if no subset can satisfy all depth requirements.

Input size limits:
- 1 <= n <= 100
- 0 <= len(candidates) <= 80
- 0 <= depths[i] <= 3
- 1 <= length <= n
- 0 <= weight <= 1000
- depths has length n

The solution must handle the largest inputs in about one second.

Worked example:
cyclic_arc_depth_cover_weight(3, [1, 1, 1], [(0, 2, 4), (1, 2, 4), (2, 2, 4), (0, 3, 9)])
returns 8

Explanation: choose candidates (0, 2, 4) and (2, 2, 4); they cover arcs 0, 1, and 2, with total weight 8.
'''

ENTRY = "cyclic_arc_depth_cover_weight"

def brute(n, depths, candidates):
    best = None
    m = len(candidates)
    for mask in range(1, 1 << m):
        coverage = [0] * n
        total = 0
        for j in range(m):
            if (mask >> j) & 1:
                start, length, weight = candidates[j]
                total += weight
                for k in range(length):
                    coverage[(start + k) % n] += 1
        if all(coverage[i] >= depths[i] for i in range(n)):
            if best is None or total < best:
                best = total
    return best if best is not None else -1

def gen_small(rng):
    cases = [
        (1, [0], []),
        (1, [1], []),
        (1, [1], [(0, 1, 7)]),
        (1, [2], [(0, 1, 5)]),
        (2, [1, 1], [(0, 2, 3)]),
        (2, [1, 1], [(0, 1, 4), (1, 1, 4)]),
        (2, [2, 2], [(0, 1, 2), (1, 1, 2)]),
        (3, [1, 1, 1], [(0, 2, 4), (1, 2, 4), (2, 2, 4), (0, 3, 9)]),
        (3, [0, 0, 0], [(0, 1, 100)]),
        (4, [1, 0, 1, 0], [(0, 2, 5), (2, 2, 5)]),
        (4, [1, 1, 1, 1], [(0, 4, 10)]),
        (4, [1, 1, 1, 1], [(0, 2, 6), (1, 2, 6), (2, 2, 6), (3, 2, 6)]),
        (5, [2, 2, 2, 2, 2], [(0, 5, 50)]),
        (5, [1, 2, 1, 2, 1], [(0, 3, 7), (2, 3, 7), (4, 2, 3)]),
        (2, [1, 1], [(0, 1, 0), (1, 1, 0)]),
        (3, [1, 1, 1], [(0, 1, 1), (1, 1, 1), (2, 1, 1)]),
        (3, [1, 1, 1], [(0, 3, 2), (0, 2, 5), (1, 2, 5), (2, 2, 5)]),
        (4, [1, 1, 1, 1], [(0, 2, 1), (1, 2, 1), (2, 2, 1), (3, 2, 1)]),
        (4, [2, 2, 2, 2], [(0, 4, 8)]),
        (5, [1, 1, 1, 1, 1], [(0, 2, 2), (1, 2, 2), (2, 2, 2), (3, 2, 2), (4, 2, 2)]),
        (5, [0, 1, 0, 1, 0], [(1, 2, 3), (3, 2, 3)]),
        (6, [1, 1, 1, 1, 1, 1], [(0, 6, 20)]),
        (6, [1, 1, 1, 1, 1, 1], [(0, 3, 4), (3, 3, 4)]),
        (6, [1, 1, 1, 1, 1, 1], [(0, 2, 3), (2, 2, 3), (4, 2, 3)]),
        (6, [1, 1, 1, 1, 1, 1], [(0, 1, 9), (1, 1, 9), (2, 1, 9), (3, 1, 9), (4, 1, 9), (5, 1, 9)]),
    ]
    while len(cases) < 25:
        n = rng.randint(1, 5)
        depths = [rng.randint(0, 2) for _ in range(n)]
        m = rng.randint(0, 4)
        candidates = []
        for _ in range(m):
            start = rng.randint(0, n - 1)
            length = rng.randint(1, n)
            weight = rng.randint(0, 9)
            candidates.append((start, length, weight))
        cases.append((n, depths, candidates))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100
        depths = [rng.randint(0, 3) for _ in range(n)]
        candidates = [(0, n, 1000)]
        while len(candidates) < 80:
            start = rng.randint(0, n - 1)
            length = rng.randint(1, n)
            weight = rng.randint(0, 1000)
            candidates.append((start, length, weight))
        cases.append((n, depths, candidates))
    return cases
