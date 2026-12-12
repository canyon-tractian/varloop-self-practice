SPEC = '''
count_noncrossing_perfect_matchings_with_xor_budget(labels, budget)

Points are arranged on a circle in the given cyclic order. `labels` is a list of nonnegative integers, one label per point. `budget` is a nonnegative integer.

A perfect matching pairs all points. The weight of a pair is the bitwise XOR of the two point labels. The total weight of a matching is the sum of its pair weights.

A matching is noncrossing when no two chords cross. For two pairs with normalized endpoints `(a, b)` and `(c, d)`, where `a < b` and `c < d`, the chords cross iff `a < c < b < d` or `c < a < d < b`.

Return the number of noncrossing perfect matchings whose total weight is at most `budget`. If `len(labels)` is odd, return `0`.

Input limits: `0 <= len(labels) <= 40`, `0 <= budget <= 255`, and each label is a nonnegative integer. The largest cases have `len(labels) == 40` and `budget == 255`; a correct solution must handle them in about a second.

Worked example:
`count_noncrossing_perfect_matchings_with_xor_budget([1, 2, 3, 4], 6)` returns `1`.
'''

ENTRY = "count_noncrossing_perfect_matchings_with_xor_budget"

def brute(labels, budget):
    n = len(labels)
    if n % 2:
        return 0
    if n == 0:
        return 1

    used = [False] * n
    pairs = []
    state = {"total": 0, "count": 0}

    def noncrossing(ps):
        for i in range(len(ps)):
            a, b = ps[i]
            for j in range(i + 1, len(ps)):
                c, d = ps[j]
                if (a < c < b < d) or (c < a < d < b):
                    return False
        return True

    def rec(i):
        if i == n:
            if state["total"] <= budget and noncrossing(pairs):
                state["count"] += 1
            return
        if used[i]:
            rec(i + 1)
            return
        for j in range(i + 1, n):
            if used[j]:
                continue
            w = labels[i] ^ labels[j]
            if state["total"] + w > budget:
                continue
            used[i] = True
            used[j] = True
            pairs.append((i, j))
            state["total"] += w
            rec(i + 1)
            state["total"] -= w
            pairs.pop()
            used[i] = False
            used[j] = False

    rec(0)
    return state["count"]

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 255),
        ([7], 0),
        ([7], 255),
        ([1, 2], 3),
        ([1, 2], 2),
        ([1, 2], 0),
        ([1, 2, 3, 4], 6),
        ([1, 2, 3, 4], 5),
        ([1, 2, 3, 4], 10),
        ([0, 2**31 - 1, 5, 9], 0),
        ([0, 2**31 - 1, 5, 9], 255),
        ([7, 7], 0),
        ([7, 7], 1),
        ([1, 2, 3, 4, 5, 6], 0),
        ([1, 2, 3, 4, 5, 6], 100),
        ([3, 1, 4, 1, 5, 9, 2, 6], 10),
        ([3, 1, 4, 1, 5, 9, 2, 6], 255),
        ([0, 1, 2, 3, 4, 5, 6, 7], 7),
        ([0, 1, 2, 3, 4, 5, 6, 7], 0),
    ]
    while len(cases) < 28:
        n = rng.choice([0, 2, 4, 6, 8, 10])
        labels = [rng.randint(0, 15) for _ in range(n)]
        budget = rng.randint(0, 255)
        cases.append((labels, budget))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        labels = rng.sample(list(range(0, 256)), 40)
        cases.append((labels, 255))
    return cases
