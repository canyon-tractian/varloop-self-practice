import random

SPEC = '''
minimum_cost_k_subsegment_xor_zero(a, w, k)

Partition the integer list a into exactly k nonempty consecutive subsegments.
Each element a[i] has a nonnegative integer weight w[i]. For a subsegment S,
let x(S) be the bitwise xor of the a-values in S. The cost of S is the sum of
the w-values in S. The objective is:

    (number of subsegments whose x(S) is nonzero) + (sum of the costs of all subsegments)

Return that objective as an integer.

Rules:
- a and w have the same length n.
- 0 <= a[i] < 2^20.
- 0 <= w[i] <= 10^9.
- For n = 0, k must be 0 and the answer is 0.
- For n >= 1, 1 <= k <= n.
- Every subsegment must be nonempty and consecutive.
- The sum of subsegment costs is always sum(w), independent of the partition.

Input size limits:
- n <= 1200
- k <= 25
- a[i] < 2^20
- w[i] <= 10^9
- A correct solution must handle the largest sizes in about one second.

Worked example:
minimum_cost_k_subsegment_xor_zero([1, 2, 3, 4], [10, 20, 30, 40], 2) == 101
Reason: sum(w) = 100. The total xor is 1 ^ 2 ^ 3 ^ 4 = 4, so both subsegments cannot have xor 0.
Partition [1, 2, 3] and [4]: the first xor is 0 and the second is 4, so exactly one
subsegment has nonzero xor. Objective = 100 + 1 = 101.
'''

ENTRY = "minimum_cost_k_subsegment_xor_zero"


def brute(a, w, k):
    n = len(a)
    if k == 0:
        return 0 if n == 0 else None
    if k < 0 or k > n:
        return None
    total_w = sum(w)
    best = None

    def rec(start, remaining, nonzero_count):
        nonlocal best
        if remaining == 1:
            x = 0
            for i in range(start, n):
                x ^= a[i]
            value = total_w + nonzero_count + (1 if x != 0 else 0)
            if best is None or value < best:
                best = value
            return
        for end in range(start + 1, n - remaining + 2):
            x = 0
            for i in range(start, end):
                x ^= a[i]
            rec(end, remaining - 1, nonzero_count + (1 if x != 0 else 0))

    rec(0, k, 0)
    return best


def gen_small(rng):
    cases = [
        ([], [], 0),
        ([0], [5], 1),
        ([7], [3], 1),
        ([1, 2, 3, 4], [10, 20, 30, 40], 2),
        ([1, 2, 3, 4], [1, 1, 1, 1], 2),
        ([5, 5, 5, 5], [1, 1, 1, 1], 2),
        ([1, 2, 3, 4, 5, 6], [1, 1, 1, 1, 1, 1], 3),
        ([9, 9, 9], [2, 2, 2], 3),
        ([9, 9, 9], [2, 2, 2], 1),
        ([1, 2, 3, 4, 5, 6, 7, 8], [1, 1, 1, 1, 1, 1, 1, 1], 4),
        ([0, 0, 0, 0], [4, 4, 4, 4], 2),
        ([2, 3, 1, 0], [5, 6, 7, 8], 2),
        ([1, 1, 2, 2, 3, 3], [1, 1, 1, 1, 1, 1], 3),
        ([8, 4, 2, 1], [1, 1, 1, 1], 2),
        ([15, 15, 15, 15], [3, 3, 3, 3], 2),
        ([1, 2, 4, 8, 16], [1, 1, 1, 1, 1], 5),
        ([1, 2, 4, 8, 16], [1, 1, 1, 1, 1], 1),
        ([3, 6, 5, 1, 7], [2, 3, 4, 5, 6], 3),
        ([10, 20, 30], [1, 1, 1], 2),
        ([1, 2, 3, 4, 5], [1, 1, 1, 1, 1], 5),
        ([1, 2, 3, 4, 5], [1, 1, 1, 1, 1], 2),
        ([7, 7, 7, 7, 7], [1, 1, 1, 1, 1], 2),
        ([1, 0, 1, 0, 1], [1, 1, 1, 1, 1], 3),
        ([2, 2, 2, 2, 2, 2], [1, 1, 1, 1, 1, 1], 2),
        ([1, 3, 2, 6, 4], [1, 1, 1, 1, 1], 2),
    ]
    while len(cases) < 28:
        n = rng.randint(1, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        w = [rng.randint(0, 20) for _ in range(n)]
        k = rng.randint(1, n)
        cases.append((a, w, k))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1200
        a = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        w = [rng.randint(0, 10 ** 9) for _ in range(n)]
        k = 25
        cases.append((a, w, k))
    return cases
