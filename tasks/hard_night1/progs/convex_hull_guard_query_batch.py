import random
import math
import itertools
import collections
import string
import re
import fractions
import functools
import heapq
import bisect

SPEC = '''
convex_hull_guard_query_batch(operations)

You are given a batch of operations. Every line is of the form

    y = m * x - m * m

where m is an integer slope. The slopes of all added lines are distinct.

The operations list contains only two operation forms:

    ("add", m)
    ("query", x, y)

All ("add", m) operations appear before all ("query", x, y) operations.

For a query (x, y), compute the value of each added line at x:

    value(m, x) = m * x - m * m

Return the smallest slope m whose line value at x is at least y. If no added line satisfies that condition, return None.

Return a list containing one answer per query, in query order. Each answer is either an integer slope or None.

Input size limits:

- 0 <= number of add operations <= 60000
- 0 <= number of query operations <= 60000
- -1000000000 <= m <= 1000000000
- -1000000 <= x <= 1000000
- -1000000000000 <= y <= 1000000000000
- All m values are distinct.

The solution must handle the largest sizes in about a second.

Worked example:

operations = [
    ("add", -3),
    ("add", -1),
    ("add", 2),
    ("query", 4, -6),
    ("query", 4, 5),
    ("query", 4, -10),
]

At x = 4:

- m = -3 gives value -21
- m = -1 gives value -5
- m = 2 gives value 4

Answers:

- query (4, -6): smallest m with value >= -6 is -1
- query (4, 5): no line reaches 5, so None
- query (4, -10): smallest m with value >= -10 is -1

Return: [-1, None, -1]
'''

ENTRY = "convex_hull_guard_query_batch"

def brute(operations):
    lines = []
    answers = []
    for op in operations:
        if op[0] == "add":
            lines.append(op[1])
        elif op[0] == "query":
            x = op[1]
            y = op[2]
            best = None
            for m in lines:
                if m * x - m * m >= y:
                    if best is None or m < best:
                        best = m
            answers.append(best)
    return answers

def gen_small(rng):
    cases = [
        [],
        [("add", 0)],
        [("add", 0), ("query", 0, 0)],
        [("add", 5), ("query", 0, -25)],
        [("add", 5), ("query", 0, -24)],
        [("add", -7), ("query", -3, -28)],
        [("add", -7), ("query", -3, -27)],
        [("add", 3), ("query", 0, -9)],
        [("add", 3), ("query", 0, -8)],
        [("add", 2), ("query", -4, -12)],
        [("add", 2), ("query", -4, -11)],
        [("add", -2), ("add", 1), ("query", 1, -6)],
        [("add", -2), ("add", 1), ("query", 1, 0)],
        [("add", -3), ("add", -1), ("add", 2), ("query", 4, -6), ("query", 4, 5), ("query", 4, -10)],
        [("add", -3), ("add", -1), ("add", 2), ("query", 4, -5)],
        [("add", -3), ("add", -1), ("add", 2), ("query", 4, 4)],
        [("add", -3), ("add", -1), ("add", 2), ("query", 4, 5)],
        [("add", 1), ("add", 2), ("query", 1, 0)],
        [("add", 1), ("add", 2), ("query", 1, -2)],
        [("add", -1), ("add", 1), ("query", 0, -1)],
        [("add", -1), ("add", 1), ("query", 0, -2)],
        [("add", -4), ("add", 0), ("add", 4), ("query", 2, -4)],
    ]
    for _ in range(10):
        k = rng.randint(0, 5)
        ms = rng.sample(range(-5, 6), k)
        x = rng.randint(-3, 3)
        y = rng.randint(-30, 30)
        ops = [("add", m) for m in ms]
        ops.append(("query", x, y))
        cases.append(ops)
    return [(ops,) for ops in cases]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 60000
        q = 60000
        ms = rng.sample(range(-1000000000, 1000000001), n)
        ops = [("add", m) for m in ms]
        for _ in range(q):
            x = rng.randint(-1000000, 1000000)
            y = rng.randint(-1000000000000, 1000000000000)
            ops.append(("query", x, y))
        cases.append((ops,))
    return cases
