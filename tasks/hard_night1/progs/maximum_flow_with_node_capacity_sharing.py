import itertools
import random

SPEC = '''
maximum_flow_with_node_capacity_sharing(n, s, t, edges, node_cap)

Return the maximum s-t flow value for a directed graph with integer capacities.

Input:
- n: number of nodes, 2 <= n <= 160.
- s and t: source and sink node indices, 0 <= s, t < n, s != t.
- edges: a list of [u, v, cap], where 0 <= u, v < n, cap is an integer edge capacity, and there are no self-loops.
- node_cap: a list of length n of integer node throughput capacities.
- Inputs satisfy: no edge enters s, no edge leaves t, and there are no self-loops. Parallel edges are allowed.
- 0 <= cap <= 10^9 and 0 <= node_cap[i] <= 10^9.
- 0 <= len(edges) <= 1400.

Rules:
- Assign an integer flow x_e to every edge e with 0 <= x_e <= cap_e.
- At every node v other than s and t, flow conservation holds: sum of flow on edges entering v equals sum of flow on edges leaving v.
- A node's capacity is one shared throughput budget for that node, not one budget per incident edge.
  - For an internal node v, throughput(v) is the flow leaving v, equal to the flow entering v.
  - For s, throughput(s) is the flow leaving s.
  - For t, throughput(t) is the flow entering t.
- Require throughput(v) <= node_cap[v] for every node v.
- The flow value is the flow leaving s, equivalently the flow entering t.
- Return the maximum possible integer flow value.

Limits:
- The largest instances (n = 160, len(edges) = 1400, capacities up to 10^9) must be solved in about one second.

Worked example:
maximum_flow_with_node_capacity_sharing(3, 0, 2, [[0, 1, 2], [1, 2, 2], [0, 2, 1]], [5, 1, 5]) returns 2.
The direct edge 0 -> 2 carries 1 unit, and node 1 carries 1 unit, so the total s-t flow is 2.
'''

ENTRY = "maximum_flow_with_node_capacity_sharing"

def brute(n, s, t, edges, node_cap):
    ranges = [range(0, e[2] + 1) for e in edges]
    best = 0
    for vals in itertools.product(*ranges):
        inflow = [0] * n
        outflow = [0] * n
        for e, x in zip(edges, vals):
            u, v, _ = e
            outflow[u] += x
            inflow[v] += x
        ok = True
        for v in range(n):
            if v == s:
                thr = outflow[v]
            elif v == t:
                thr = inflow[v]
            else:
                if inflow[v] != outflow[v]:
                    ok = False
                    break
                thr = outflow[v]
            if thr > node_cap[v]:
                ok = False
                break
        if not ok:
            continue
        value = outflow[s]
        if value > best:
            best = value
    return best

def gen_small(rng):
    return [
        (2, 0, 1, [], [5, 5]),
        (2, 0, 1, [[0, 1, 3]], [5, 5]),
        (2, 0, 1, [[0, 1, 0]], [5, 5]),
        (2, 0, 1, [[0, 1, 4]], [2, 5]),
        (2, 0, 1, [[0, 1, 4]], [5, 2]),
        (2, 0, 1, [[0, 1, 4]], [0, 5]),
        (2, 0, 1, [[0, 1, 4]], [5, 0]),
        (3, 0, 2, [[0, 1, 2], [1, 2, 2]], [5, 1, 5]),
        (3, 0, 2, [[0, 1, 2], [1, 2, 2]], [5, 5, 5]),
        (3, 0, 2, [[0, 1, 1], [0, 2, 1]], [5, 5, 5]),
        (3, 0, 2, [[0, 1, 1], [1, 2, 1]], [5, 5, 5]),
        (3, 0, 2, [[0, 1, 2], [1, 2, 2], [0, 2, 1]], [5, 1, 5]),
        (3, 0, 2, [[0, 1, 2], [1, 2, 2], [0, 2, 1]], [5, 0, 5]),
        (4, 0, 3, [[0, 1, 1], [1, 2, 1], [2, 3, 1]], [5, 5, 5, 5]),
        (4, 0, 3, [[0, 1, 2], [1, 2, 1], [2, 3, 2]], [5, 5, 5, 5]),
        (4, 0, 3, [[0, 1, 1], [1, 3, 1], [0, 2, 1], [2, 3, 1]], [5, 5, 5, 5]),
        (4, 0, 3, [[0, 1, 1], [1, 3, 1], [0, 2, 1], [2, 3, 1]], [5, 1, 1, 5]),
        (4, 0, 3, [[0, 1, 1], [1, 3, 1], [0, 2, 1], [2, 3, 1]], [5, 0, 1, 5]),
        (4, 0, 3, [[0, 1, 2], [1, 2, 2], [2, 3, 2], [1, 3, 2]], [5, 2, 2, 5]),
        (4, 0, 3, [[0, 1, 2], [1, 2, 1], [2, 3, 2], [1, 3, 2]], [5, 2, 1, 5]),
        (4, 0, 3, [[0, 1, 1], [1, 2, 1], [2, 1, 1], [1, 3, 1]], [5, 5, 5, 5]),
        (4, 0, 3, [[0, 1, 1], [1, 2, 1], [2, 1, 1], [2, 3, 1]], [5, 5, 5, 5]),
        (4, 0, 3, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [0, 2, 1], [2, 3, 1]], [5, 5, 5, 5]),
        (4, 0, 3, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [0, 2, 1], [2, 3, 1]], [5, 5, 1, 5]),
        (5, 0, 4, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1]], [5, 5, 5, 5, 5]),
        (5, 0, 4, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1]], [5, 1, 1, 1, 5]),
        (5, 0, 4, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1]], [5, 1, 0, 1, 5]),
        (5, 0, 4, [[0, 1, 2], [1, 2, 2], [2, 3, 2], [3, 4, 2]], [5, 2, 2, 2, 2]),
    ]

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 160
        s = 0
        t = n - 1
        edges = []
        while len(edges) < 1200:
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u == v or u == t or v == s:
                continue
            edges.append([u, v, rng.randint(1, 1000000)])
        node_cap = [rng.randint(1, 1000000) for _ in range(n)]
        out.append((n, s, t, edges, node_cap))
    return out
