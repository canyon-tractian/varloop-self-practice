import random
import itertools

SPEC = '''
grid_flow_min_max_lexicographic(rows, cols, source, sink, flow_amount, edges)

Find an integer flow of exactly `flow_amount` units from `source` to `sink` on a directed grid.
The grid has `rows` by `cols` vertices, indexed by `(r, c)`. Edges are directed from `(r, c)` to `(r + 1, c)` or `(r, c + 1)` only.
`edges` is a list of dicts with keys `"u"`, `"v"`, `"cap"`, `"label"`, and `"cost"`. `"cap"` is an integer capacity, `"label"` and `"cost"` are nonnegative integers.
Flow on an edge is an integer between 0 and its capacity. Flow conservation holds at every vertex except `source` and `sink`. At `source`, outflow minus inflow equals `flow_amount`; at `sink`, inflow minus outflow equals `flow_amount`.
The objective is lexicographic: first minimize the maximum `label` used by edges with positive flow, then minimize the total cost `sum(cost * flow)` over positive-flow edges.
Return a tuple `(max_label, total_cost, used_edges)`, where `used_edges` is the list of indices of edges with positive flow, in increasing edge-index order. If no feasible flow exists, return `None`. If `flow_amount == 0`, return `(0, 0, [])`.
Input limits: `1 <= rows, cols <= 8`, `0 <= flow_amount <= 2`, `0 <= cap <= 2`, `0 <= label, cost <= 9`. A good solution must handle the largest inputs in about a second.

Worked example:
rows=2, cols=2, source=(0, 0), sink=(1, 1), flow_amount=1,
edges=[
  {"u": (0, 0), "v": (1, 0), "cap": 1, "label": 5, "cost": 10},
  {"u": (0, 0), "v": (0, 1), "cap": 1, "label": 2, "cost": 7},
  {"u": (1, 0), "v": (1, 1), "cap": 1, "label": 3, "cost": 4},
  {"u": (0, 1), "v": (1, 1), "cap": 1, "label": 4, "cost": 6}
]
The two feasible paths have objectives `(5, 14)` via edges 0 and 2, and `(4, 13)` via edges 1 and 3. Return `(4, 13, [1, 3])`.
'''

ENTRY = "grid_flow_min_max_lexicographic"


def brute(rows, cols, source, sink, flow_amount, edges):
    if source == sink:
        return (0, 0, []) if flow_amount == 0 else None

    ranges = [range(0, e["cap"] + 1) for e in edges]
    best = None

    for flows in itertools.product(*ranges):
        out = {}
        inn = {}
        for e, f in zip(edges, flows):
            if f:
                out[e["u"]] = out.get(e["u"], 0) + f
                inn[e["v"]] = inn.get(e["v"], 0) + f

        vertices = set(out) | set(inn) | {source, sink}
        ok = True
        for v in vertices:
            o = out.get(v, 0)
            i = inn.get(v, 0)
            if v == source:
                if o - i != flow_amount:
                    ok = False
                    break
            elif v == sink:
                if i - o != flow_amount:
                    ok = False
                    break
            else:
                if i != o:
                    ok = False
                    break
        if not ok:
            continue

        if flow_amount == 0:
            return (0, 0, [])

        max_label = 0
        total_cost = 0
        used = []
        for idx, (e, f) in enumerate(zip(edges, flows)):
            if f:
                max_label = max(max_label, e["label"])
                total_cost += e["cost"] * f
                used.append(idx)

        key = (max_label, total_cost)
        if best is None or key < best[0]:
            best = (key, used)

    if best is None:
        return None
    return (best[0][0], best[0][1], best[1])


def gen_small(rng):
    cases = [
        (1, 1, (0, 0), (0, 0), 0, []),
        (1, 1, (0, 0), (0, 0), 1, []),
        (2, 1, (0, 0), (1, 0), 1, [{"u": (0, 0), "v": (1, 0), "cap": 1, "label": 9, "cost": 9}]),
        (1, 2, (0, 0), (0, 1), 1, [{"u": (0, 0), "v": (0, 1), "cap": 1, "label": 0, "cost": 0}]),
        (2, 2, (0, 0), (1, 1), 1, [
            {"u": (0, 0), "v": (1, 0), "cap": 1, "label": 5, "cost": 10},
            {"u": (0, 0), "v": (0, 1), "cap": 1, "label": 2, "cost": 7},
            {"u": (1, 0), "v": (1, 1), "cap": 1, "label": 3, "cost": 4},
            {"u": (0, 1), "v": (1, 1), "cap": 1, "label": 4, "cost": 6},
        ]),
        (2, 2, (0, 0), (1, 1), 1, [
            {"u": (0, 0), "v": (1, 0), "cap": 1, "label": 2, "cost": 5},
            {"u": (0, 0), "v": (0, 1), "cap": 1, "label": 2, "cost": 5},
            {"u": (1, 0), "v": (1, 1), "cap": 1, "label": 2, "cost": 5},
            {"u": (0, 1), "v": (1, 1), "cap": 1, "label": 2, "cost": 5},
        ]),
        (2, 1, (0, 0), (1, 0), 1, [{"u": (0, 0), "v": (1, 0), "cap": 0, "label": 0, "cost": 0}]),
        (2, 1, (0, 0), (1, 0), 2, [{"u": (0, 0), "v": (1, 0), "cap": 2, "label": 7, "cost": 3}]),
        (3, 3, (0, 0), (2, 2), 0, []),
    ]

    while len(cases) < 28:
        rows = rng.choice([1, 2, 3])
        cols = rng.choice([1, 2, 3])
        source = (0, 0)
        sink = (rows - 1, cols - 1)
        flow_amount = 0 if source == sink else rng.choice([0, 1, 2])
        edges = []
        for r in range(rows):
            for c in range(cols):
                if r + 1 < rows:
                    edges.append({"u": (r, c), "v": (r + 1, c), "cap": rng.choice([0, 1, 2]), "label": rng.randint(0, 3), "cost": rng.randint(0, 3)})
                if c + 1 < cols:
                    edges.append({"u": (r, c), "v": (r, c + 1), "cap": rng.choice([0, 1, 2]), "label": rng.randint(0, 3), "cost": rng.randint(0, 3)})
        cases.append((rows, cols, source, sink, flow_amount, edges))

    return cases


def gen_large(rng):
    results = []
    for flow_amount in (2, 2, 1):
        rows = 8
        cols = 8
        source = (0, 0)
        sink = (7, 7)
        edges = []
        for r in range(rows):
            for c in range(cols):
                if r + 1 < rows:
                    edges.append({"u": (r, c), "v": (r + 1, c), "cap": 1, "label": rng.randint(0, 9), "cost": rng.randint(0, 9)})
                if c + 1 < cols:
                    edges.append({"u": (r, c), "v": (r, c + 1), "cap": 1, "label": rng.randint(0, 9), "cost": rng.randint(0, 9)})
        results.append((rows, cols, source, sink, flow_amount, edges))
    return results
