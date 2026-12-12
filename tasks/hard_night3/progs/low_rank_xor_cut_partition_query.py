import random

SPEC = '''
low_rank_xor_cut_partition_query(n, edges, rank)

n is the number of vertices, labeled 0 through n-1.
edges is a list of triples (i, j, w), where 0 <= i < j < n and w is 0 or 1.
rank is an arbitrary integer parameter between 0 and 3; it does not affect the output.

Choose a partition of the vertices into two color classes.
The XOR cut is the sum of w over all edges whose endpoints have different colors.
Return the minimum possible XOR cut size.

Rules:
- If n == 0, return 0.
- If there are no edges, return 0.
- Return an integer.
- The input size limits are 0 <= n <= 250, 0 <= len(edges) <= 2000, and 0 <= rank <= 3.
- A solution must handle the largest allowed inputs in about one second.

Worked example:
low_rank_xor_cut_partition_query(
    4,
    [(0, 1, 1), (1, 2, 1), (2, 3, 1), (0, 3, 1)],
    2
)
returns 2.
'''

ENTRY = "low_rank_xor_cut_partition_query"

def brute(n, edges, rank):
    if n == 0:
        return 0
    best = None
    for mask in range(1 << (n - 1)):
        color = [0] * n
        for k in range(n - 1):
            if (mask >> k) & 1:
                color[k + 1] = 1
        cut = 0
        for i, j, w in edges:
            if color[i] != color[j]:
                cut += w
        if best is None or cut < best:
            best = cut
    return best

def gen_small(rng):
    tuples = [
        (0, [], 0),
        (1, [], 0),
        (1, [], 1),
        (2, [], 0),
        (2, [(0, 1, 1)], 1),
        (2, [(0, 1, 0)], 2),
        (3, [(0, 1, 1), (1, 2, 1)], 3),
        (3, [(0, 1, 1), (0, 2, 1), (1, 2, 1)], 3),
        (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (0, 3, 1)], 3),
        (4, [(0, 1, 1), (0, 2, 1), (0, 3, 1)], 1),
        (4, [(0, 1, 1), (2, 3, 1)], 2),
        (4, [(0, 1, 1), (1, 2, 1), (2, 0, 1), (0, 3, 1)], 3),
        (5, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1)], 2),
        (5, [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1)], 1),
        (6, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1), (5, 0, 1)], 3),
        (6, [(0, 1, 1), (0, 2, 1), (1, 2, 1), (3, 4, 1), (3, 5, 1), (4, 5, 1)], 3),
        (7, [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1), (0, 5, 1), (0, 6, 1),
             (1, 2, 1), (1, 3, 1), (1, 4, 1), (1, 5, 1), (1, 6, 1),
             (2, 3, 1), (2, 4, 1), (2, 5, 1), (2, 6, 1),
             (3, 4, 1), (3, 5, 1), (3, 6, 1),
             (4, 5, 1), (4, 6, 1), (5, 6, 1)], 3),
        (7, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1), (5, 6, 1), (6, 0, 1)], 3),
        (7, [(0, 1, 1), (2, 3, 1), (4, 5, 1), (6, 0, 1)], 0),
        (8, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 1), (4, 5, 1), (5, 6, 1), (6, 7, 1), (7, 4, 1)], 3),
        (8, [(0, 1, 1), (0, 2, 1), (1, 2, 1), (3, 4, 1), (3, 5, 1), (4, 5, 1), (6, 7, 1)], 3),
        (8, [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1), (0, 5, 1), (0, 6, 1), (0, 7, 1)], 3),
        (8, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1), (5, 6, 1), (6, 7, 1), (7, 0, 1)], 3),
        (9, [(0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 4, 1), (4, 5, 1), (5, 6, 1), (6, 7, 1), (7, 8, 1), (8, 0, 1)], 3),
        (9, [(0, 1, 1), (0, 2, 1), (0, 3, 1), (0, 4, 1), (0, 5, 1), (0, 6, 1), (0, 7, 1), (0, 8, 1)], 3),
    ]
    for _ in range(15):
        n = rng.randint(0, 6)
        if n == 0:
            tuples.append((0, [], rng.randint(0, 3)))
            continue
        max_edges = n * (n - 1) // 2
        m = rng.randint(0, min(5, max_edges))
        edges = []
        seen = set()
        for _ in range(m):
            i = rng.randrange(n)
            j = rng.randrange(n)
            if i == j:
                continue
            a, b = (i, j) if i < j else (j, i)
            if (a, b) in seen:
                continue
            seen.add((a, b))
            edges.append((a, b, rng.randint(0, 1)))
        tuples.append((n, edges, rng.randint(0, 3)))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 250
        edges = []
        seen = set()
        for i in range(1, n):
            j = rng.randrange(i)
            a, b = (j, i) if j < i else (i, j)
            edges.append((a, b, 1))
            seen.add((a, b))
        target = 2000
        while len(edges) < target:
            i = rng.randrange(n)
            j = rng.randrange(n)
            if i == j:
                continue
            a, b = (i, j) if i < j else (j, i)
            if (a, b) in seen:
                continue
            seen.add((a, b))
            edges.append((a, b, 1))
        tuples.append((n, edges, 2))
    return tuples
