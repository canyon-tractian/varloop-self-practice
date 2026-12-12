SPEC = '''
minimum_xor_matching_under_budget(items, budget)

Given a list of nonnegative integers `items` and a nonnegative integer `budget`, pair the items into disjoint pairs. The distance of a pair is the bitwise XOR of the two item values. A pairing is feasible when the sum of pair distances is at most `budget`. Among all feasible perfect pairings, return the smallest possible maximum pair distance.

Rules:
- `items` may contain 0 to 20 integers.
- `budget` is a nonnegative integer at most 10^12.
- Each item is a nonnegative integer at most 2^31 - 1.
- If `items` has odd length, return -1.
- If `items` is empty, return 0 when `budget` is nonnegative, otherwise return -1.
- If no feasible perfect pairing exists, return -1.
- The solution must handle the largest sizes in about one second.

Worked example:
minimum_xor_matching_under_budget([1, 2, 3, 4], 6) == 5
'''

ENTRY = "minimum_xor_matching_under_budget"

def brute(items, budget):
    if budget < 0:
        return -1
    items = list(items)
    n = len(items)
    if n % 2 == 1:
        return -1
    if n == 0:
        return 0

    best = None
    current = []

    def rec(remaining):
        nonlocal best
        if not remaining:
            total = sum(current)
            if total <= budget:
                m = max(current) if current else 0
                if best is None or m < best:
                    best = m
            return
        i = remaining[0]
        for j in remaining[1:]:
            current.append(items[i] ^ items[j])
            rec([x for x in remaining[1:] if x != j])
            current.pop()

    rec(list(range(n)))
    return -1 if best is None else best

def gen_small(rng):
    fixed = [
        ([], 0),
        ([], 10),
        ([5], 0),
        ([5, 5], 0),
        ([5, 6], 0),
        ([5, 6], 3),
        ([5, 6], 2),
        ([0, 0, 0, 0], 0),
        ([1, 1, 2, 2], 0),
        ([1, 2, 3, 4], 6),
        ([1, 2, 3, 4], 5),
        ([1, 2, 3, 4], 8),
        ([7, 7, 7, 7], 0),
        ([8, 9, 10, 11], 100),
        ([0, 1, 2, 3], 3),
        ([15, 15, 15, 15], 0),
        ([0, 0, 1, 1], 1),
        ([0, 1, 0, 1], 1),
        ([0, 1, 2, 3], 0),
        ([3, 3, 5, 5], 0),
        ([1, 2, 3, 4, 5, 6], 100),
        ([1, 2, 3, 4, 5, 6], 0),
        ([255, 255, 255, 255], 0),
        ([0, 255, 0, 255], 0),
        ([0, 1, 2, 3, 4, 5], 1000),
    ]
    out = list(fixed)
    while len(out) < 30:
        n = rng.choice([0, 2, 4, 6])
        items = [rng.randint(0, 15) for _ in range(n)]
        budget = rng.randint(0, 20)
        out.append((items, budget))
    return out

def gen_large(rng):
    out = []
    for _ in range(3):
        items = [rng.randint(0, 2 ** 31 - 1) for _ in range(20)]
        out.append((items, 10 ** 12))
    return out
