import random
import itertools

SPEC = '''
poset_linear_extension_count_width_k(n, relations, k)

Given n elements labeled 0, 1, ..., n-1 and a list relations of directed pairs (i, j) meaning that element i must precede element j, let P be the transitive closure of those edges. A linear extension is a permutation p of range(n) such that whenever i < j in P, position(i) < position(j).

For a permutation p and a cut t with 0 <= t <= n, let placed be the set {p[0], ..., p[t-1]} and remaining be {0, ..., n-1} minus placed. The width at that cut is the number of elements x in remaining such that every predecessor of x is already in placed. The required width is at most k for every cut t = 0, 1, ..., n.

Return the number of linear extensions satisfying this condition.

Input limits: 0 <= n <= 14, 0 <= k <= 2, relations is an acyclic directed graph on n vertices. The largest inputs must be handled in about one second.

Worked example: poset_linear_extension_count_width_k(3, [(0, 1), (0, 2)], 2) returns 2. The only valid extensions are (0, 1, 2) and (0, 2, 1); their cut widths are 1, 2, 1, 0, all at most 2.
'''

ENTRY = "poset_linear_extension_count_width_k"

def brute(n, relations, k):
    if k < 0:
        return 0
    adj = [set() for _ in range(n)]
    for pair in relations:
        i, j = pair
        if i == j:
            return 0
        adj[i].add(j)

    reach = [set() for _ in range(n)]
    for i in range(n):
        seen = set()
        stack = list(adj[i])
        while stack:
            v = stack.pop()
            if v not in seen:
                seen.add(v)
                stack.extend(adj[v])
        reach[i] = seen
        if i in seen:
            return 0

    preds = [set() for _ in range(n)]
    for i in range(n):
        for j in reach[i]:
            preds[j].add(i)

    count = 0
    for perm in itertools.permutations(range(n)):
        placed = [False] * n
        ok = True
        for t in range(n + 1):
            width = 0
            for x in range(n):
                if placed[x]:
                    continue
                if all(placed[p] for p in preds[x]):
                    width += 1
                    if width > k:
                        ok = False
                        break
            if not ok:
                break
            if t < n:
                x = perm[t]
                if not all(placed[p] for p in preds[x]):
                    ok = False
                    break
                placed[x] = True
        if ok:
            count += 1
    return count

def gen_small(rng):
    return [
        (0, [], 0),
        (0, [], 1),
        (0, [], 2),
        (1, [], 0),
        (1, [], 1),
        (1, [], 2),
        (2, [], 0),
        (2, [], 1),
        (2, [], 2),
        (2, [(0, 1)], 0),
        (2, [(0, 1)], 1),
        (2, [(0, 1)], 2),
        (3, [], 0),
        (3, [], 1),
        (3, [], 2),
        (3, [(0, 1), (1, 2)], 0),
        (3, [(0, 1), (1, 2)], 1),
        (3, [(0, 1), (1, 2)], 2),
        (3, [(0, 1), (0, 2)], 1),
        (3, [(0, 1), (0, 2)], 2),
        (3, [(0, 1), (1, 2), (0, 2)], 1),
        (4, [(0, 1), (0, 2), (1, 3), (2, 3)], 1),
        (4, [(0, 1), (0, 2), (1, 3), (2, 3)], 2),
        (4, [(0, 1), (1, 2), (2, 3)], 1),
        (4, [(0, 2), (1, 2), (2, 3)], 2),
        (4, [(0, 1), (2, 3)], 2),
        (5, [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)], 2),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)], 1),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 14
        order = list(range(n))
        rng.shuffle(order)
        pos = [0] * n
        for idx, x in enumerate(order):
            pos[x] = idx
        relations = []
        for i in range(n):
            for j in range(n):
                if pos[i] < pos[j] and rng.random() < 0.18:
                    relations.append((i, j))
        cases.append((n, relations, 2))
    return cases
