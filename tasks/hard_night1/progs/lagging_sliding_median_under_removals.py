SPEC = '''
Implement lagging_sliding_median_under_removals(items, window_size, queries).

Input:
- items: list of (value, weight) tuples, length n, where value is an integer in [0, 1000] and weight is an integer in [1, 1000].
- window_size: integer 0 <= window_size <= n. The initial window contains the first window_size items of items, in stream order. Let next_index be min(window_size, n).
- queries: list of operations, length q. Each operation is one of:
  - ("advance",): if next_index < n, remove the leftmost item currently in the window and append items[next_index] at the right end; increment next_index. Otherwise do nothing.
  - ("add", value, weight): append (value, weight) at the right end of the window.
  - ("remove", value, weight): find the leftmost item in the window whose value equals value. If that item's weight is at least weight, subtract weight from it; if it becomes zero, remove it. Otherwise do nothing.
  - ("median",): do nothing.

Output:
- Return a list with exactly one output per query, in query order.
- The output of a query is the weighted median of the current window after that query's effect.
- Let total weight W be the sum of weights in the current window. If W == 0, output None.
- Otherwise sort distinct values v_1 < ... < v_m with weights w_i and cumulative weights C_i = w_1 + ... + w_i. Output the smallest v_i such that C_i >= W / 2.

Limits:
- 0 <= n <= 20000, 0 <= q <= 20000, 0 <= window_size <= n.
- Values are integers in [0, 1000]; weights are integers in [1, 1000].
- The solution must handle the largest inputs in about a second.

Worked example:
items = [(10, 2), (20, 1), (30, 1)]
window_size = 2
queries = [("median",), ("advance",), ("add", 5, 1), ("remove", 10, 1), ("median",)]
returns [10, 20, 20, 20, 20]
'''

ENTRY = "lagging_sliding_median_under_removals"


def brute(items, window_size, queries):
    from collections import deque

    window = deque(items[:window_size])
    next_index = min(window_size, len(items))
    outputs = []

    for op in queries:
        kind = op[0]
        if kind == "advance":
            if next_index < len(items):
                if window:
                    window.popleft()
                window.append(items[next_index])
                next_index += 1
        elif kind == "add":
            window.append((op[1], op[2]))
        elif kind == "remove":
            value = op[1]
            weight = op[2]
            current = list(window)
            for i, (v, w) in enumerate(current):
                if v == value and w >= weight:
                    remaining = w - weight
                    if remaining == 0:
                        current.pop(i)
                    else:
                        current[i] = (v, remaining)
                    window = deque(current)
                    break
        elif kind == "median":
            pass
        else:
            raise ValueError("unknown query")

        weights = {}
        for v, w in window:
            weights[v] = weights.get(v, 0) + w
        total = sum(weights.values())
        if total == 0:
            outputs.append(None)
            continue
        cumulative = 0
        median = None
        for v in sorted(weights):
            cumulative += weights[v]
            if cumulative >= total / 2:
                median = v
                break
        outputs.append(median)

    return outputs


def gen_small(rng):
    cases = [
        ([], 0, []),
        ([], 0, [("median",)]),
        ([(7, 2)], 1, [("median",)]),
        ([(7, 2)], 0, [("median",)]),
        ([(1, 1), (2, 1)], 1, [("median",), ("advance",), ("median",)]),
        ([(1, 2), (2, 1)], 2, [("median",)]),
        ([(1, 1), (2, 2)], 2, [("median",)]),
        ([(1, 1), (2, 1), (3, 1)], 3, [("median",)]),
        ([(5, 1), (5, 2), (9, 1)], 3, [("median",)]),
        ([(1, 3), (2, 1), (3, 1)], 3, [("median",)]),
        ([(1, 1), (2, 1)], 2, [("add", 2, 1), ("median",)]),
        ([(1, 2), (2, 1)], 2, [("remove", 1, 1), ("median",)]),
        ([(1, 1), (2, 1)], 2, [("remove", 9, 1), ("median",)]),
        ([(1, 1), (2, 1), (3, 1)], 2, [("advance",), ("remove", 2, 1), ("median",)]),
        ([(4, 1), (4, 1), (4, 1)], 3, [("median",)]),
    ]

    for _ in range(12):
        n = rng.randint(0, 5)
        items = [(rng.randint(0, 3), rng.randint(1, 3)) for _ in range(n)]
        window_size = rng.randint(0, n)
        q = rng.randint(0, 6)
        queries = []
        for _ in range(q):
            kind = rng.choice(["advance", "add", "remove", "median"])
            if kind == "advance":
                queries.append(("advance",))
            elif kind == "add":
                queries.append(("add", rng.randint(0, 3), rng.randint(1, 3)))
            elif kind == "remove":
                queries.append(("remove", rng.randint(0, 3), rng.randint(1, 3)))
            else:
                queries.append(("median",))
        cases.append((items, window_size, queries))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        items = [(rng.randint(0, 1000), rng.randint(1, 1000)) for _ in range(n)]
        window_size = 1000
        q = 20000
        queries = []
        for _ in range(q):
            kind = rng.choice(["advance", "add", "remove", "median"])
            if kind == "advance":
                queries.append(("advance",))
            elif kind == "add":
                queries.append(("add", rng.randint(0, 1000), rng.randint(1, 1000)))
            elif kind == "remove":
                queries.append(("remove", rng.randint(0, 1000), rng.randint(1, 1000)))
            else:
                queries.append(("median",))
        cases.append((items, window_size, queries))
    return cases
