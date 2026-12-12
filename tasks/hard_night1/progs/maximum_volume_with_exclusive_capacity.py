SPEC = '''
maximum_volume_with_exclusive_capacity(items, capacities, weight_limit)

items is a list of n item tuples (size, weight, group).
capacities is a list of G nonnegative integers, one exact quota for each group.
weight_limit is a nonnegative integer.

Rules:
- Select any subset of the items.
- For every group g in [0, G), exactly capacities[g] selected items may come from group g.
- The sum of weights of selected items must not exceed weight_limit.
- Maximize the sum of sizes of selected items.
- Return that maximum size sum as an int.
- If no subset satisfies the exact group quotas and the weight limit, return -1.

Input limits:
- 0 <= n <= 30.
- 0 <= G <= 3.
- 0 <= capacities[g] <= 10 for every g, and sum(capacities) <= n.
- 0 <= weight_limit <= 120.
- 1 <= size <= 20 and 1 <= weight <= 20.
- The solution must handle the largest sizes in about a second.

Worked example:
items = [(5, 2, 0), (4, 1, 0), (3, 3, 1), (2, 1, 1)]
capacities = [1, 1]
weight_limit = 4
The best choices are (5, 2, 0) with (2, 1, 1), or (4, 1, 0) with (3, 3, 1); both give total size 7 and total weight at most 4.
Return 7.
'''

ENTRY = "maximum_volume_with_exclusive_capacity"


def brute(items, capacities, weight_limit):
    n = len(items)
    G = len(capacities)
    best = -1
    for mask in range(1 << n):
        counts = [0] * G
        total_weight = 0
        total_size = 0
        for i in range(n):
            if (mask >> i) & 1:
                size, weight, group = items[i]
                counts[group] += 1
                total_weight += weight
                total_size += size
        if counts == list(capacities) and total_weight <= weight_limit:
            if total_size > best:
                best = total_size
    return best


def gen_small(rng):
    cases = [
        ([], [], 0),
        ([(1, 1, 0)], [1], 1),
        ([(1, 1, 0)], [0], 1),
        ([(5, 1, 0)], [1], 0),
        ([(5, 1, 0), (5, 1, 0)], [1], 1),
        ([(1, 5, 0), (2, 1, 0)], [1], 2),
        ([(3, 2, 0), (4, 2, 0), (5, 2, 0)], [2], 4),
        ([(9, 1, 0), (8, 1, 1)], [1, 1], 2),
        ([(9, 5, 0), (8, 1, 1)], [1, 1], 5),
        ([(7, 1, 0), (6, 1, 0), (5, 1, 1)], [2, 1], 3),
        ([(10, 3, 0), (9, 3, 0), (8, 3, 1)], [2, 1], 5),
        ([(4, 2, 0), (4, 2, 0), (4, 2, 0)], [3], 6),
        ([(1, 1, 0), (1, 1, 1), (1, 1, 2)], [1, 1, 1], 3),
        ([(1, 1, 0), (1, 1, 1), (1, 1, 2)], [1, 1, 1], 2),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        G = rng.randint(1, 3)
        items = []
        for _ in range(n):
            items.append((rng.randint(1, 9), rng.randint(1, 4), rng.randint(0, G - 1)))
        total = rng.randint(0, n)
        caps = [0] * G
        remaining = total
        for g in range(G):
            if g == G - 1:
                caps[g] = remaining
            else:
                take = rng.randint(0, remaining)
                caps[g] = take
                remaining -= take
        weight_limit = rng.randint(0, 12)
        cases.append((items, caps, weight_limit))
    return cases


def gen_large(rng):
    cases = []
    for case_idx in range(3):
        n = 30
        G = 3
        caps = [10, 10, 10]
        items = []
        for i in range(n):
            group = i % G
            items.append((rng.randint(1, 20), rng.randint(1, 20), group))
        if case_idx == 2:
            weight_limit = 0
        else:
            weight_limit = rng.randint(60, 120)
        cases.append((items, caps, weight_limit))
    return cases
