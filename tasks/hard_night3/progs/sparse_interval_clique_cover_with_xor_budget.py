import random

SPEC = '''
sparse_interval_clique_cover_with_xor_budget

Signature:
sparse_interval_clique_cover_with_xor_budget(intervals, budget)

Input:
- intervals: list of n tuples (left, right, weight, bit), where 0 <= left < right <= 10**9, 1 <= weight <= 10**9, and bit in {0, 1}.
- budget: 0 or 1.
- n may be as large as 2000.

Definitions:
- Two intervals i and j conflict iff left_i < right_j and left_j < right_i and bit_i != bit_j.
- A chosen set S is a cover if every conflicting pair has at least one endpoint in S.
- S satisfies the xor budget if the xor of bit_i for i in S equals budget.
- Minimize the sum of weights of chosen intervals. If several minimum-weight covers exist, return the lexicographically smallest sorted list of 0-based indices.

Return:
- (min_weight, chosen_indices), where chosen_indices is sorted ascending.
- (None, []) if no chosen set satisfies both conditions.

Limits:
- n <= 2000.
- The solution must handle all three large tests in about one second.

Worked example:
intervals = [(0, 10, 5, 0), (1, 2, 3, 1), (3, 4, 4, 1)]
budget = 1
Conflicts are (0, 1) and (0, 2). A valid minimum cover is {0, 1}: it hits both conflicts, the xor of the chosen bits is 0 xor 1 = 1, and the weight is 5 + 3 = 8.
Return: (8, [0, 1])
'''

ENTRY = "sparse_interval_clique_cover_with_xor_budget"

def brute(intervals, budget):
    n = len(intervals)
    best_weight = None
    best_chosen = None
    for mask in range(1, 1 << n):
        chosen = [i for i in range(n) if (mask >> i) & 1]
        xor = 0
        for i in chosen:
            xor ^= intervals[i][3]
        if xor != budget:
            continue
        ok = True
        for i in range(n):
            if not ok:
                break
            li, ri = intervals[i][0], intervals[i][1]
            for j in range(i + 1, n):
                lj, rj = intervals[j][0], intervals[j][1]
                if li < rj and lj < ri and intervals[i][3] != intervals[j][3]:
                    if i not in chosen and j not in chosen:
                        ok = False
                        break
        if not ok:
            continue
        weight = 0
        for i in chosen:
            weight += intervals[i][2]
        if best_weight is None or weight < best_weight or (weight == best_weight and chosen < best_chosen):
            best_weight = weight
            best_chosen = chosen
    if best_weight is None:
        return (None, [])
    return (best_weight, best_chosen)

def gen_small(rng):
    tuples = [
        ([], 0),
        ([], 1),
        ([(0, 10, 5, 0)], 0),
        ([(0, 10, 5, 0)], 1),
        ([(0, 10, 5, 1)], 1),
        ([(0, 10, 5, 1)], 0),
        ([(0, 1, 1, 0), (2, 3, 2, 1)], 1),
        ([(0, 1, 1, 0), (2, 3, 2, 1)], 0),
        ([(0, 10, 5, 0), (1, 2, 3, 0)], 0),
        ([(0, 10, 5, 0), (1, 2, 3, 0)], 1),
        ([(0, 10, 5, 0), (1, 2, 3, 1)], 1),
        ([(0, 10, 5, 0), (1, 2, 3, 1)], 0),
        ([(0, 10, 5, 0), (1, 2, 3, 1), (3, 4, 4, 1)], 1),
        ([(0, 10, 5, 0), (1, 2, 5, 1)], 1),
        ([(0, 10, 5, 0), (1, 2, 5, 1)], 0),
        ([(0, 10, 5, 0), (1, 2, 3, 0), (4, 5, 7, 0)], 1),
        ([(0, 10, 5, 0), (1, 2, 3, 1), (4, 5, 7, 1)], 0),
        ([(0, 10, 5, 0), (1, 2, 3, 1), (4, 5, 7, 1)], 1),
        ([(0, 10, 5, 0), (1, 2, 3, 1), (4, 5, 7, 0)], 1),
        ([(0, 10, 5, 0), (1, 2, 3, 1), (4, 5, 7, 0)], 0),
        ([(0, 10, 5, 1), (1, 2, 3, 1)], 0),
        ([(0, 10, 5, 1), (1, 2, 3, 1)], 1),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 7)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 10)
            r = l + rng.randint(1, 5)
            w = rng.randint(1, 20)
            b = rng.randint(0, 1)
            intervals.append((l, r, w, b))
        tuples.append((intervals, rng.randint(0, 1)))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 2000
        intervals = []
        for _ in range(n):
            intervals.append((0, 10 ** 9, rng.randint(1, 10 ** 9), rng.randint(0, 1)))
        tuples.append((intervals, rng.randint(0, 1)))
    return tuples
