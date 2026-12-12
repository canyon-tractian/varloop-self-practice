import itertools

SPEC = '''constrained_merge_weight_tree_dp(weights, max_depth)

Build a binary hierarchy whose leaves are exactly the given weights, each used once.
Internal nodes have exactly two children. The root has depth 0; a leaf's depth is the
number of edges from the root to that leaf. Every leaf must satisfy depth <= max_depth.

The cost of an internal node is the sum of the weights of the leaves in its subtree.
The total cost is the sum of the costs of all internal nodes. Return the minimum possible
total cost over all valid binary hierarchies, or -1 if no valid hierarchy exists.

Input limits: 0 <= len(weights) <= 300; each weight is a positive integer <= 10^9;
0 <= max_depth <= 20. The solution must handle the largest inputs in about one second.

Worked example: constrained_merge_weight_tree_dp([3, 5, 2], 2) == 15.'''

ENTRY = "constrained_merge_weight_tree_dp"

def brute(weights, max_depth):
    n = len(weights)
    if n <= 1:
        return 0
    if max_depth < 1:
        return -1
    if n > (1 << max_depth):
        return -1

    def rec(items, depth):
        if len(items) == 1:
            return [(0, depth)]
        total = sum(weights[i] for i in items)
        results = []
        for split in range(1, len(items)):
            left = items[:split]
            right = items[split:]
            for lcost, lmax in rec(left, depth + 1):
                for rcost, rmax in rec(right, depth + 1):
                    results.append((lcost + rcost + total, max(lmax, rmax)))
        return results

    best = None
    for perm in itertools.permutations(range(n)):
        for cost, max_leaf_depth in rec(list(perm), 0):
            if max_leaf_depth <= max_depth:
                if best is None or cost < best:
                    best = cost
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 5),
        ([5], 0),
        ([5], 3),
        ([1, 1], 1),
        ([1, 1], 0),
        ([1, 1, 1], 1),
        ([1, 1, 1], 2),
        ([2, 2, 2, 2], 2),
        ([10, 1, 1], 2),
        ([1000000000, 1, 1], 2),
        ([1, 2, 3, 4, 5, 6], 3),
        ([7, 7, 7, 7, 7], 3),
        ([1, 1, 1, 1, 1, 1, 1], 3),
        ([1, 1, 1, 1, 1, 1, 1], 2),
        ([5, 1, 4, 1, 5, 9, 2], 4),
        ([3, 5, 2], 2),
        ([3, 5, 2], 1),
        ([1, 2, 3], 2),
        ([1, 2, 3], 1),
        ([9, 8, 7, 6], 2),
        ([9, 8, 7, 6], 1),
        ([4, 4, 4, 4, 4], 3),
        ([2, 2, 2, 2, 2, 2], 3),
        ([2, 2, 2, 2, 2, 2], 2),
    ]
    for _ in range(10):
        n = rng.randint(0, 6)
        weights = [rng.randint(1, 20) for _ in range(n)]
        max_depth = rng.randint(0, 4)
        cases.append((weights, max_depth))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        weights = [rng.randint(1, 10 ** 9) for _ in range(300)]
        cases.append((weights, 20))
    return cases
