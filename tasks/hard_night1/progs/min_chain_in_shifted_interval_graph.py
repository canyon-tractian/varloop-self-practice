import itertools

SPEC = '''
min_chain_in_shifted_interval_graph(intervals, shift)

You are given weighted intervals and an integer shift. Each interval is a list [l, r, w], where l and r are integers with 0 <= l <= r <= 10**9 and w is an integer weight with 0 <= w <= 10**9. shift is an integer with 0 <= shift <= 10**9.

Define interval i to be shifted-contained in interval j, written i << j, iff:
    l_j + shift <= l_i and r_i <= r_j - shift.

A set of intervals is pairwise non-nesting iff for every distinct pair i, j in the set, neither i << j nor j << i holds.

Return the maximum possible total weight of a pairwise non-nesting subset of the given intervals. The empty subset has total weight 0.

Input size limits: len(intervals) is at most 3000. The solution must handle the largest sizes in about a second.

Worked example:
    intervals = [[1, 10, 5], [2, 9, 7], [3, 8, 4], [20, 30, 6]]
    shift = 1
    returns 13
    Explanation: the first three intervals are pairwise shifted-contained, so at most one of them can be chosen. Choosing the weight-7 interval [2, 9, 7] together with [20, 30, 6] gives total weight 7 + 6 = 13.
'''

ENTRY = "min_chain_in_shifted_interval_graph"

def brute(intervals, shift):
    n = len(intervals)
    best = 0
    for size in range(1, n + 1):
        for idxs in itertools.combinations(range(n), size):
            total = 0
            for i in idxs:
                total += intervals[i][2]
            ok = True
            for a in range(len(idxs)):
                i = idxs[a]
                li, ri, _ = intervals[i]
                for b in range(a + 1, len(idxs)):
                    j = idxs[b]
                    lj, rj, _ = intervals[j]
                    i_in_j = (lj + shift <= li and ri <= rj - shift)
                    j_in_i = (li + shift <= lj and rj <= ri - shift)
                    if i_in_j or j_in_i:
                        ok = False
                        break
                if not ok:
                    break
            if ok and total > best:
                best = total
    return best

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 5),
        ([[3, 7, 4]], 0),
        ([[3, 7, 4]], 10),
        ([[1, 10, 5], [2, 9, 7], [3, 8, 4], [20, 30, 6]], 1),
        ([[1, 10, 5], [2, 9, 7], [3, 8, 4], [20, 30, 6]], 0),
        ([[1, 10, 5], [1, 10, 9]], 0),
        ([[1, 10, 5], [1, 10, 9]], 1),
        ([[0, 100, 1], [10, 20, 100], [20, 30, 100], [30, 40, 100]], 2),
        ([[5, 5, 10], [5, 5, 20]], 0),
        ([[0, 10, 0], [0, 10, 0]], 0),
        ([[0, 10, 100], [0, 10, 100]], 0),
        ([[0, 10, 100], [0, 10, 100]], 1),
        ([[0, 10, 100], [0, 10, 100]], 10),
        ([[0, 100, 1], [1, 99, 2], [2, 98, 3], [3, 97, 4]], 1),
        ([[0, 100, 1], [1, 99, 2], [2, 98, 3], [3, 97, 4]], 50),
        ([[0, 10, 5], [5, 15, 5], [10, 20, 5]], 0),
        ([[0, 10, 5], [5, 15, 5], [10, 20, 5]], 5),
        ([[0, 10, 5], [5, 15, 5], [10, 20, 5]], 6),
        ([[0, 10, 7], [1, 9, 8], [2, 8, 9], [3, 7, 10], [4, 6, 11]], 1),
        ([[0, 10, 7], [1, 9, 8], [2, 8, 9], [3, 7, 10], [4, 6, 11]], 2),
        ([[0, 10, 7], [1, 9, 8], [2, 8, 9], [3, 7, 10], [4, 6, 11]], 3),
        ([[0, 10, 7], [1, 9, 8], [2, 8, 9], [3, 7, 10], [4, 6, 11]], 4),
        ([[0, 10, 7], [1, 9, 8], [2, 8, 9], [3, 7, 10], [4, 6, 11]], 5),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 7)
        intervals = []
        for _ in range(n):
            l = rng.randint(-5, 20)
            r = l + rng.randint(0, 15)
            w = rng.choice([0, 1, 2, 5, 10, 100])
            intervals.append([l, r, w])
        shift = rng.randint(0, 5)
        cases.append((intervals, shift))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 3000
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 10**9 - 1000)
            r = l + rng.randint(0, 1000)
            w = rng.randint(0, 10**9)
            intervals.append([l, r, w])
        shift = rng.randint(0, 100)
        cases.append((intervals, shift))
    return cases
