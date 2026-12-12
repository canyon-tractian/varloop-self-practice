SPEC = '''
min_weight_clique_cover_interval_graph(intervals, weights, labels, target)

Given an interval graph with weighted vertices, find a minimum-weight clique cover subject to xor labels.

Input:
- intervals: list of n [start, end] integer pairs, with 0 <= start <= end <= 10^9. Intervals are closed; touching endpoints count as overlap.
- weights: list of n positive integers, each at most 10^9.
- labels: list of n nonnegative integers, each at most 2^32 - 1.
- target: nonnegative integer at most 2^32 - 1.

Graph:
- Vertices are 0..n-1.
- Vertices i and j are adjacent iff max(start_i, start_j) <= min(end_i, end_j).

Clique:
- A nonempty subset S of vertices such that every pair in S is adjacent.

Good clique:
- A clique whose labels xor to target.

Cover:
- A set of good cliques, each used at most once, whose union is all vertices. Cliques may overlap.
- The weight of a clique is the sum of weights of its vertices.
- The weight of a cover is the sum of the weights of its cliques.

Return:
- The minimum weight of a cover, or -1 if no cover exists.

Input size limits:
- n up to 2000.
- start/end up to 10^9.
- weights up to 10^9.
- labels and target up to 2^32 - 1.
- The solution must handle the largest sizes in about a second.

Worked example:
intervals = [[0, 10], [5, 15], [20, 30]]
weights = [3, 4, 5]
labels = [1, 1, 0]
target = 0

The only useful good cliques are {0, 1} with xor 1 xor 1 = 0 and weight 3 + 4 = 7, and {2} with xor 0 and weight 5. Covering all vertices costs 7 + 5 = 12. Return 12.
'''

ENTRY = "min_weight_clique_cover_interval_graph"

def brute(intervals, weights, labels, target):
    n = len(intervals)
    if n == 0:
        return 0

    adj = [[False] * n for _ in range(n)]
    for i in range(n):
        si, ei = intervals[i]
        for j in range(i + 1, n):
            sj, ej = intervals[j]
            if max(si, sj) <= min(ei, ej):
                adj[i][j] = True
                adj[j][i] = True

    cliques = []
    for mask in range(1, 1 << n):
        verts = [i for i in range(n) if (mask >> i) & 1]
        ok = True
        for a in range(len(verts)):
            for b in range(a + 1, len(verts)):
                if not adj[verts[a]][verts[b]]:
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        x = 0
        for v in verts:
            x ^= labels[v]
        if x != target:
            continue
        w = 0
        for v in verts:
            w += weights[v]
        cliques.append((w, mask))

    if not cliques:
        return -1

    cliques.sort(key=lambda item: item[0])
    memo = {}

    def rec(remaining):
        if remaining == 0:
            return 0
        if remaining in memo:
            return memo[remaining]
        v = (remaining & -remaining).bit_length() - 1
        best = None
        for w, mask in cliques:
            if not ((mask >> v) & 1):
                continue
            rem2 = remaining & ~mask
            val = rec(rem2)
            if val is None:
                continue
            cand = w + val
            if best is None or cand < best:
                best = cand
        memo[remaining] = best
        return best

    ans = rec((1 << n) - 1)
    if ans is None:
        return -1
    return ans

def gen_small(rng):
    cases = [
        ([], [], [], 0),
        ([[0, 0]], [5], [7], 7),
        ([[0, 0]], [5], [7], 8),
        ([[0, 10], [5, 15]], [3, 4], [1, 1], 0),
        ([[0, 10], [20, 30]], [3, 4], [1, 1], 0),
        ([[0, 10], [20, 30]], [3, 4], [1, 1], 1),
        ([[0, 10], [5, 15], [20, 30]], [3, 4, 5], [1, 1, 0], 0),
        ([[0, 10], [0, 10]], [5, 5], [0, 0], 0),
        ([[0, 1]], [10 ** 9], [2 ** 32 - 1], 2 ** 32 - 1),
        ([[0, 1], [0, 1]], [1, 1], [2 ** 32 - 1, 2 ** 32 - 1], 0),
        ([[0, 1], [2, 3]], [2, 3], [5, 5], 5),
        ([[0, 100], [10, 20]], [10, 1], [3, 3], 0),
        ([[0, 5], [5, 10]], [2, 3], [1, 1], 0),
        ([[0, 5], [5, 10]], [2, 3], [1, 1], 1),
        ([[0, 10], [10, 20], [20, 30]], [1, 1, 1], [2, 2, 2], 0),
    ]
    for _ in range(20):
        n = rng.randint(0, 5)
        intervals = []
        weights = []
        labels = []
        for _ in range(n):
            s = rng.randint(0, 10)
            e = s + rng.randint(0, 10)
            intervals.append([s, e])
            weights.append(rng.randint(1, 20))
            labels.append(rng.randint(0, 15))
        target = rng.randint(0, 15)
        cases.append((intervals, weights, labels, target))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        intervals = [[0, 10 ** 9] for _ in range(n)]
        weights = [rng.randint(1, 10 ** 9) for _ in range(n)]
        labels = [0] * n
        target = 0
        cases.append((intervals, weights, labels, target))
    return cases
