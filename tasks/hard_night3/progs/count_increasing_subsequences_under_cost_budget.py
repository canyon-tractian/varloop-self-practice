import itertools

SPEC = '''
count_increasing_subsequences_under_cost_budget(a, limit) -> int

You are given a list `a` of positive integers and a nonnegative integer `limit`.
The cost of a positive integer `x` is the number of decimal digits of `x`.
A subsequence is a choice of zero or more elements of `a`, preserving their original order.
A subsequence is nondecreasing if each chosen value is greater than or equal to the previous chosen value.
The cost of a subsequence is the sum of the costs of its chosen elements.
Count all subsequences, including the empty subsequence, whose total cost is at most `limit`.

Input size limits:
- `0 <= len(a) <= 3000`
- `1 <= a[i] <= 10**9`
- `0 <= limit <= 12`
- The solution must handle the largest sizes in about one second.

Worked example:
`a = [1, 2, 10]`, `limit = 2`
Costs are `cost(1)=1`, `cost(2)=1`, `cost(10)=2`.
Valid subsequences include: empty, `[1]`, `[2]`, `[1, 2]`, `[10]`.
Return `5`.
'''

ENTRY = "count_increasing_subsequences_under_cost_budget"

def brute(a, limit):
    count = 0
    n = len(a)
    for size in range(0, n + 1):
        for idxs in itertools.combinations(range(n), size):
            vals = [a[i] for i in idxs]
            if all(vals[i] <= vals[i + 1] for i in range(len(vals) - 1)):
                cost = sum(len(str(v)) for v in vals)
                if cost <= limit:
                    count += 1
    return count

def gen_small(rng):
    return [
        ([], 0),
        ([], 5),
        ([5], 0),
        ([5], 1),
        ([5], 2),
        ([1, 1], 1),
        ([1, 1], 2),
        ([2, 1], 5),
        ([1, 2, 2], 2),
        ([1, 2, 2], 3),
        ([9, 9, 9], 3),
        ([9, 9, 9], 2),
        ([10, 20], 4),
        ([10, 20], 3),
        ([100, 100], 4),
        ([100, 100], 3),
        ([1, 10, 100], 3),
        ([1, 10, 100], 2),
        ([7, 7, 7, 7], 4),
        ([7, 7, 7, 7], 3),
        ([123, 123, 456], 6),
        ([123, 123, 456], 5),
        ([5, 5, 5], 0),
        ([5, 5, 5], 1),
        ([1000000], 7),
        ([1000000], 6),
        ([1, 2, 3, 4, 5], 5),
        ([1, 2, 3, 4, 5], 4),
    ]

def gen_large(rng):
    def make(n, lo, hi):
        return [rng.randint(lo, hi) for _ in range(n)]

    return [
        (make(3000, 1, 10 ** 6), 8),
        (make(3000, 1, 10 ** 9), 12),
        (make(3000, 1, 100), 12),
    ]
