import random
import itertools

SPEC = '''edge_reconstruction_min_feedback_cost(n, allowed, target, cost)

Reconstruct a sparse undirected graph on n vertices from local neighborhood signatures.
allowed is a list of unique undirected edges [i, j] with 0 <= i < j < n.
target is a list of length n containing only 0 and 1: target[i] is the required degree of vertex i.
cost is a list of length len(allowed) with nonnegative integer edge costs.

Choose a subset S of allowed edges, each at most once, so that every vertex i has exactly
target[i] chosen incident edges. Return the minimum total cost of S. If no such subset
exists, return -1.

Rules:
- Edges are undirected and cannot be used twice.
- Vertices may have degree 0 or 1 only.
- allowed contains no duplicate edges.
- Input limits: 0 <= n <= 200, 0 <= len(allowed) <= 1200, target entries in {0, 1},
  costs are nonnegative integers up to 10^9.
- The solution must handle the largest inputs in about one second.

Worked example:
edge_reconstruction_min_feedback_cost(3, [[0, 1], [1, 2]], [1, 1, 0], [7, 2])
returns 2, because only edge [1, 2] can be chosen.
'''

ENTRY = "edge_reconstruction_min_feedback_cost"

def brute(n, allowed, target, cost):
    best = None
    for size in range(len(allowed) + 1):
        for combo in itertools.combinations(range(len(allowed)), size):
            deg = [0] * n
            total = 0
            for idx in combo:
                i, j = allowed[idx]
                deg[i] += 1
                deg[j] += 1
                total += cost[idx]
            if deg == list(target):
                if best is None or total < best:
                    best = total
                return best
    return -1

def gen_small(rng):
    tuples = [
        (0, [], [], []),
        (1, [], [0], []),
        (1, [], [1], []),
        (2, [[0, 1]], [1, 1], [3]),
        (2, [[0, 1]], [1, 0], [3]),
        (3, [[0, 1], [1, 2]], [1, 1, 0], [7, 2]),
        (4, [[0, 1], [1, 2], [2, 3], [0, 3]], [1, 1, 1, 1], [5, 1, 1, 4]),
        (4, [[0, 1], [2, 3], [0, 2], [1, 3]], [1, 1, 1, 1], [2, 2, 2, 2]),
        (3, [], [1, 1, 1], []),
        (3, [[0, 1]], [0, 0, 0], [9]),
        (2, [[0, 1]], [1, 1], [0]),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4], [0, 4]], [1, 0, 1, 0, 1], [4, 1, 4, 1, 4]),
    ]
    while len(tuples) < 32:
        n = rng.randint(0, 5)
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        m = min(len(pairs), rng.randint(0, 6))
        allowed = [list(p) for p in rng.sample(pairs, m)]
        target = [rng.randint(0, 1) for _ in range(n)]
        cost = [rng.randint(0, 10) for _ in allowed]
        tuples.append((n, allowed, target, cost))
    return tuples

def gen_large(rng):
    result = []
    for _ in range(3):
        n = 200
        target = [1] * 100 + [0] * 100
        allowed = []
        seen = set()
        for i in range(0, 100, 2):
            e = (i, i + 1)
            seen.add(e)
            allowed.append([e[0], e[1]])
        all_pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        while len(allowed) < 1200:
            e = all_pairs[rng.randrange(len(all_pairs))]
            if e not in seen:
                seen.add(e)
                allowed.append([e[0], e[1]])
        cost = [rng.randint(1, 100) for _ in allowed]
        result.append((n, allowed, target, cost))
    return result
