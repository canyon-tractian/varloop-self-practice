import itertools

SPEC = '''
threshold_dependent_weighted_matching_cost(groups, capacity)

You are given k threshold groups, where groups is a list of k nonempty lists.
Each item in a group is a two-element list [weight, value], where weight is a
positive integer and value is an integer.

A selection chooses exactly one item from every group. Let the chosen items be
s_1, ..., s_k. The final knapsack capacity is

    C = sum(s_i[0] for i in 1..k)

and the selection is valid only if C <= capacity.

For consecutive chosen items x in group i and y in group i+1, the matching edge
weight is

    edge_weight(x, y, C) = x[1] + y[1] + (C % 2) * 7 - (C // 10)

The total cost of a selection is the sum of edge_weight(s_i, s_{i+1}, C) over
i = 1, ..., k - 1.

Return the maximum total cost over all valid selections. Return -1 if no valid
selection exists. For k = 0, return 0. For k = 1, return 0 if the chosen item
fits within capacity, otherwise return -1.

Input limits: 0 <= k <= 150, each group has 1 to 4 items, weight is 1 to 3,
value is -50 to 50, and capacity is 0 to 300. The largest inputs must be
handled in about a second.

Worked example:
groups = [[[1, 3]], [[1, 4]]], capacity = 2
The only selection has C = 2. edge_weight([1, 3], [1, 4], 2)
= 3 + 4 + (2 % 2) * 7 - (2 // 10) = 7.
Return 7.
'''

ENTRY = "threshold_dependent_weighted_matching_cost"


def brute(groups, capacity):
    k = len(groups)
    if k == 0:
        return 0
    best = None
    for combo in itertools.product(*groups):
        c = 0
        valid = True
        for item in combo:
            c += item[0]
            if c > capacity:
                valid = False
                break
        if not valid:
            continue
        total = 0
        for i in range(len(combo) - 1):
            x = combo[i]
            y = combo[i + 1]
            total += x[1] + y[1] + (c % 2) * 7 - (c // 10)
        if best is None or total > best:
            best = total
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        ([], 10),
        ([[[1, 5]]], 0),
        ([[[1, 5]]], 1),
        ([[[2, 5]]], 1),
        ([[[1, 0]], [[1, 0]]], 1),
        ([[[1, 0]], [[1, 0]]], 2),
        ([[[1, 3]], [[1, 4]]], 2),
        ([[[1, 3], [2, 9]], [[1, 4]]], 2),
        ([[[1, 5], [1, 1]], [[1, 0]]], 2),
        ([[[1, 0]], [[1, 0]], [[1, 0]]], 3),
        ([[[1, 0]], [[1, 0]], [[1, 0]]], 2),
        ([[[2, 10]], [[2, 10]]], 4),
        ([[[2, 10]], [[2, 10]]], 3),
        ([[[10, 100]], [[10, 100]]], 20),
        ([[[10, 100]], [[10, 100]]], 19),
        ([[[1, 100], [1, -100]], [[1, 100], [1, -100]]], 2),
        ([[[1, 50], [1, 50]], [[1, 50]]], 2),
        ([[[3, 1]], [[3, 2]], [[3, 3]]], 9),
        ([[[3, 1]], [[3, 2]], [[3, 3]]], 8),
        ([[[1, 0], [2, 100]], [[1, 0], [2, 100]]], 3),
        ([[[1, 0], [2, 100]], [[1, 0], [2, 100]]], 4),
        ([[[1, 0], [1, 0], [1, 0]], [[1, 0], [1, 0], [1, 0]], [[1, 0], [1, 0], [1, 0]]], 3),
        ([[[1, 0], [1, 0]], [[1, 0], [1, 0]]], 2),
        ([[[1, 0]], [[1, 0]]], 2),
        ([[[1, 7], [1, -7]], [[1, 7], [1, -7]]], 2),
        ([[[1, 0], [1, 0]], [[1, 0], [1, 0]], [[1, 0], [1, 0]]], 3),
    ]
    for _ in range(12):
        k = rng.randint(1, 4)
        groups = []
        for _ in range(k):
            m = rng.randint(1, 3)
            groups.append([[rng.randint(1, 2), rng.randint(-5, 5)] for _ in range(m)])
        capacity = rng.randint(0, 2 * k)
        cases.append((groups, capacity))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        k = 150
        groups = []
        for _ in range(k):
            groups.append([[rng.randint(1, 2), rng.randint(-50, 50)] for _ in range(4)])
        cases.append((groups, 225))
    return cases
