SPEC = '''
minimum_weight_node_visit_order_prefix_query(left, right)

You are given two nondecreasing integer lists `left` and `right`. The nodes are the elements of these two lists. A visit order is a list of elements that contains every element exactly once and is a prefix-preserving merge: the subsequence of elements coming from `left` appears in the same relative order as `left`, and the subsequence of elements coming from `right` appears in the same relative order as `right`.

The weight of an adjacent pair `(x, y)` in the visit order is `abs(x - y)`. The total weight of a visit order is the sum of adjacent pair weights over all adjacent positions in the order.

Return the minimum possible total weight as an integer. If several visit orders attain the minimum, return only the minimum weight.

Input size limits: `len(left) + len(right) <= 240`; each list is nondecreasing; every value is an integer in `[-10**9, 10**9]`; lists may be empty and may contain duplicates. A correct solution must handle the largest allowed inputs in about one second.

Worked example:
`minimum_weight_node_visit_order_prefix_query([1, 4], [2, 3]) == 3`
because the order `[1, 2, 3, 4]` is a prefix-preserving merge with adjacent weights `1 + 1 + 1 = 3`, which is minimal.
'''

ENTRY = "minimum_weight_node_visit_order_prefix_query"

def brute(left, right):
    import itertools
    n = len(left) + len(right)
    best = None
    for positions in itertools.combinations(range(n), len(left)):
        pos = set(positions)
        order = []
        li = 0
        ri = 0
        for i in range(n):
            if i in pos:
                order.append(left[li])
                li += 1
            else:
                order.append(right[ri])
                ri += 1
        cost = 0
        for i in range(n - 1):
            cost += abs(order[i] - order[i + 1])
        if best is None or cost < best:
            best = cost
    return 0 if best is None else best

def gen_small(rng):
    cases = [
        ([], []),
        ([7], []),
        ([], [9]),
        ([1], [2]),
        ([1, 2], []),
        ([], [1, 2]),
        ([1, 2, 3], [4, 5]),
        ([10, 20], [30, 40]),
        ([1, 100], [2, 3]),
        ([5, 5], [5, 5]),
        ([0, 10**9], [5 * 10**8]),
        ([-10**9, 10**9], [0]),
        ([2, 4, 6], [1, 3, 5]),
        ([1, 2, 3, 4], [5, 6, 7, 8]),
        ([1, 2], [1, 2]),
        ([100, 200], [150]),
        ([1, 2, 3], [2, 4]),
        ([9], [6, 7, 8]),
        ([1, 2, 3, 4, 5], []),
        ([], [1, 2, 3, 4, 5]),
        ([1, 2, 3, 4, 5], [6, 7]),
        ([1, 2, 3, 4, 5, 6], [7]),
        ([1, 2, 3, 4, 5, 6, 7], []),
        ([], [1, 2, 3, 4, 5, 6, 7, 8]),
        ([1, 2, 3, 4, 5, 6, 7, 8], [9, 10]),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9], [10]),
        ([1, 2, 3, 4, 5, 6, 7, 8], []),
        ([3, 3, 4, 4, 5], [3, 4, 5, 6]),
    ]
    while len(cases) < 32:
        m = rng.randint(0, 4)
        k = rng.randint(0, 4)
        left = sorted(rng.randint(0, 6) for _ in range(m))
        right = sorted(rng.randint(0, 6) for _ in range(k))
        cases.append((left, right))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        left = sorted(rng.randint(-10**9, 10**9) for _ in range(120))
        right = sorted(rng.randint(-10**9, 10**9) for _ in range(120))
        cases.append((left, right))
    return cases
