SPEC = '''
exact_median_window_with_weighted_items(values, weights, operations)

You are given:
- values: a list of n integers in [1, 40].
- weights: a list of n nonnegative integers, the initial weight of each position.
- operations: a list of operations applied in order. Each operation is a tuple:
  - ("add", i, delta): increase the current weight of position i by delta.
  - ("delete", i, delta): decrease the current weight of position i by delta. The operation is valid: it never makes a weight negative.
  - ("query", l, r): ask for the weighted median of the subarray values[l:r+1] under the current weights. l and r are inclusive 0-based indices with 0 <= l <= r < n.

For a query, consider only positions in [l, r] whose current weight is positive. Let total be the sum of those weights.
- If total == 0, the query result is None.
- Otherwise, sort the positive-weight values in the window. Equal values are combined before comparing cumulative weights. Find the smallest value v such that the sum of weights of all positions with value <= v is at least half of total. Equivalently, if cumsum is that cumulative weight, choose the first value v with 2 * cumsum >= total. Return v.

Return a list containing one result per ("query", l, r) operation, in the order the queries appear.

Input size limits:
- 0 <= n <= 40000.
- values[i] is an integer in [1, 40].
- initial weights are nonnegative integers at most 1000000.
- operations has at most 40000 operations.
- delta in "add" and "delete" is a positive integer at most 1000000.
- The solution must handle the largest sizes in about a second.

Worked example:
values = [5, 1, 3, 3, 2]
weights = [1, 2, 1, 1, 3]
operations = [("query", 0, 4), ("add", 0, 2), ("query", 0, 4), ("delete", 1, 1), ("query", 0, 4)]
returns [2, 2, 3]
'''

ENTRY = "exact_median_window_with_weighted_items"

def brute(values, weights, operations):
    w = list(weights)
    out = []
    for op in operations:
        if op[0] == "add":
            _, i, delta = op
            w[i] += delta
        elif op[0] == "delete":
            _, i, delta = op
            w[i] -= delta
        elif op[0] == "query":
            _, l, r = op
            pairs = [(values[i], w[i]) for i in range(l, r + 1) if w[i] > 0]
            total = sum(weight for _, weight in pairs)
            if total == 0:
                out.append(None)
                continue
            pairs.sort(key=lambda item: item[0])
            cumsum = 0
            median = None
            i = 0
            while i < len(pairs):
                value = pairs[i][0]
                j = i
                group = 0
                while j < len(pairs) and pairs[j][0] == value:
                    group += pairs[j][1]
                    j += 1
                cumsum += group
                if 2 * cumsum >= total:
                    median = value
                    break
                i = j
            out.append(median)
    return out

def gen_small(rng):
    cases = [
        ([], [], []),
        ([7], [0], [("query", 0, 0)]),
        ([7], [5], [("query", 0, 0)]),
        ([3, 1, 2], [1, 1, 1], [("query", 0, 2)]),
        ([2, 2, 2, 1], [1, 1, 1, 1], [("query", 0, 3)]),
        ([1, 2, 3], [0, 0, 0], [("query", 0, 2)]),
        ([5, 5, 5], [2, 2, 2], [("query", 0, 2)]),
        ([4, 1, 4, 1], [1, 1, 1, 1], [("query", 0, 3)]),
        ([1, 2], [1, 1], [("query", 0, 1)]),
        ([1, 2], [1, 1], [("query", 0, 0), ("query", 1, 1)]),
        ([9, 8, 7], [3, 1, 1], [("query", 0, 2), ("add", 0, 1), ("query", 0, 2)]),
        ([1, 2, 3, 4], [1, 1, 1, 1], [("query", 0, 3), ("delete", 0, 1), ("query", 0, 3)]),
        ([6, 6, 6, 6], [0, 0, 0, 0], [("add", 0, 2), ("query", 0, 3)]),
        ([2, 1, 3], [5, 1, 1], [("query", 0, 2), ("delete", 0, 3), ("query", 0, 2)]),
        ([3, 3, 1], [1, 1, 2], [("query", 0, 2)]),
        ([1, 1, 2, 2], [2, 2, 1, 1], [("query", 0, 3)]),
        ([10, 20, 30], [1, 2, 1], [("query", 0, 2)]),
        ([1, 2, 3, 4, 5], [1, 1, 1, 1, 1], [("query", 1, 3)]),
        ([5, 1, 5, 1], [1, 1, 1, 1], [("query", 0, 3)]),
        ([2, 2, 1], [1, 1, 2], [("query", 0, 2)]),
        ([4, 4, 4, 1, 1], [1, 1, 1, 2, 2], [("query", 0, 4)]),
        ([7, 7, 7, 7, 7], [1, 1, 1, 1, 1], [("query", 0, 4)]),
        ([1, 2, 3, 4, 5, 6], [1, 1, 1, 1, 1, 1], [("query", 0, 5)]),
        ([8, 8, 8, 8, 8, 8], [1, 1, 1, 1, 1, 1], [("query", 0, 5)]),
    ]
    for _ in range(8):
        n = rng.randint(1, 6)
        values = [rng.randint(1, 4) for _ in range(n)]
        weights = [rng.randint(0, 3) for _ in range(n)]
        cur = weights.copy()
        ops = []
        for _ in range(rng.randint(1, 6)):
            roll = rng.random()
            if roll < 0.45:
                i = rng.randrange(n)
                delta = rng.randint(1, 2)
                ops.append(("add", i, delta))
                cur[i] += delta
            elif roll < 0.75:
                candidates = [i for i, weight in enumerate(cur) if weight > 0]
                if candidates:
                    i = rng.choice(candidates)
                    delta = rng.randint(1, cur[i])
                    ops.append(("delete", i, delta))
                    cur[i] -= delta
                else:
                    l = rng.randrange(n)
                    r = rng.randint(l, n - 1)
                    ops.append(("query", l, r))
            else:
                l = rng.randrange(n)
                r = rng.randint(l, n - 1)
                ops.append(("query", l, r))
        if rng.random() < 0.7:
            l = rng.randrange(n)
            r = rng.randint(l, n - 1)
            ops.append(("query", l, r))
        cases.append((values, weights, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 40000
        values = [rng.randint(1, 40) for _ in range(n)]
        weights = [rng.randint(0, 5) for _ in range(n)]
        cur = weights.copy()
        ops = []
        for _ in range(40000):
            roll = rng.random()
            if roll < 0.35:
                i = rng.randrange(n)
                delta = rng.randint(1, 3)
                ops.append(("add", i, delta))
                cur[i] += delta
            elif roll < 0.65:
                i = rng.randrange(n)
                if cur[i] > 0:
                    delta = rng.randint(1, cur[i])
                    ops.append(("delete", i, delta))
                    cur[i] -= delta
                else:
                    l = rng.randrange(n)
                    r = rng.randint(l, n - 1)
                    ops.append(("query", l, r))
            else:
                l = rng.randrange(n)
                r = rng.randint(l, n - 1)
                ops.append(("query", l, r))
        cases.append((values, weights, ops))
    return cases
