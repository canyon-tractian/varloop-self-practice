SPEC = '''
stable_stack_convex_layer_query(a, ops)

Given a sequence a of n integers and a list ops of operations, process the operations in order and return the answers to all query operations in order.

Operations:
- ("add", l, r, delta): add delta to every element a[j] with l <= j <= r, inclusive.
- ("query", i): return the lower convex layer number of index i in the current sequence.

Definition of a lower convex hull:
- Consider the points (j, b[j]) for the current sequence b and the current set of indices.
- The lower convex hull from the leftmost to the rightmost current index is the sequence of indices kept by the usual left-to-right monotone-chain rule, with a strict stability constraint: a middle index is kept only if the slope before it is strictly less than the slope after it. Equal slopes are not kept.
- For indices p < q < r, slope(p, q) >= slope(q, r) means q is removed.

Definition of layers:
- Layer 0 is the lower convex hull of all current points.
- Remove the layer-0 hull points. Repeat on the remaining points.
- The layer number of a point is the number of hull removals before it is included in a hull.

Return value:
- A list of integers, one per query operation, in the order the queries appear.

Input limits:
- 0 <= n <= 1500.
- 0 <= len(ops) <= 1500.
- All sequence values and deltas are integers within [-1000000000, 1000000000].
- All query indices and range endpoints are valid.
- The solution must handle the largest inputs in about one second.

Worked example:
a = [0, 10, 0, 10, 0]
ops = [("query", 0), ("query", 1), ("query", 2), ("query", 3), ("query", 4)]
returns [0, 1, 1, 1, 0]
'''

ENTRY = "stable_stack_convex_layer_query"


def brute(a, ops):
    def lower_hull(b, pts):
        if len(pts) <= 2:
            return list(pts)
        stack = [pts[0], pts[1]]
        for p in pts[2:]:
            while len(stack) >= 2:
                q = stack[-1]
                prev = stack[-2]
                r = p
                lhs = (b[q] - b[prev]) * (r - q)
                rhs = (b[r] - b[q]) * (q - prev)
                if lhs >= rhs:
                    stack.pop()
                else:
                    break
            stack.append(p)
        return stack

    def layer_at(b, i):
        pts = list(range(len(b)))
        layer = 0
        while True:
            hull = lower_hull(b, pts)
            if i in hull:
                return layer
            hull_set = set(hull)
            pts = [j for j in pts if j not in hull_set]
            layer += 1

    b = list(a)
    out = []
    for op in ops:
        if op[0] == "add":
            _, l, r, delta = op
            for j in range(l, r + 1):
                b[j] += delta
        elif op[0] == "query":
            _, i = op
            out.append(layer_at(b, i))
        else:
            raise ValueError("unknown operation")
    return out


def gen_small(rng):
    tuples = [
        ([], []),
        ([5], [("query", 0)]),
        ([5], [("add", 0, 0, 3), ("query", 0)]),
        ([1, 2, 3], [("query", 0), ("query", 1), ("query", 2)]),
        ([2, 0, 2], [("query", 1)]),
        ([0, 10, 0, 10, 0], [("query", 0), ("query", 1), ("query", 2), ("query", 3), ("query", 4)]),
        ([3, 1, 2, 0], [("query", 1), ("query", 2), ("query", 3)]),
        ([1, 1, 1], [("query", 0), ("query", 1), ("query", 2)]),
        ([5, 5, 5, 5], [("query", 0), ("query", 1), ("query", 2), ("query", 3)]),
        ([0, -5, 0, -5, 0], [("query", 1), ("query", 3)]),
        ([10, 0, 10, 0, 10], [("query", 1), ("query", 3)]),
        ([4, 2, 6, 1, 5], [("query", 0), ("query", 1), ("query", 2), ("query", 3), ("query", 4)]),
        ([7, 7, 7, 7, 7], [("query", 2)]),
        ([1, 2, 1, 2, 1], [("query", 1), ("query", 3)]),
        ([0, 0, 0, 0], [("query", 0), ("query", 1), ("query", 2), ("query", 3)]),
        ([2, 1, 3, 0, 4], [("query", 3)]),
        ([9, 8, 7, 6, 5], [("query", 0), ("query", 4)]),
        ([5, 4, 3, 2, 1], [("query", 4)]),
        ([1, 3, 2, 4, 0], [("query", 4)]),
        ([0, 1, 2, 3, 4], [("query", 2)]),
        ([4, 3, 2, 1, 0], [("query", 2)]),
        ([2, 2, 1, 1, 2], [("query", 2), ("query", 3)]),
        ([1, 0, 1, 0, 1], [("query", 1), ("query", 3)]),
        ([3, 2, 1, 2, 3], [("query", 2)]),
        ([8, 1, 8, 1, 8], [("query", 1), ("query", 3)]),
    ]
    for _ in range(20):
        n = rng.randint(0, 5)
        a = [rng.randint(-5, 5) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 5)):
            if n == 0:
                continue
            if rng.random() < 0.5:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                ops.append(("add", l, r, rng.randint(-3, 3)))
            else:
                ops.append(("query", rng.randint(0, n - 1)))
        tuples.append((a, ops))
    return tuples


def gen_large(rng):
    out = []
    for _ in range(3):
        n = 1500
        a = [rng.randint(-1000, 1000) for _ in range(n)]
        ops = []
        for i in range(1500):
            if i % 2 == 0:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                ops.append(("add", l, r, rng.randint(-100, 100)))
            else:
                ops.append(("query", rng.randint(0, n - 1)))
        out.append((a, ops))
    return out
