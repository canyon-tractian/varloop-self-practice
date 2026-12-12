SPEC = '''
rectangular_toggle_min_xor_prefix_batch(n, m, toggles, queries)

You are given an n by m binary matrix initially all zeros. Coordinates are 0-based and inclusive. Each toggle (r1, c1, r2, c2) flips every cell in the inclusive rectangle. After all toggles are applied, for each query rectangle (r1, c1, r2, c2), read the rectangle row-major as a binary sequence s. Let p_i be the xor of the first i elements of s (i from 1 to len(s)), and let T be the xor of all elements of s (equivalently p_len(s)). Return the smallest i in [1, len(s)] such that p_i == T. If queries is empty, return [].

Return a list of integers, one per query, in the same order as queries.

Limits: 1 <= n, m <= 2500; 0 <= len(toggles) <= 100; 0 <= len(queries) <= 100. All rectangles are valid. The solution must handle the largest sizes in about one second.

Worked example: n=2, m=2, toggles=[(0, 0, 1, 1)], queries=[(0, 0, 1, 1)]. The matrix becomes all ones. The query sequence is [1, 1, 1, 1]. Prefix xors are 1, 0, 1, 0 and T=0. The smallest i with p_i == T is 2, so the return value is [2].
'''

ENTRY = "rectangular_toggle_min_xor_prefix_batch"

def brute(n, m, toggles, queries):
    a = [[0 for _ in range(m)] for _ in range(n)]
    for r1, c1, r2, c2 in toggles:
        for r in range(r1, r2 + 1):
            for c in range(c1, c2 + 1):
                a[r][c] ^= 1
    out = []
    for r1, c1, r2, c2 in queries:
        s = []
        for r in range(r1, r2 + 1):
            for c in range(c1, c2 + 1):
                s.append(a[r][c])
        total = 0
        for x in s:
            total ^= x
        p = 0
        answer = len(s)
        for i, x in enumerate(s, start=1):
            p ^= x
            if p == total:
                answer = i
                break
        out.append(answer)
    return out

def gen_small(rng):
    cases = [
        (1, 1, [], [(0, 0, 0, 0)]),
        (1, 1, [(0, 0, 0, 0)], [(0, 0, 0, 0)]),
        (1, 2, [], [(0, 0, 0, 1)]),
        (1, 2, [(0, 0, 0, 0)], [(0, 0, 0, 1)]),
        (1, 2, [(0, 0, 0, 1)], [(0, 0, 0, 1)]),
        (2, 2, [], [(0, 0, 1, 1)]),
        (2, 2, [(0, 0, 1, 1)], [(0, 0, 1, 1)]),
        (2, 2, [(0, 0, 0, 0)], [(0, 0, 1, 1)]),
        (2, 2, [(0, 0, 0, 0), (1, 1, 1, 1)], [(0, 0, 1, 1)]),
        (2, 2, [(0, 0, 0, 0), (0, 1, 0, 1)], [(0, 0, 1, 1)]),
        (3, 3, [], [(1, 1, 1, 1)]),
        (3, 3, [(0, 0, 2, 2)], [(0, 0, 2, 2)]),
        (3, 3, [(0, 0, 2, 2), (0, 0, 0, 0)], [(0, 0, 2, 2)]),
        (2, 3, [(0, 0, 1, 2)], [(0, 0, 1, 2)]),
        (2, 3, [(0, 0, 0, 2)], [(0, 0, 1, 2)]),
        (2, 3, [(0, 0, 0, 1), (1, 0, 1, 1)], [(0, 0, 1, 2)]),
        (1, 4, [(0, 0, 0, 3)], [(0, 0, 0, 3)]),
        (1, 4, [(0, 0, 0, 1), (0, 2, 0, 3)], [(0, 0, 0, 3)]),
        (1, 4, [(0, 0, 0, 0), (0, 1, 0, 1), (0, 2, 0, 2)], [(0, 0, 0, 3)]),
        (4, 1, [(0, 0, 3, 0)], [(0, 0, 3, 0)]),
        (2, 2, [(0, 0, 0, 0), (0, 1, 0, 1), (1, 0, 1, 0), (1, 1, 1, 1)], [(0, 0, 1, 1)]),
        (2, 2, [(0, 0, 1, 1), (0, 0, 1, 1)], [(0, 0, 1, 1)]),
        (2, 2, [(0, 0, 0, 1), (1, 0, 1, 1)], [(0, 0, 1, 1)]),
        (2, 2, [(0, 0, 0, 0), (0, 1, 0, 1), (1, 0, 1, 0)], [(0, 0, 1, 1)]),
        (2, 2, [(0, 0, 0, 0), (0, 1, 0, 1), (1, 0, 1, 0), (1, 1, 1, 1)], [(0, 0, 1, 1), (0, 0, 0, 0)]),
    ]
    for _ in range(20):
        n = rng.randint(1, 4)
        m = rng.randint(1, 4)
        toggles = []
        for _ in range(rng.randint(0, 4)):
            r1 = rng.randint(0, n - 1)
            r2 = rng.randint(0, n - 1)
            c1 = rng.randint(0, m - 1)
            c2 = rng.randint(0, m - 1)
            r1, r2 = sorted((r1, r2))
            c1, c2 = sorted((c1, c2))
            toggles.append((r1, c1, r2, c2))
        queries = []
        for _ in range(rng.randint(1, 3)):
            r1 = rng.randint(0, n - 1)
            r2 = rng.randint(0, n - 1)
            c1 = rng.randint(0, m - 1)
            c2 = rng.randint(0, m - 1)
            r1, r2 = sorted((r1, r2))
            c1, c2 = sorted((c1, c2))
            queries.append((r1, c1, r2, c2))
        cases.append((n, m, toggles, queries))
    return cases

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 2500
        m = 2500
        toggles = []
        for _ in range(100):
            r1 = rng.randint(0, n - 1)
            r2 = rng.randint(0, n - 1)
            c1 = rng.randint(0, m - 1)
            c2 = rng.randint(0, m - 1)
            r1, r2 = sorted((r1, r2))
            c1, c2 = sorted((c1, c2))
            toggles.append((r1, c1, r2, c2))
        queries = []
        for _ in range(100):
            r1 = rng.randint(0, n - 1)
            r2 = rng.randint(0, n - 1)
            c1 = rng.randint(0, m - 1)
            c2 = rng.randint(0, m - 1)
            r1, r2 = sorted((r1, r2))
            c1, c2 = sorted((c1, c2))
            queries.append((r1, c1, r2, c2))
        out.append((n, m, toggles, queries))
    return out
