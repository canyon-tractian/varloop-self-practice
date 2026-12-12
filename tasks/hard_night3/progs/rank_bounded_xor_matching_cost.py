import itertools

SPEC = '''
rank_bounded_xor_matching_cost(left, right)

left and right are lists of n items, where each item is a tuple (value, rank, budget).
value is an integer in [0, 255]. rank is an integer in [0, n - 1]. budget is an integer >= 0.
A perfect matching pairs every left item with a distinct right item.
For a pair (left item l, right item r), define pair_rank = max(l.rank, r.rank).
The pair is allowed iff pair_rank < min(l.budget, r.budget).
The cost of an allowed pair is l.value XOR r.value.
Return the minimum possible sum of pair costs over all perfect matchings whose pairs are all allowed.
Return -1 if no perfect matching satisfies the constraint.
The empty input returns 0.

Input size limits: 0 <= n <= 250, values in [0, 255], ranks in [0, n - 1], budgets in [0, n + 2].
A correct solution must handle the largest sizes in about a second.

Worked example:
left = [(1, 0, 2), (2, 1, 2)]
right = [(3, 0, 2), (1, 1, 2)]
Allowed pair costs are:
(0,0): 1 XOR 3 = 2, pair_rank 0 < 2
(0,1): 1 XOR 1 = 0, pair_rank 1 < 2
(1,0): 2 XOR 3 = 1, pair_rank 1 < 2
(1,1): 2 XOR 1 = 3, pair_rank 1 < 2
The matching (0->1, 1->0) costs 0 + 1 = 1, so the return value is 1.
'''

ENTRY = "rank_bounded_xor_matching_cost"

def brute(left, right):
    n = len(left)
    if len(right) != n:
        return -1
    if n == 0:
        return 0
    best = None
    for perm in itertools.permutations(range(n)):
        total = 0
        ok = True
        for i in range(n):
            j = perm[i]
            lv, lr, lb = left[i]
            rv, rr, rb = right[j]
            pair_rank = max(lr, rr)
            if pair_rank >= min(lb, rb):
                ok = False
                break
            total += lv ^ rv
        if ok:
            if best is None or total < best:
                best = total
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        ([], []),
        ([(5, 0, 10)], [(7, 0, 10)]),
        ([(0, 0, 0)], [(0, 0, 0)]),
        ([(1, 0, 1)], [(1, 0, 1)]),
        ([(1, 0, 0)], [(1, 0, 5)]),
        ([(1, 0, 5), (2, 1, 5)], [(3, 0, 5), (1, 1, 5)]),
        ([(1, 0, 5), (1, 1, 5)], [(1, 0, 5), (1, 1, 5)]),
        ([(255, 0, 3), (0, 1, 3)], [(255, 0, 3), (0, 1, 3)]),
        ([(255, 2, 2), (0, 0, 2)], [(255, 2, 2), (0, 0, 2)]),
        ([(7, 0, 1), (8, 1, 1)], [(7, 0, 1), (8, 1, 1)]),
    ]
    for _ in range(30):
        n = rng.randint(0, 4)
        left = [
            (rng.randint(0, 7), rng.randint(0, n - 1) if n else 0, rng.randint(0, n + 1))
            for _ in range(n)
        ]
        right = [
            (rng.randint(0, 7), rng.randint(0, n - 1) if n else 0, rng.randint(0, n + 1))
            for _ in range(n)
        ]
        cases.append((left, right))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 250
        left = [
            (rng.randint(0, 255), rng.randint(0, n - 1), n + rng.randint(0, 2))
            for _ in range(n)
        ]
        right = [
            (rng.randint(0, 255), rng.randint(0, n - 1), n + rng.randint(0, 2))
            for _ in range(n)
        ]
        cases.append((left, right))
    return cases
