SPEC = '''
noncrossing_partition_xor_min_cost(values)

Given a list `values` of integers, partition the sequence into disjoint adjacent-position pairs (a perfect matching on the sequence positions) such that the pairs do not cross. A pair is a two-element subset {i, j} of positions with i < j. Two pairs {i, j} and {k, l} cross when i < k < j < l. The cost of a pair is `values[i] ^ values[j]`. Return the minimum possible sum of pair costs over all noncrossing perfect matchings.

Rules:
- `values` is a list of integers.
- If `len(values)` is odd, return `None`.
- If `values` is empty, return `0`.
- Otherwise return one integer: the minimum total xor cost.
- Input size limits: `0 <= len(values) <= 260`, and each value is an integer in `[0, 2**31 - 1]`.
- The solution must handle the largest sizes in about one second.

Worked example:
`noncrossing_partition_xor_min_cost([1, 2, 3, 4]) == 6`
because the noncrossing pairing `((1, 4), (2, 3))` costs `(1 ^ 4) + (2 ^ 3) = 5 + 1 = 6`.
'''

ENTRY = "noncrossing_partition_xor_min_cost"

def brute(values):
    values = list(values)
    if len(values) % 2 == 1:
        return None
    if not values:
        return 0
    best = None
    n = len(values)
    for j in range(1, n):
        left = brute(values[1:j])
        right = brute(values[j + 1:])
        cost = (values[0] ^ values[j]) + left + right
        if best is None or cost < best:
            best = cost
    return best

def gen_small(rng):
    cases = [
        [],
        [5],
        [1, 2],
        [0, 0],
        [7, 7],
        [1, 2, 3],
        [1, 2, 3, 4],
        [0, 1, 2, 3, 4, 5],
        [9, 9, 9, 9],
        [2**31 - 1, 2**31 - 1],
        [0, 2**31 - 1],
        [5, 5, 5, 5, 5, 5],
        [1, 2, 3, 4, 5, 6],
        [8, 8, 8, 8, 8, 8, 8, 8],
        [3, 1, 4, 1, 5, 9, 2, 6],
        [10, 20, 30, 40, 50, 60],
        [1, 1, 2, 2, 3, 3],
        [4, 4, 4, 4],
        [2, 4, 6, 8, 10, 12],
        [15, 15, 15, 15, 15, 15],
        [0, 0, 0, 0],
        [2**20, 2**20, 2**20, 2**20],
        [1, 2, 3, 4, 5, 6, 7, 8],
        [100, 200, 300, 400],
        [7, 8, 9, 10, 11, 12],
    ]
    return [(case,) for case in cases]

def gen_large(rng):
    cases = []
    for _ in range(3):
        values = [rng.randint(0, 2**31 - 1) for _ in range(260)]
        cases.append((values,))
    return cases
