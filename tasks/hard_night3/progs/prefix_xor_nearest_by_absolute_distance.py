SPEC = '''prefix_xor_nearest_by_absolute_distance(prefix_xors, queries)

Given a nonempty list prefix_xors of n integers and a list queries of m integers, all integers are in [0, 2**31 - 1]. For each query t, find the prefix xor value p that minimizes abs(p - t). If several values minimize the distance, choose the smallest such p. Return a list of m tuples (p, i), where i is the 0-based index of the leftmost occurrence of p in prefix_xors. If queries is empty, return [].

Limits: 1 <= n <= 200000, 0 <= m <= 200000. The solution must handle the largest sizes in about a second.

Worked example: prefix_xors=[3, 7, 3], queries=[5] -> [(3, 0)], because |3 - 5| = |7 - 5| = 2 and 3 is the smaller minimizing value; its leftmost occurrence is at index 0.'''

ENTRY = "prefix_xor_nearest_by_absolute_distance"

def brute(prefix_xors, queries):
    result = []
    for t in queries:
        best_d = None
        best_p = None
        for p in prefix_xors:
            d = abs(p - t)
            if best_d is None or d < best_d or (d == best_d and p < best_p):
                best_d = d
                best_p = p
        left = 0
        for i, p in enumerate(prefix_xors):
            if p == best_p:
                left = i
                break
        result.append((best_p, left))
    return result

def gen_small(rng):
    cases = [
        ([5], [5]),
        ([5], [10]),
        ([3, 7, 3], [5]),
        ([7, 3], [5]),
        ([10, 20, 30], [15]),
        ([0], [100]),
        ([2**31 - 1], [0]),
        ([1, 2, 3, 4, 5], [3]),
        ([100, 200, 300], [250]),
        ([8, 4, 12], [6]),
        ([9, 1, 9], [5]),
        ([6, 6, 6], [0]),
        ([2, 4, 6, 8], [5]),
        ([15, 25, 35], [20]),
        ([50, 10, 90], [50]),
        ([7, 7, 2], [3]),
        ([1, 100, 2, 99, 3], [50]),
        ([0, 100, 200], [150]),
        ([5, 5, 10], [7]),
        ([1000, 2000, 3000], [1500]),
        ([42], [100]),
        ([1, 2, 3], []),
        ([1, 2, 3], [2]),
        ([9, 8, 7, 6, 5, 4, 3, 2, 1], [5]),
        ([2**31 - 1, 0], [2**31 - 1]),
    ]
    for _ in range(30):
        n = rng.randint(1, 6)
        m = rng.randint(0, 6)
        vals = [rng.randint(0, 20) for _ in range(n)]
        qs = [rng.randint(0, 20) for _ in range(m)]
        cases.append((vals, qs))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        m = 200000
        vals = [rng.randint(0, 2**31 - 1) for _ in range(n)]
        qs = [rng.randint(0, 2**31 - 1) for _ in range(m)]
        cases.append((vals, qs))
    return cases
