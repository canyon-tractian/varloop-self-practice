import random

SPEC = '''
gcd_quotient_tree_depth_classification(values, parent, queries)

You are given a rooted tree on n nodes labeled 0..n-1 and a list of n positive integers values.
parent[0] == -1, and for every i >= 1, 0 <= parent[i] < i. Thus node 0 is the root and every node's parent appears earlier.

For each node i define its gcd-like depth d(i):
- d(0) = 0.
- For i > 0, let p = parent[i] and g = gcd(values[i], values[p]).
  If g == values[p] (equivalently values[p] divides values[i]), then d(i) = d(p) + 1;
  otherwise d(i) = d(p).

For each query (u, r), consider all nodes v in the subtree of u, including u. Keep only nodes whose value has residue r modulo 3. Return a tuple (min_depth, count), where min_depth is the minimum d(v) among kept nodes and count is the number of kept nodes with d(v) == min_depth. If no kept node exists, return (-1, 0).

Return a list with one tuple per query, in query order.

Limits: n <= 150000, len(queries) <= 150000, 1 <= values[i] <= 10**9, r in {0, 1, 2}. The solution must handle the largest inputs in about one second.

Worked example:
values = [6, 12, 4, 8]
parent = [-1, 0, 0, 1]
queries = [(0, 0), (1, 0), (0, 1), (0, 2), (2, 0)]
Output: [(0, 1), (1, 1), (0, 1), (1, 1), (-1, 0)]
'''

ENTRY = "gcd_quotient_tree_depth_classification"


def brute(values, parent, queries):
    n = len(values)
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)

    d = [0] * n
    for i in range(n):
        if i == 0:
            d[i] = 0
            continue
        p = parent[i]
        g = math.gcd(values[i], values[p])
        d[i] = d[p] + 1 if g == values[p] else d[p]

    out = []
    for u, r in queries:
        nodes = []
        stack = [u]
        while stack:
            v = stack.pop()
            nodes.append(v)
            stack.extend(children[v])
        best = None
        cnt = 0
        for v in nodes:
            if values[v] % 3 != r:
                continue
            if best is None or d[v] < best:
                best = d[v]
                cnt = 1
            elif d[v] == best:
                cnt += 1
        if best is None:
            out.append((-1, 0))
        else:
            out.append((best, cnt))
    return out


def gen_small(rng):
    cases = [
        ([], [], []),
        ([5], [-1], [(0, 2), (0, 0)]),
        ([3], [-1], [(0, 0), (0, 1)]),
        ([6, 12], [-1, 0], [(0, 0), (1, 0)]),
        ([6, 4], [-1, 0], [(0, 1), (0, 0)]),
        ([2, 4, 8], [-1, 0, 1], [(0, 2), (0, 1), (2, 2)]),
        ([9, 3, 6], [-1, 0, 0], [(0, 0), (0, 1), (2, 0)]),
        ([7, 14, 28, 56], [-1, 0, 1, 2], [(0, 1), (3, 1), (0, 2)]),
    ]
    for _ in range(28):
        n = rng.randint(1, 6)
        values = [rng.randint(1, 20) for _ in range(n)]
        parent = [-1] + [rng.randrange(i) for i in range(1, n)]
        q = rng.randint(0, 5)
        queries = [(rng.randrange(n), rng.randint(0, 2)) for _ in range(q)]
        cases.append((values, parent, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150000
        values = [rng.randint(1, 10 ** 9) for _ in range(n)]
        parent = [-1] + [rng.randrange(i) for i in range(1, n)]
        queries = [(rng.randrange(n), rng.randint(0, 2)) for _ in range(150000)]
        cases.append((values, parent, queries))
    return cases
