from itertools import product

SPEC = '''
minimum_circulation_with_split_vertices: Given a capacitated directed graph with splittable vertices, find a minimum-cost circulation satisfying lower and upper bounds and degree parity requirements.

Signature:
minimum_circulation_with_split_vertices(n, edges, lower, upper, cost, split_cap, split_cost, parity)

Input:
- n: number of original vertices, 0..n-1.
- edges: list of m directed edges (u, v), u and v in [0, n-1].
- lower, upper, cost: lists of length m. All flows are integers and 0 <= lower[e] <= upper[e].
- split_cap, split_cost: lists of length n.
- parity: list of length n, each entry 0 or 1.

Split graph construction:
- For each original vertex v, create v_in and v_out.
- Add split edge s_v from v_in to v_out with capacity split_cap[v] and cost split_cost[v].
- For each original edge e=(u, v), add edge e from u_out to v_in with lower[e], upper[e], cost[e].

Feasibility:
- Flows are integer.
- Conservation holds at every split node. Equivalently, if f[e] is the flow on original edge e and sf[v] is the flow on s_v, then for every v:
  - sf[v] equals the sum of flows on original edges entering v,
  - sf[v] equals the sum of flows on original edges leaving v,
  - 0 <= sf[v] <= split_cap[v].
- Degree parity: let support[v] be the number of original edges incident to v that carry positive flow. Require support[v] % 2 == parity[v]. A loop contributes 2 to support[v].

Return:
- The minimum total cost sum(cost[e] * f[e] for e in edges) + sum(split_cost[v] * sf[v] for v in range(n)), or None if no feasible circulation exists.

Limits:
- n <= 200, m <= 600.
- 0 <= lower[e] <= upper[e] <= 10^9, 0 <= split_cap[v] <= 10^9.
- 0 <= cost[e] <= 10^9, 0 <= split_cost[v] <= 10^9, parity[v] in {0, 1}.
- The solution must handle the largest sizes in about a second.

Worked example:
minimum_circulation_with_split_vertices(2, [(0, 1), (1, 0)], [1, 1], [1, 1], [2, 3], [1, 1], [10, 20], [0, 0])
returns 35.
'''

ENTRY = "minimum_circulation_with_split_vertices"


def brute(n, edges, lower, upper, cost, split_cap, split_cost, parity):
    m = len(edges)
    edge_ranges = [range(lower[e], upper[e] + 1) for e in range(m)]
    split_ranges = [range(0, split_cap[v] + 1) for v in range(n)]
    best = None

    for f in product(*edge_ranges):
        inflow = [0] * n
        outflow = [0] * n
        for e, (u, v) in enumerate(edges):
            outflow[u] += f[e]
            inflow[v] += f[e]

        for sf in product(*split_ranges):
            ok = True
            for v in range(n):
                if inflow[v] != sf[v] or outflow[v] != sf[v]:
                    ok = False
                    break
            if not ok:
                continue

            support = [0] * n
            for e, (u, v) in enumerate(edges):
                if f[e] > 0:
                    support[u] += 1
                    support[v] += 1

            for v in range(n):
                if support[v] % 2 != parity[v]:
                    ok = False
                    break
            if not ok:
                continue

            total = sum(cost[e] * f[e] for e in range(m)) + sum(
                split_cost[v] * sf[v] for v in range(n)
            )
            if best is None or total < best:
                best = total

    return best


def gen_small(rng):
    cases = [
        (0, [], [], [], [], [], [], []),
        (1, [], [], [], [], [0], [5], [0]),
        (1, [(0, 0)], [1], [1], [5], [1], [7], [0]),
        (2, [(0, 1), (1, 0)], [1, 1], [1, 1], [2, 3], [1, 1], [10, 20], [0, 0]),
        (2, [(0, 1), (1, 0)], [0, 0], [1, 1], [2, 3], [1, 1], [10, 20], [1, 1]),
        (2, [(0, 1)], [0], [1], [4], [1, 1], [0, 0], [0, 0]),
        (3, [(0, 1), (1, 2), (2, 0)], [1, 1, 1], [1, 1, 1], [1, 2, 3], [1, 1, 1], [0, 0, 0], [0, 0, 0]),
        (3, [(0, 1), (1, 2), (2, 0)], [0, 0, 0], [1, 1, 1], [1, 2, 3], [0, 0, 0], [5, 5, 5], [1, 1, 1]),
    ]

    for _ in range(30):
        n = rng.randint(1, 3)
        m = rng.randint(0, 4)
        edges = []
        for _ in range(m):
            if n == 1:
                u = v = 0
            else:
                u = rng.randrange(n)
                v = rng.randrange(n)
                while v == u:
                    v = rng.randrange(n)
            edges.append((u, v))
        lower = [0 for _ in range(m)]
        upper = [rng.randint(0, 2) for _ in range(m)]
        cost = [rng.randint(0, 3) for _ in range(m)]
        split_cap = [rng.randint(0, 2) for _ in range(n)]
        split_cost = [rng.randint(0, 3) for _ in range(n)]
        parity = [rng.randint(0, 1) for _ in range(n)]
        cases.append((n, edges, lower, upper, cost, split_cap, split_cost, parity))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200
        m = 600
        edges = []
        seen = set()
        while len(edges) < m:
            u = rng.randrange(n)
            v = rng.randrange(n)
            if u == v:
                continue
            e = (u, v)
            if e in seen:
                continue
            seen.add(e)
            edges.append(e)
        lower = [0 for _ in range(m)]
        upper = [1 for _ in range(m)]
        cost = [rng.randint(0, 10) for _ in range(m)]
        split_cap = [rng.randint(0, 1) for _ in range(n)]
        split_cost = [rng.randint(0, 10) for _ in range(n)]
        parity = [rng.randint(0, 1) for _ in range(n)]
        cases.append((n, edges, lower, upper, cost, split_cap, split_cost, parity))
    return cases
