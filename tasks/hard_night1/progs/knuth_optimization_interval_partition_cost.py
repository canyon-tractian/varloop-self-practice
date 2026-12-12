import random
import itertools

SPEC = '''
Given a list of integers `values` and an integer `block_count`, partition the sequence into exactly `block_count` nonempty contiguous blocks. The cost of a block is the square of the sum of its elements. The total cost is the sum of the block costs. Return the minimum total cost as an integer.

Rules:
- `0 <= block_count <= len(values)`.
- If `values` is empty, then `block_count` is `0` and the return value is `0`.
- Every block must contain at least one element.
- Blocks must be contiguous and cover `values` exactly once, in order.
- The optimal split has a monotone convexity property.
- Input limits: `len(values) <= 1000`, `block_count <= 500`, and every value is an integer between -1000 and 1000 inclusive.
- The solution must handle the largest inputs in about a second.

Worked example:
`knuth_optimization_interval_partition_cost([1, 2, 3, 4], 2) == 52`
because the best partition is `[1, 2, 3]` and `[4]`, with cost `6**2 + 4**2 = 36 + 16 = 52`.
'''

ENTRY = "knuth_optimization_interval_partition_cost"

def brute(values, block_count):
    n = len(values)
    if n == 0:
        return 0 if block_count == 0 else None
    if block_count < 1 or block_count > n:
        return None

    best = None
    for cut in itertools.combinations(range(1, n), block_count - 1):
        total = 0
        start = 0
        for end in cut:
            s = sum(values[start:end])
            total += s * s
            start = end
        s = sum(values[start:n])
        total += s * s
        if best is None or total < best:
            best = total
    return best

def gen_small(rng):
    cases = [
        ([], 0),
        ([0], 1),
        ([7], 1),
        ([1, 2, 3], 1),
        ([1, 2, 3], 2),
        ([1, 2, 3], 3),
        ([0, 0, 0, 0], 2),
        ([0, 0, 0, 0], 4),
        ([-3, 4, -5], 2),
        ([10, -10, 20], 2),
        ([7, 7, 7, 7, 7], 3),
        ([1, -1, 2, -2, 3, -3], 3),
        ([5, 5, 5, 5], 2),
        ([-100, 100, -100, 100], 4),
        ([2, 4, 6, 8, 10], 2),
        ([1, 2, 3, 4, 5], 3),
        ([9, 8, 7, 6, 5, 4], 2),
        ([3, 3, 3, 3, 3, 3], 2),
        ([-1, -2, -3, -4], 2),
        ([100, -100, 100, -100, 100], 3),
        ([1, 1, 1, 1, 1, 1, 1], 4),
        ([-50, 50, -50, 50, -50], 2),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 8)
        m = rng.randint(1, n)
        values = [rng.randint(-5, 5) for _ in range(n)]
        cases.append((values, m))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1000
        m = 500
        values = [rng.randint(-50, 50) for _ in range(n)]
        cases.append((values, m))
    return cases
