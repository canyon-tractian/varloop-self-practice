import random

SPEC = '''
min_plus_convolution_chain_count(a, b, L)

Given two integer weight functions a and b, compute their min-plus convolution c:
    c[s] = min(a[i] + b[s - i] for valid i), for s = 0 .. len(a) + len(b) - 2.
If either a or b is empty, c is empty.

Build a directed acyclic graph on vertices 0 .. len(c) - 1 with an edge u -> v (u < v)
iff c[v] - c[u] <= v - u.

Count all chains of exactly L edges (L + 1 vertices) in this graph, i.e. all sequences
v_0 < v_1 < ... < v_L such that each consecutive pair (v_r, v_{r+1}) is an edge.
Return the exact integer count.

Input limits:
- a and b are lists of ints, each length 0 .. 220.
- L is an int, 1 <= L <= 4.
- values in a and b are ints with absolute value <= 10^9.
- The solution must handle the largest inputs in about one second.

Worked example:
    a = [1, 2]
    b = [3, 4]
    L = 1
    c = [4, 5, 6]
    edges are 0 -> 1, 0 -> 2, and 1 -> 2.
    return 3
'''

ENTRY = "min_plus_convolution_chain_count"


def brute(a, b, L):
    if not a or not b:
        return 0
    n, m = len(a), len(b)
    c = []
    for s in range(n + m - 1):
        best = None
        for i in range(max(0, s - m + 1), min(n, s + 1)):
            j = s - i
            val = a[i] + b[j]
            if best is None or val < best:
                best = val
        c.append(best)
    size = len(c)
    adj = [[] for _ in range(size)]
    for u in range(size):
        for v in range(u + 1, size):
            if c[v] - c[u] <= v - u:
                adj[u].append(v)

    def count_from(start, depth):
        if depth == L:
            return 1
        total = 0
        for nxt in adj[start]:
            total += count_from(nxt, depth + 1)
        return total

    return sum(count_from(v, 0) for v in range(size))


def gen_small(rng):
    cases = [
        ([], [], 1),
        ([], [3], 1),
        ([5], [], 2),
        ([], [], 4),
        ([7], [8], 1),
        ([1], [2], 1),
        ([1, 2], [3], 1),
        ([1, 2], [3, 4], 1),
        ([1, 2], [3, 4], 2),
        ([0, 0, 0], [0, 0], 2),
        ([10**9, -10**9], [10**9, -10**9], 2),
        ([5, 5, 5], [5, 5], 1),
        ([1, 2, 3], [4, 5], 2),
        ([2, 1], [3, 4], 1),
        ([1, 1, 1, 1], [1, 1], 2),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 3)
        m = rng.randint(0, 3)
        L = rng.randint(1, 2)
        a = [rng.randint(-5, 5) for _ in range(n)]
        b = [rng.randint(-5, 5) for _ in range(m)]
        cases.append((a, b, L))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = rng.randint(200, 220)
        m = rng.randint(200, 220)
        L = rng.choice([3, 4])
        a = [rng.randint(-10**9, 10**9) for _ in range(n)]
        b = [rng.randint(-10**9, 10**9) for _ in range(m)]
        cases.append((a, b, L))
    return cases
