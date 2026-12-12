SPEC = '''
xor_side_knapsack_value(items, limit, allowed_residues)

items is a list of n tuples (weight, value, tag).
- 1 <= weight <= 20
- 1 <= value <= 1000
- 0 <= tag <= 255
limit is an integer between 1 and 2500.
allowed_residues is a nonempty list of integers from 0 to 7.

The XOR tag residue of a chosen subset is (xor of the chosen tags) mod 8.
Choose any subset of items whose total weight is at most limit and whose XOR tag residue is in allowed_residues.
Maximize the sum of chosen values.
The empty subset is allowed only when 0 is in allowed_residues, and it has value 0.
If no valid subset exists, return -1. Otherwise return the maximum value as an int.

Constraints: n <= 800, limit <= 2500. The solution must handle the largest sizes in about a second.

Worked example:
xor_side_knapsack_value([(2, 10, 1), (3, 20, 2), (4, 30, 3)], 6, [1])
returns 10, by choosing only the first item: weight 2, value 10, tag residue 1.
'''

ENTRY = "xor_side_knapsack_value"

def brute(items, limit, allowed_residues):
    allowed = set(allowed_residues)
    best = 0 if 0 in allowed else None
    n = len(items)
    for mask in range(1, 1 << n):
        weight = 0
        value = 0
        tag_xor = 0
        for i in range(n):
            if (mask >> i) & 1:
                w, v, t = items[i]
                weight += w
                value += v
                tag_xor ^= t
        if weight <= limit and (tag_xor % 8) in allowed:
            if best is None or value > best:
                best = value
    return -1 if best is None else best

def gen_small(rng):
    edge_cases = [
        ([], 5, [0]),
        ([], 5, [1]),
        ([(2, 10, 0)], 1, [0]),
        ([(2, 10, 0)], 2, [1]),
        ([(2, 10, 0)], 2, [0]),
        ([(2, 10, 1)], 2, [1]),
        ([(2, 10, 1)], 2, [0]),
        ([(1, 5, 3), (1, 5, 3)], 2, [0]),
        ([(1, 5, 3), (1, 5, 3)], 2, [3]),
        ([(1, 5, 3), (1, 5, 3)], 1, [3]),
        ([(1, 5, 3), (1, 5, 3)], 2, [0, 3]),
        ([(1, 5, 7), (1, 5, 7)], 2, [0]),
        ([(1, 5, 7), (1, 5, 7)], 2, [7]),
        ([(1, 5, 7), (1, 5, 7)], 2, [0, 7]),
        ([(1, 5, 1), (1, 5, 2)], 2, [3]),
        ([(1, 5, 1), (1, 5, 2)], 2, [0]),
        ([(1, 5, 1), (1, 5, 2)], 2, [0, 3]),
        ([(1, 5, 4), (1, 5, 4)], 2, [0]),
        ([(1, 5, 4), (1, 5, 4)], 2, [4]),
        ([(1, 5, 9), (1, 5, 9)], 2, [1]),
        ([(1, 5, 9), (1, 5, 9)], 2, [0]),
        ([(1, 5, 8), (1, 5, 8)], 2, [0]),
    ]
    random_cases = []
    for _ in range(20):
        n = rng.randint(0, 6)
        items = [
            (rng.randint(1, 3), rng.randint(1, 20), rng.randint(0, 15))
            for _ in range(n)
        ]
        k = rng.randint(1, 3)
        allowed = sorted(rng.sample(range(8), k))
        random_cases.append((items, rng.randint(0, 8), allowed))
    return edge_cases + random_cases

def gen_large(rng):
    cases = []
    for allowed in ([0, 1, 2, 3], [0, 4, 5], [0, 7]):
        items = [
            (rng.randint(1, 20), rng.randint(1, 1000), rng.randint(0, 255))
            for _ in range(800)
        ]
        cases.append((items, 2500, allowed))
    return cases
