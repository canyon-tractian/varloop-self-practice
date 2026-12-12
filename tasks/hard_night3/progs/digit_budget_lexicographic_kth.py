import random
from collections import Counter

SPEC = '''
digit_budget_lexicographic_kth(digits, weights, budget, k)

digits: list of decimal digits, length n with 0 <= n <= 12.
weights: list of 10 nonnegative integers, weights[d] is the weight of digit d.
budget: nonnegative integer, 0 <= budget <= 30.
k: positive integer, 1 <= k <= 10^9.

An integer is obtainable iff it is a positive integer whose decimal representation
uses each digit at most as many times as it appears in digits, has no leading
zero, and the sum of weights[d] over the digits used is at most budget.
The integer 0 is not obtainable.

Return the kth smallest obtainable integer in numeric order. If fewer than k
obtainable integers exist, return -1.

Input size limits: n <= 12, budget <= 30, k <= 10^9. A correct solution must
handle the largest inputs in about a second.

Worked example:
digit_budget_lexicographic_kth([1, 2, 3], [1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 3, 4)
returns 12.
'''

ENTRY = "digit_budget_lexicographic_kth"

def brute(digits, weights, budget, k):
    if k < 1:
        return -1
    counts = Counter(digits)
    results = set()

    def rec(current, used, weight_sum):
        if current:
            results.add(int("".join(current)))
        for d in range(10):
            if used[d] >= counts[d]:
                continue
            w = weights[d]
            if weight_sum + w > budget:
                continue
            if not current and d == 0:
                continue
            used[d] += 1
            current.append(str(d))
            rec(current, used, weight_sum + w)
            current.pop()
            used[d] -= 1

    rec([], Counter(), 0)
    if len(results) < k:
        return -1
    return sorted(results)[k - 1]

def gen_small(rng):
    W1 = [1] * 10
    Z = [0] * 10
    return [
        ([], W1, 5, 1),
        ([5], W1, 0, 1),
        ([5], Z, 0, 1),
        ([5], Z, 0, 2),
        ([1, 2], W1, 3, 1),
        ([1, 2], W1, 3, 2),
        ([1, 2], W1, 3, 3),
        ([1, 1, 2], W1, 4, 1),
        ([1, 1, 2], W1, 4, 2),
        ([1, 1, 2], W1, 4, 3),
        ([1, 1, 2], W1, 4, 4),
        ([0, 1, 2], W1, 2, 1),
        ([0, 1, 2], W1, 2, 3),
        ([0, 1, 2], W1, 2, 6),
        ([0, 1, 2], W1, 2, 7),
        ([0, 1, 2], W1, 3, 1),
        ([0, 1, 2], W1, 3, 4),
        ([3, 3, 3], W1, 6, 2),
        ([3, 3, 3], W1, 6, 3),
        ([3, 3, 3], W1, 6, 4),
        ([9], [0, 0, 0, 0, 0, 0, 0, 0, 0, 5], 0, 1),
        ([9], [0, 0, 0, 0, 0, 0, 0, 0, 0, 5], 4, 1),
        ([9], [0, 0, 0, 0, 0, 0, 0, 0, 0, 5], 5, 1),
        ([1, 2, 3, 4], W1, 10, 5),
        ([1, 2, 3, 4], W1, 10, 6),
        ([1, 2, 3, 4], W1, 10, 11),
        ([1, 2, 3, 4], W1, 10, 100),
        ([5, 5, 6], W1, 2, 1),
        ([5, 5, 6], W1, 2, 3),
        ([5, 5, 6], W1, 2, 5),
        ([5, 5, 6], W1, 2, 6),
        ([0, 0, 0], W1, 10, 1),
        ([1], W1, 1, 1),
        ([1], W1, 1, 2),
    ]

def gen_large(rng):
    W1 = [1] * 10
    return [
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 0, 1, 2], W1, 30, 1),
        ([2, 3, 4, 5, 6, 7, 8, 9, 0, 1, 2, 3], W1, 30, 1),
        ([1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6], W1, 30, 1),
    ]
