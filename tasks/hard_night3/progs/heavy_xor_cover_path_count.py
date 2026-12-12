import random

SPEC = '''
heavy_xor_cover_path_count(values, edges)

You are given n nodes 0..n-1 with nonnegative integer values. A directed edge u -> v (u < v) is xor-compatible iff values[u] xor values[v] is a power of two (1, 2, 4, ...). The list edges contains exactly the xor-compatible edges of a forest: every node has indegree at most 1 and every edge goes from a smaller index to a larger index. A path is a directed path in this graph. A path cover partitions all nodes into paths. Find a path cover with the minimum possible number of paths. Return (min_paths, count % 1000000007), where count is the number of minimum path covers.

Input limits: 0 <= n <= 3000; values are nonnegative integers below 2^31; edges has length at most n - 1; the graph is a forest. The solution must handle n = 3000 in about one second.

Worked example: values = [0, 1, 2], edges = [(0, 1), (0, 2)]. The xor-compatible edges are 0 -> 1 and 0 -> 2. One path cannot cover both leaves, so min_paths = 2. There are two minimum covers: path 0 -> 1 plus path 2, or path 0 -> 2 plus path 1. Return (2, 2).
'''

ENTRY = "heavy_xor_cover_path_count"


def brute(values, edges):
    MOD = 1000000007
    n = len(values)
    if n == 0:
        return (0, 1)
    children = [[] for _ in range(n)]
    indeg = [0] * n
    for u, v in edges:
        children[u].append(v)
        indeg[v] += 1
    roots = [i for i in range(n) if indeg[i] == 0]
    best = None
    count = 0
    for mask in range(1, 1 << n):
        starts = [i for i in range(n) if (mask >> i) & 1]
        if any(r not in starts for r in roots):
            continue
        ok = True
        for v in range(n):
            non_start_children = sum(1 for c in children[v] if c not in starts)
            if non_start_children > 1:
                ok = False
                break
        if not ok:
            continue
        size = len(starts)
        if best is None or size < best:
            best = size
            count = 1
        elif size == best:
            count = (count + 1) % MOD
    if best is None:
        return (0, 0)
    return (best, count)


def gen_small(rng):
    cases = [
        ([], []),
        ([0], []),
        ([2 ** 31], []),
        ([0, 2 ** 31], [(0, 1)]),
        ([0, 2 ** 40], [(0, 1)]),
        ([0, 1, 3, 7], [(0, 1), (1, 2), (2, 3)]),
        ([0, 1, 2], [(0, 1), (0, 2)]),
        ([0, 8, 1], [(0, 2)]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 7)
        values = [0] * n
        edges = []
        parent = [-1] * n
        for i in range(1, n):
            p = rng.randrange(i)
            edges.append((p, i))
            parent[i] = p
        for i in range(n):
            if parent[i] == -1:
                values[i] = rng.getrandbits(8)
            else:
                values[i] = values[parent[i]] ^ (1 << rng.randrange(8))
        cases.append((values, edges))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 3000
        values = [0] * n
        edges = []
        parent = [-1] * n
        for i in range(1, n):
            p = rng.randrange(i)
            edges.append((p, i))
            parent[i] = p
        for i in range(n):
            if parent[i] == -1:
                values[i] = rng.getrandbits(24)
            else:
                values[i] = values[parent[i]] ^ (1 << rng.randrange(24))
        cases.append((values, edges))
    return cases
