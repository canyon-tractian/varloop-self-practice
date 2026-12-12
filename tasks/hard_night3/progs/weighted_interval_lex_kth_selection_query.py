import itertools

SPEC = '''
weighted_interval_lex_kth_selection_query(intervals, k)

Given n intervals, each given as a 3-element list [l, r, w] with l < r and nonnegative integer weight w, and an integer k with 1 <= k <= n, find the lexicographically kth selected interval set under the following order.

A selection is a set of exactly k distinct interval indices whose intervals are pairwise non-overlapping: for any two selected indices i and j, either r_i <= l_j or r_j <= l_i. The weight of a selection is the sum of the weights of its intervals. Let M be the maximum weight achievable by any valid selection. Among all valid selections with weight M, order them by the tuple of their indices in increasing order, comparing tuples lexicographically. Return the kth such tuple as a list of indices, 1-based. If fewer than k optimal selections exist, return [].

Input limits: n <= 150, 1 <= k <= 20, l and r are integers up to 10^9, weights are nonnegative integers up to 10^9. The solution must handle the largest sizes in about a second.

Worked example:
intervals = [[0, 1, 10], [2, 3, 10], [4, 5, 10]]
k = 2
All three pairs are valid and have weight 20, so the optimal selections are [0, 1], [0, 2], [1, 2]. The 2nd lexicographically is [0, 2].
Return [0, 2].
'''

ENTRY = "weighted_interval_lex_kth_selection_query"

def brute(intervals, k):
    n = len(intervals)
    if k < 1 or k > n:
        return []
    best_weight = None
    optimal = []
    for idxs in itertools.combinations(range(n), k):
        ok = True
        for a in range(k):
            i = idxs[a]
            li, ri, _ = intervals[i]
            for b in range(a + 1, k):
                j = idxs[b]
                lj, rj, _ = intervals[j]
                if not (ri <= lj or rj <= li):
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        weight = sum(intervals[i][2] for i in idxs)
        if best_weight is None or weight > best_weight:
            best_weight = weight
            optimal = [idxs]
        elif weight == best_weight:
            optimal.append(idxs)
    optimal.sort()
    if k <= len(optimal):
        return list(optimal[k - 1])
    return []

def gen_small(rng):
    cases = [
        ([], 1),
        ([[0, 1, 0]], 1),
        ([[0, 1, 10], [2, 3, 10]], 1),
        ([[0, 1, 10], [2, 3, 10], [4, 5, 10]], 2),
        ([[0, 10, 100], [1, 2, 1], [3, 4, 1]], 2),
        ([[0, 1, 1], [2, 3, 2], [4, 5, 3]], 3),
        ([[0, 10, 1], [1, 2, 100]], 2),
        ([[0, 1, 10 ** 9], [2, 3, 10 ** 9]], 2),
        ([[0, 1, 7], [2, 3, 7], [4, 5, 7]], 1),
        ([[0, 1, 5], [2, 3, 5], [4, 5, 5], [6, 7, 5]], 2),
        ([[0, 5, 3], [4, 6, 3], [7, 8, 3]], 2),
        ([[0, 1, 1], [1, 2, 1], [2, 3, 1]], 2),
        ([[0, 2, 9], [1, 3, 9], [4, 5, 9]], 2),
        ([[0, 1, 4], [2, 3, 4], [4, 5, 4], [6, 7, 4], [8, 9, 4]], 3),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 5)
        intervals = []
        for i in range(n):
            intervals.append([2 * i, 2 * i + 1, rng.randint(0, 3)])
        k = rng.randint(1, n) if n else 1
        cases.append((intervals, k))
    return cases

def gen_large(rng):
    cases = []
    for offset in (0, 10, 20):
        intervals = []
        for i in range(150):
            intervals.append([2 * i + offset, 2 * i + offset + 1, 1])
        cases.append((intervals, 20))
    return cases
