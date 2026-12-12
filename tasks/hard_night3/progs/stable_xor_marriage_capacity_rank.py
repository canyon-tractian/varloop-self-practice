import itertools

SPEC = '''
stable_xor_marriage_capacity_rank(left_intervals, right_intervals, capacities, left_pref, right_pref)

Given xor-compatibility intervals, right-side capacities, and stable-matching preference constraints, minimize the preference rank of a preference-respecting stable matching.

Definitions:
- left_intervals[i] = [l, r], right_intervals[j] = [a, b], inclusive integer bounds.
- Left vertex i and right vertex j are xor-compatible iff x = i ^ j satisfies max(l, a) <= x <= min(r, b).
- capacities[j] is an integer from 1 to 3: the maximum number of left vertices matched to right vertex j. Each left vertex is matched to at most one right vertex.
- left_pref[i] is a permutation of range(m); right_pref[j] is a permutation of range(n).
- A matching is a set of compatible edges (i, j) respecting left degree at most 1 and right degree at most capacities[j].
- rank_i(M) is the index of the matched right vertex in left_pref[i], or len(left_pref[i]) if i is unmatched. rank(M) is the sum of rank_i(M) over all left vertices.
- A compatible pair (i, j) blocks M if i is not already matched to j, j has spare capacity for i, i prefers j to i's current match (or i is unmatched), and j prefers i to every current match of j. M is stable if no pair blocks it.
- Return the minimum rank(M) over all stable matchings, or -1 if no stable matching exists.

Input limits: 0 <= n, m <= 120, capacities in [1, 3], interval bounds in [0, 255], preferences are permutations. A good solution handles the largest sizes in about one second.

Worked example:
left_intervals = [[0, 15], [0, 15]]
right_intervals = [[0, 15], [0, 15]]
capacities = [1, 1]
left_pref = [[0, 1], [0, 1]]
right_pref = [[0, 1], [0, 1]]
The stable matching is {(0, 0), (1, 1)}. Its rank is 0 + 1 = 1, so the function returns 1.
'''

ENTRY = "stable_xor_marriage_capacity_rank"

def brute(left_intervals, right_intervals, capacities, left_pref, right_pref):
    n = len(left_intervals)
    m = len(right_intervals)

    def compatible(i, j):
        l, r = left_intervals[i]
        a, b = right_intervals[j]
        lo = max(l, a)
        hi = min(r, b)
        x = i ^ j
        return lo <= x <= hi

    def left_rank(i, j):
        if j is None:
            return len(left_pref[i])
        return left_pref[i].index(j)

    def stable(match_i):
        match_j = [set() for _ in range(m)]
        for i, j in enumerate(match_i):
            if j is not None:
                match_j[j].add(i)
        for i in range(n):
            cur_i = match_i[i]
            for j in range(m):
                if not compatible(i, j):
                    continue
                if i in match_j[j]:
                    continue
                if cur_i is not None and left_pref[i].index(j) >= left_pref[i].index(cur_i):
                    continue
                if len(match_j[j]) >= capacities[j]:
                    continue
                ok = True
                for k in match_j[j]:
                    if right_pref[j].index(i) >= right_pref[j].index(k):
                        ok = False
                        break
                if ok:
                    return False
        return True

    best = None
    choices = [[None] + list(range(m)) for _ in range(n)]
    for combo in itertools.product(*choices):
        degree = [0] * m
        valid = True
        for i, j in enumerate(combo):
            if j is None:
                continue
            if not compatible(i, j):
                valid = False
                break
            degree[j] += 1
            if degree[j] > capacities[j]:
                valid = False
                break
        if not valid:
            continue
        if not stable(combo):
            continue
        total = sum(left_rank(i, j) for i, j in enumerate(combo))
        if best is None or total < best:
            best = total
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        ([], [], [], [], []),
        ([[0, 5]], [[0, 5]], [1], [[0]], [[0]]),
        ([[0, 0]], [[1, 1]], [1], [[0]], [[0]]),
        ([[0, 15], [0, 15]], [[0, 15], [0, 15]], [1, 1], [[0, 1], [0, 1]], [[0, 1], [0, 1]]),
        ([[0, 15], [0, 15]], [[0, 15]], [2], [[0], [0]], [[0, 1]]),
        ([[0, 255]], [[0, 255]], [1], [[0]], [[0]]),
        ([[3, 7], [0, 255]], [[0, 255], [5, 9]], [1, 1], [[0, 1], [1, 0]], [[0, 1], [1, 0]]),
        ([[0, 10], [0, 10], [0, 10]], [[0, 10], [0, 10]], [1, 1], [[0, 1], [1, 0], [0, 1]], [[0, 1, 2], [2, 1, 0]]),
        ([[0, 3], [4, 7]], [[0, 7]], [1], [[0], [0]], [[0, 1]]),
        ([[0, 1], [2, 3]], [[0, 3]], [1], [[0], [0]], [[1, 0]]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 3)
        m = rng.randint(0, 3)
        left_intervals = []
        for _ in range(n):
            a = rng.randint(0, 10)
            b = rng.randint(0, 10)
            left_intervals.append([min(a, b), max(a, b)])
        right_intervals = []
        for _ in range(m):
            a = rng.randint(0, 10)
            b = rng.randint(0, 10)
            right_intervals.append([min(a, b), max(a, b)])
        capacities = [rng.randint(1, 2) for _ in range(m)]
        left_pref = [list(rng.sample(range(m), m)) for _ in range(n)]
        right_pref = [list(rng.sample(range(n), n)) for _ in range(m)]
        cases.append((left_intervals, right_intervals, capacities, left_pref, right_pref))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120
        m = 120
        left_intervals = []
        for _ in range(n):
            a = rng.randint(0, 255)
            b = rng.randint(0, 255)
            left_intervals.append([min(a, b), max(a, b)])
        right_intervals = []
        for _ in range(m):
            a = rng.randint(0, 255)
            b = rng.randint(0, 255)
            right_intervals.append([min(a, b), max(a, b)])
        capacities = [rng.randint(1, 3) for _ in range(m)]
        left_pref = [list(rng.sample(range(m), m)) for _ in range(n)]
        right_pref = [list(rng.sample(range(n), n)) for _ in range(m)]
        cases.append((left_intervals, right_intervals, capacities, left_pref, right_pref))
    return cases
