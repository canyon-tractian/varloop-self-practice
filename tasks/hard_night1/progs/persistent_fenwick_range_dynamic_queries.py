import random

SPEC = '''
persistent_fenwick_range_dynamic_queries(n, ops)

You are given n positions numbered 1..n and a sequence of operations. Initially every position has value 0. Each operation is a list of length 3:
- ["add", i, delta]: add delta to position i. i is an integer from 1 to n; delta is a nonzero integer.
- ["count", i, x]: count how many positions j with 1 <= j <= i have current value A[j] <= x. i is an integer from 0 to n; x is an integer.

Return a list of integers, one for each "count" operation in the order they appear. Ties are included: A[j] == x counts.

Constraints: 0 <= n <= 40000; len(ops) <= 40000; at most 20000 operations are "count"; 1 <= i <= n for "add"; 0 <= i <= n for "count"; delta and x are integers in [-10^9, 10^9]; all intermediate A[j] remain within [-10^9, 10^9]. The solution must handle the largest sizes in about a second.

Worked example:
n = 3
ops = [["add", 1, 5], ["add", 2, 3], ["add", 3, 7], ["count", 2, 4], ["add", 2, 2], ["count", 3, 5]]
After the first three adds A = [_, 5, 3, 7]. The count at i=2, x=4 sees A[1]=5 and A[2]=3, so returns 1. The add makes A[2]=5. The count at i=3, x=5 sees A[1]=5, A[2]=5, A[3]=7, so returns 2. Return [1, 2].
'''

ENTRY = "persistent_fenwick_range_dynamic_queries"

def brute(n, ops):
    A = [0] * (n + 1)
    answers = []
    for op in ops:
        if op[0] == "add":
            _, i, delta = op
            A[i] += delta
        elif op[0] == "count":
            _, i, x = op
            answers.append(sum(1 for j in range(1, i + 1) if A[j] <= x))
        else:
            raise ValueError("unknown operation")
    return answers

def gen_small(rng):
    cases = [
        (0, []),
        (0, [["count", 0, 0]]),
        (1, []),
        (1, [["count", 1, 0]]),
        (1, [["add", 1, 5], ["count", 1, 4], ["count", 1, 5], ["count", 1, 6]]),
        (2, [["add", 1, 3], ["add", 2, 3], ["count", 2, 3]]),
        (2, [["add", 1, -5], ["add", 2, 5], ["count", 2, 0]]),
        (3, [["add", 1, 5], ["add", 2, 3], ["add", 3, 7], ["count", 2, 4], ["add", 2, 2], ["count", 3, 5]]),
        (3, [["add", 1, 10], ["add", 2, 10], ["add", 3, 10], ["count", 3, 9], ["count", 3, 10], ["count", 3, 11]]),
        (4, [["add", 1, 1], ["add", 2, 2], ["add", 3, 3], ["add", 4, 4], ["count", 4, 2], ["count", 4, 4]]),
        (5, [["add", 1, -100], ["add", 2, -100], ["add", 3, 100], ["add", 4, 100], ["add", 5, 0], ["count", 5, -100], ["count", 5, 0], ["count", 5, 100]]),
        (2, [["add", 1, 7], ["add", 1, -3], ["count", 1, 4], ["count", 1, 3]]),
        (3, [["add", 1, 1], ["add", 2, 2], ["add", 3, 3], ["add", 2, -2], ["count", 3, 0]]),
        (2, [["count", 0, 100], ["add", 1, 1], ["count", 0, 100], ["count", 1, 1]]),
        (6, [["add", i, (i % 3) + 1] for i in range(1, 7)] + [["count", 6, 0], ["count", 6, 1]]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        ops = []
        for _ in range(rng.randint(0, 8)):
            if n == 0 or rng.random() < 0.55:
                i = rng.randint(1, n)
                delta = rng.choice([-2, -1, 1, 2, 5])
                ops.append(["add", i, delta])
            else:
                i = rng.randint(0, n)
                x = rng.choice([-3, -1, 0, 1, 3, 5])
                ops.append(["count", i, x])
        cases.append((n, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 40000
        ops = []
        for _ in range(20000):
            i = rng.randint(1, n)
            delta = rng.randint(-50, 50)
            if delta == 0:
                delta = 1
            ops.append(["add", i, delta])
        for _ in range(20000):
            x = rng.randint(-100, 100)
            ops.append(["count", n, x])
        cases.append((n, ops))
    return cases
