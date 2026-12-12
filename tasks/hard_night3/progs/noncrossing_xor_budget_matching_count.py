SPEC = '''
noncrossing_xor_budget_matching_count(labels, budget)

Given a circular sequence of n labeled vertices in cyclic order 0, 1, ..., n-1, count perfect matchings of the vertices. A matching pairs every vertex with exactly one other vertex. For a pair (i, j), define w(i, j) = labels[i] ^ labels[j].

Rules:
- If n is odd, return 0.
- If n is even, a matching is valid only if every pair satisfies w(i, j) <= budget.
- A valid matching is noncrossing if no two chords cross. Chords (i, j) and (k, l), with four distinct endpoints, cross exactly when exactly one of k and l lies on the forward arc from i to j.
- Return the number of valid noncrossing perfect matchings.

Input size limits:
- 0 <= n <= 400.
- labels[i] is an integer in [0, 255].
- budget is an integer in [0, 255].
- The solution must handle the largest sizes in about a second.

Worked example:
noncrossing_xor_budget_matching_count([1, 2, 1, 2], 3) == 2
'''

ENTRY = "noncrossing_xor_budget_matching_count"

def brute(labels, budget):
    n = len(labels)
    if n % 2 != 0:
        return 0
    if n == 0:
        return 1

    def arc_contains(i, j, x):
        d = (j - i) % n
        if d == 0:
            return False
        dist = (x - i) % n
        return 1 <= dist <= d - 1

    def chords_cross(i, j, k, l):
        if len({i, j, k, l}) != 4:
            return False
        return arc_contains(i, j, k) != arc_contains(i, j, l)

    valid = [[False for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if (labels[i] ^ labels[j]) <= budget:
                valid[i][j] = True
                valid[j][i] = True

    match = [-1] * n
    count = 0

    def rec():
        nonlocal count
        i = -1
        for idx in range(n):
            if match[idx] == -1:
                i = idx
                break
        if i == -1:
            count += 1
            return
        for j in range(i + 1, n):
            if match[j] != -1:
                continue
            if not valid[i][j]:
                continue
            ok = True
            for k in range(n):
                if match[k] == -1:
                    continue
                a = k
                b = match[k]
                if a > b:
                    a, b = b, a
                if chords_cross(i, j, a, b):
                    ok = False
                    break
            if not ok:
                continue
            match[i] = j
            match[j] = i
            rec()
            match[i] = -1
            match[j] = -1

    rec()
    return count

def gen_small(rng):
    return [
        ([], 0),
        ([5], 10),
        ([1, 2], 3),
        ([1, 2], 0),
        ([0, 0], 0),
        ([7, 7], 0),
        ([1, 2, 3, 4], 1),
        ([1, 2, 3, 4], 7),
        ([1, 2, 3, 4], 0),
        ([5, 5, 5, 5], 0),
        ([1, 2, 3, 4, 5, 6], 3),
        ([1, 2, 3, 4, 5, 6], 15),
        ([1, 2, 3, 4, 5, 6], 0),
        ([8, 8, 8, 8, 8, 8], 0),
        ([1, 2, 3, 4, 5, 6, 7, 8], 3),
        ([1, 2, 3, 4, 5, 6, 7, 8], 15),
        ([1, 2, 3, 4, 5, 6, 7, 8], 0),
        ([9, 9, 9, 9, 9, 9, 9, 9], 0),
        ([3, 3, 1, 1, 2, 2, 4, 4], 1),
        ([2, 3, 1, 2, 3, 1, 2, 3], 1),
        ([0, 1, 2, 3, 4, 5, 6, 7], 7),
        ([0, 1, 2, 3, 4, 5, 6, 7], 0),
        ([255, 255, 255, 255], 255),
        ([255, 0, 255, 0], 255),
        ([255, 0, 255, 0], 0),
        ([10, 20, 30, 40], 5),
        ([10, 20, 30, 40], 31),
        ([1, 2, 1, 2], 3),
        ([1, 2, 1, 2], 0),
        ([4, 4, 4, 4, 4, 4], 4),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 3),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 15),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 400
        labels = [rng.randrange(0, 256) for _ in range(n)]
        budget = rng.choice([3, 7, 15])
        cases.append((labels, budget))
    return cases
