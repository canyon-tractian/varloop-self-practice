SPEC = '''
weighted_interval_stabbing_bouquet_min_cover_v3(demands, candidates, mandatory)

You are given distinct integer demand points. A candidate interval is a triple (left, right, weight) with left <= right and a positive integer weight. You may choose any subset of candidate intervals. Every index in mandatory must be chosen. For every demand point d, the number of chosen intervals whose closed interval contains d must be odd. Return the minimum total weight of a chosen subset, or -1 if no subset satisfies the constraints.

Input size limits: len(demands) <= 200, len(candidates) <= 400, len(mandatory) <= 100, coordinates are integers from 0 to 10^9, and weights are integers from 1 to 1000. A correct solution must handle the largest limits in about one second.

Worked example: demands=[1, 2], candidates=[(1, 2, 5), (1, 1, 2), (2, 2, 2)], mandatory=[]. Choosing (1, 2, 5) costs 5 and satisfies both demands. Choosing (1, 1, 2) and (2, 2, 2) costs 4 and also satisfies both demands. Return 4.
'''

ENTRY = "weighted_interval_stabbing_bouquet_min_cover_v3"

def brute(demands, candidates, mandatory):
    demands = list(demands)
    candidates = list(candidates)
    mandatory = list(mandatory)
    mandatory_set = set(mandatory)
    free = [i for i in range(len(candidates)) if i not in mandatory_set]

    base = 0
    for i in mandatory_set:
        base += candidates[i][2]

    best = None
    for mask in range(1 << len(free)):
        parity = [0] * len(demands)
        weight = base
        chosen = list(mandatory_set)
        for bit, i in enumerate(free):
            if (mask >> bit) & 1:
                chosen.append(i)
                weight += candidates[i][2]

        for i in chosen:
            left, right, _ = candidates[i]
            for j, d in enumerate(demands):
                if left <= d <= right:
                    parity[j] ^= 1

        if all(p == 1 for p in parity):
            if best is None or weight < best:
                best = weight

    if best is None:
        return -1
    return best

def gen_small(rng):
    cases = [
        ([], [], []),
        ([], [(0, 0, 5)], []),
        ([5], [], []),
        ([5], [(5, 5, 3)], []),
        ([5], [(5, 5, 3), (5, 5, 7)], []),
        ([5], [(0, 10, 10), (5, 5, 4)], []),
        ([1, 2], [(1, 2, 5), (1, 1, 2), (2, 2, 2)], []),
        ([1, 2], [(1, 2, 4), (1, 1, 2), (2, 2, 2)], []),
        ([1, 2], [(1, 2, 5), (1, 1, 2), (2, 2, 2)], [0]),
        ([1], [(1, 1, 3), (1, 1, 9)], [0]),
        ([1], [(1, 1, 3), (1, 1, 9)], [0, 1]),
        ([0, 100], [(0, 100, 1)], []),
        ([3], [(2, 4, 8), (3, 3, 2)], []),
        ([1, 2, 3], [(1, 3, 9), (1, 1, 1), (2, 2, 1), (3, 3, 1)], []),
    ]

    while len(cases) < 30:
        dcount = rng.randint(0, 4)
        demands = sorted(rng.sample(range(0, 5), dcount))
        ccount = rng.randint(0, 5)
        candidates = []
        for _ in range(ccount):
            left = rng.randint(0, 4)
            right = rng.randint(left, 4)
            weight = rng.randint(1, 10)
            candidates.append((left, right, weight))
        mandatory = [i for i in range(ccount) if rng.random() < 0.25]
        cases.append((demands, candidates, mandatory))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200
        demands = list(range(n))
        candidates = []
        for i in range(n):
            candidates.append((i, i, rng.randint(1, 20)))
            candidates.append((i, i, rng.randint(1, 20)))

        mandatory = []
        for i in range(n):
            if rng.random() < 0.1:
                mandatory.append(2 * i)

        cases.append((demands, candidates, mandatory))
    return cases
