import itertools

SPEC = '''
minimum_k_median_with_adjacent_xor_smoothness(points, k)

Choose k distinct spoke points from the integer list `points` on a line.
Let the chosen values, sorted increasingly, be b_1 <= b_2 <= ... <= b_k.
The objective value is:

    sum(b_j for j = 1..k) + sum((b_{j+1} XOR b_j) ** 2 for j = 1..k-1)

Return the minimum possible objective value as a Python integer.
If k is not between 1 and len(points), return None.

Rules:
- `points` is a list of integers.
- 1 <= k <= len(points) for valid inputs.
- Values are integers in [0, 2**31 - 1].
- Chosen points are distinct list entries; equal values may be chosen.
- The XOR is bitwise XOR on the integer values.
- The solution must handle n up to 500 and k up to n in about one second.

Worked example:
    minimum_k_median_with_adjacent_xor_smoothness([1, 2, 4], 2) == 12

Explanation: the best pair is (1, 2), giving sum = 3 and (2 XOR 1) ** 2 = 9, so the total is 12.
'''

ENTRY = "minimum_k_median_with_adjacent_xor_smoothness"

def brute(points, k):
    n = len(points)
    if not isinstance(k, int) or k < 1 or k > n:
        return None
    best = None
    for idxs in itertools.combinations(range(n), k):
        vals = sorted(points[i] for i in idxs)
        total = sum(vals)
        for j in range(k - 1):
            total += (vals[j + 1] ^ vals[j]) ** 2
        if best is None or total < best:
            best = total
    return best

def gen_small(rng):
    cases = [
        ([], 1),
        ([7], 1),
        ([7], 2),
        ([3, 3, 3], 2),
        ([0, 2**31 - 1], 1),
        ([0, 2**31 - 1], 2),
        ([5, 5, 9], 2),
        ([1, 2, 4], 2),
        ([1, 2, 4], 3),
        ([1, 2, 4], 1),
        ([8, 4, 2, 1], 4),
        ([10, 20, 30, 40], 2),
        ([15, 10, 15, 10], 2),
        ([2**31 - 1, 0, 2**31 - 1], 2),
        ([6, 6, 6, 6], 3),
        ([9, 9, 9], 3),
        ([1, 1, 2], 2),
        ([7, 7, 7, 7], 4),
        ([0, 0, 0, 0, 0], 3),
        ([2, 4, 8, 16], 2),
        ([3, 1, 2], 2),
        ([4, 8, 2, 6], 2),
        ([5, 1, 9, 2], 3),
        ([13, 7, 11, 5], 2),
        ([2, 3, 5, 7, 11], 3),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 6)
        k = rng.randint(1, n)
        vals = [rng.randint(0, 15) for _ in range(n)]
        cases.append((vals, k))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 500
        k = 250
        points = [rng.randint(0, 2**31 - 1) for _ in range(n)]
        cases.append((points, k))
    return cases
