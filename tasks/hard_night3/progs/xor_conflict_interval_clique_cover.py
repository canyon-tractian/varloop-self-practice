SPEC = '''
xor_conflict_interval_clique_cover

Signature:
    xor_conflict_interval_clique_cover(intervals, budget)

Input:
    intervals: list of n tuples (l, r, w), where 0 <= l, r < 2^20, w is a positive integer weight.
    budget: positive integer.
    n is at most 2000.

Definitions:
    For interval i = (l_i, r_i, w_i), define key k_i = l_i XOR r_i.
    Two intervals i and j conflict iff (k_i & k_j) != 0, where & is bitwise AND.
    A class is conflict-free iff no two intervals in it conflict.
    Every class's total weight must be <= budget.
    All labels must be assigned to classes. Classes are unordered.

Return:
    The minimum number of conflict-free classes whose total weight is at most budget
    for every class. Return -1 if some interval has weight > budget.
    Return 0 for empty input.

Limits:
    The solution must handle n = 2000 in about one second.

Worked example:
    intervals = [(0, 1, 2), (0, 1, 2), (0, 2, 3)]
    budget = 5
    Keys are 1, 1, 2. The first two intervals conflict; the third does not conflict with either.
    A valid partition is {0, 2} with weight 2 + 3 = 5 and {1} with weight 2.
    One class is impossible because the first two intervals conflict.
    Return 2.
'''

ENTRY = "xor_conflict_interval_clique_cover"


def brute(intervals, budget):
    n = len(intervals)
    if any(w > budget for _, _, w in intervals):
        return -1
    if n == 0:
        return 0

    keys = [l ^ r for l, r, w in intervals]

    def conflict(i, j):
        return (keys[i] & keys[j]) != 0

    def partitions(items, k):
        if k == 1:
            yield [list(items)]
            return
        first = items[0]
        rest = list(items[1:])
        m = len(rest)
        for mask in range(1, 1 << m):
            group = [first] + [rest[i] for i in range(m) if (mask >> i) & 1]
            remaining = [x for x in rest if x not in group]
            for groups in partitions(remaining, k - 1):
                yield [group] + groups

    for k in range(1, n + 1):
        for groups in partitions(list(range(n)), k):
            ok = True
            for group in groups:
                if sum(intervals[i][2] for i in group) > budget:
                    ok = False
                    break
                for a in range(len(group)):
                    for b in range(a + 1, len(group)):
                        if conflict(group[a], group[b]):
                            ok = False
                            break
                    if not ok:
                        break
                if not ok:
                    break
            if ok:
                return k
    return -1


def gen_small(rng):
    cases = [
        ([], 5),
        ([(0, 1, 3)], 5),
        ([(0, 1, 6)], 5),
        ([(0, 1, 2), (0, 1, 2)], 5),
        ([(0, 1, 2), (0, 2, 3)], 5),
        ([(0, 1, 2), (0, 1, 2), (0, 2, 3)], 5),
        ([(0, 0, 4), (0, 0, 4)], 4),
        ([(1, 1, 3), (1, 1, 3)], 6),
        ([(0, 3, 1), (0, 3, 1), (0, 3, 1)], 2),
        ([(0, 3, 2), (0, 3, 2)], 3),
        ([(0, 3, 4)], 3),
        ([(0, 1, 5), (0, 2, 5)], 5),
    ]
    for _ in range(18):
        n = rng.randint(0, 5)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 3)
            r = rng.randint(0, 3)
            w = rng.randint(1, 5)
            intervals.append((l, r, w))
        cases.append((intervals, rng.randint(1, 10)))
    return cases


def gen_large(rng):
    no_conflict = [(0, 0, rng.randint(1, 50)) for _ in range(2000)]
    complete_conflict = [(0, 1, rng.randint(1, 50)) for _ in range(2000)]
    mixed = [(0, 1, rng.randint(1, 50)) for _ in range(50)] + [
        (0, 2, rng.randint(1, 50)) for _ in range(1950)
    ]
    return [
        (no_conflict, 1000),
        (complete_conflict, 1000),
        (mixed, 1000),
    ]
