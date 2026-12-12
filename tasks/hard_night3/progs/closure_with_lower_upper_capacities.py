import itertools

SPEC = '''
closure_with_lower_upper_capacities(n, s, t, edges, closure)

Nodes are 0..n-1. s and t are distinct. edges is a list of tuples
(u, v, lower, upper, cost). lower and upper are 0 or 1, lower <= upper, and
cost is a nonnegative integer. closure is a list of tuples (i, j).

An activated set A is a subset of nodes that contains s and t and is closed
under closure: if i in A and (i, j) is in closure, then j in A.

A flow is a choice of flow value f_e in {0, 1} for every edge (u, v, lower,
upper, cost) whose both endpoints are in A, such that:
- lower <= f_e <= upper for every chosen edge;
- for every node v != s, t, the net outflow of v is 0;
- the net outflow of s equals the net inflow of t and is some value F >= 0.

The cost of a flow is the sum of cost_e * f_e over chosen edges.

Return the minimum cost over all activated sets A and all valid flows, or -1
if no valid flow exists.

Input size limits: n <= 80, number of edges <= 400, number of closure
edges <= 150, costs <= 100, capacities are 0 or 1. A solution must handle the
largest allowed inputs in about a second.

Worked example:
n = 3, s = 0, t = 2
edges = [(0, 1, 0, 1, 1), (1, 2, 0, 1, 1), (0, 2, 0, 1, 100)]
closure = [(0, 1)]

Since s = 0 is activated, closure forces node 1 to be activated. The flow can
use edges 0 -> 1 and 1 -> 2 with cost 1 + 1 = 2. The direct edge costs 100.
Return 2.
'''

ENTRY = "closure_with_lower_upper_capacities"


def brute(n, s, t, edges, closure):
    nodes = list(range(n))
    best = None
    for size in range(2, n + 1):
        for A in itertools.combinations(nodes, size):
            if s not in A or t not in A:
                continue
            Aset = set(A)
            ok = True
            for i, j in closure:
                if i in Aset and j not in Aset:
                    ok = False
                    break
            if not ok:
                continue
            usable = [e for e in edges if e[0] in Aset and e[1] in Aset]
            m = len(usable)
            for bits in itertools.product([0, 1], repeat=m):
                ok = True
                for idx, e in enumerate(usable):
                    if bits[idx] < e[2] or bits[idx] > e[3]:
                        ok = False
                        break
                if not ok:
                    continue
                net = [0] * n
                for idx, e in enumerate(usable):
                    f = bits[idx]
                    net[e[0]] += f
                    net[e[1]] -= f
                F = net[s]
                if F < 0:
                    continue
                ok = True
                for v in range(n):
                    if v == s:
                        if net[v] != F:
                            ok = False
                            break
                    elif v == t:
                        if net[v] != -F:
                            ok = False
                            break
                    else:
                        if net[v] != 0:
                            ok = False
                            break
                if not ok:
                    continue
                cost = sum(e[4] * bits[idx] for idx, e in enumerate(usable))
                if best is None or cost < best:
                    best = cost
    return -1 if best is None else best


def gen_small(rng):
    fixed = [
        (2, 0, 1, [(0, 1, 0, 1, 5)], []),
        (2, 0, 1, [(0, 1, 1, 1, 7)], []),
        (2, 0, 1, [], []),
        (3, 0, 2, [(0, 1, 0, 1, 1), (1, 2, 0, 1, 2)], []),
        (3, 0, 2, [(0, 1, 1, 1, 10), (1, 2, 0, 1, 1)], []),
        (3, 0, 2, [(0, 1, 0, 1, 1), (1, 2, 1, 1, 2)], []),
        (3, 0, 2, [(0, 1, 0, 1, 1), (1, 2, 0, 1, 2), (0, 2, 0, 1, 100)], []),
        (3, 0, 2, [(0, 1, 0, 1, 5), (1, 2, 0, 1, 5), (0, 2, 0, 1, 1)], []),
        (3, 0, 2, [(0, 1, 0, 1, 5), (1, 2, 0, 1, 5), (0, 2, 0, 1, 10)], []),
        (3, 0, 2, [(0, 1, 0, 1, 1), (1, 2, 0, 1, 1), (0, 2, 0, 1, 100)], [(0, 1)]),
        (3, 0, 2, [(0, 1, 0, 1, 1), (1, 2, 0, 1, 1), (0, 2, 0, 1, 100)], [(1, 0)]),
        (4, 0, 3, [(0, 1, 0, 1, 1), (1, 2, 0, 1, 1), (2, 3, 0, 1, 1), (0, 3, 0, 1, 100)], []),
        (4, 0, 3, [(0, 1, 0, 1, 1), (1, 3, 0, 1, 1), (0, 2, 0, 1, 1), (2, 3, 0, 1, 1)], []),
        (4, 0, 3, [(0, 1, 0, 1, 1), (1, 3, 0, 1, 1), (0, 2, 0, 1, 1), (2, 3, 0, 1, 1)], [(0, 2)]),
        (4, 0, 3, [(0, 1, 0, 1, 1), (1, 3, 0, 1, 1), (0, 2, 0, 1, 1), (2, 3, 0, 1, 1)], [(1, 2)]),
        (4, 0, 3, [(0, 1, 0, 1, 1), (1, 3, 0, 1, 1), (0, 2, 0, 1, 1), (2, 3, 0, 1, 1)], [(1, 2), (2, 1)]),
        (2, 0, 1, [(0, 1, 0, 1, 0)], []),
        (2, 0, 1, [(0, 1, 0, 1, 100)], []),
        (3, 0, 2, [(0, 1, 1, 1, 0), (1, 2, 1, 1, 0)], []),
        (3, 0, 2, [(0, 1, 1, 1, 5), (1, 2, 1, 1, 5)], []),
        (3, 0, 2, [(0, 1, 1, 1, 5), (1, 2, 0, 1, 5)], []),
        (3, 0, 2, [(0, 1, 1, 1, 5)], []),
        (3, 0, 2, [(1, 2, 1, 1, 5)], []),
        (4, 0, 3, [(0, 1, 0, 1, 1), (1, 2, 0, 1, 1), (2, 3, 0, 1, 1)], [(0, 3)]),
        (4, 0, 3, [(0, 1, 0, 1, 1), (1, 2, 0, 1, 1), (2, 3, 0, 1, 1)], [(0, 2)]),
        (4, 0, 3, [(0, 1, 0, 1, 1), (1, 2, 0, 1, 1), (2, 3, 0, 1, 1)], [(1, 3)]),
        (4, 0, 3, [(0, 1, 0, 1, 1), (1, 2, 0, 1, 1), (2, 3, 0, 1, 1)], [(2, 1)]),
        (3, 0, 2, [(0, 1, 0, 1, 3), (1, 2, 0, 1, 3), (0, 2, 0, 1, 6)], []),
    ]
    tuples = list(fixed)
    while len(tuples) < 30:
        n = rng.choice([2, 3, 4])
        s = 0
        t = n - 1
        possible = [(i, j) for i in range(n) for j in range(n) if i != j]
        m = rng.randint(0, min(4, len(possible)))
        edges = []
        for _ in range(m):
            u, v = rng.choice(possible)
            l = rng.choice([0, 1])
            cost = rng.choice([0, 1, 5, 10, 100])
            edges.append((u, v, l, 1, cost))
        closure = []
        for _ in range(rng.randint(0, 2)):
            i, j = rng.choice(possible)
            closure.append((i, j))
        tuples.append((n, s, t, edges, closure))
    return tuples[:30]


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 80
        s = 0
        t = n - 1
        edges = [(i, i + 1, 0, 1, 1) for i in range(n - 1)]
        for _ in range(280):
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u == v:
                continue
            l = rng.choice([0, 1])
            cost = rng.choice([0, 1, 2, 5, 10])
            edges.append((u, v, l, 1, cost))
        closure = []
        for _ in range(120):
            i = rng.randrange(n)
            j = rng.randrange(n)
            if i != j:
                closure.append((i, j))
        tuples.append((n, s, t, edges, closure))
    return tuples
