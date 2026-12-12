import random
import math
from collections import deque

SPEC = '''
rolling_xor_quantile_under_window_evict(ops, window)

ops is a list of tuples. Each tuple is exactly one of:
  ('insert', x)   -- insert integer x into the stream
  ('quantile', p) -- query the p-th percentile of the current window
  ('distinct',)   -- query the number of distinct values in the current window

Maintain a sliding window containing at most `window` most recent inserted values.
If inserting would make the window larger than `window`, evict the oldest value.
Do not evict on query operations.

Return a list of answers, in the order the query operations appear.

Quantile rule: let the current window values sorted ascending be v[0..n-1].
For integer p in [0, 100], compute rank = ceil(p * n / 100), then clamp rank to [1, n].
Return v[rank - 1]. Thus p=0 returns the minimum and p=100 returns the maximum.
Distinct rule: return the number of distinct values currently in the window.

Input limits: window is an integer >= 1; len(ops) <= 200000; x is an integer in [0, 1000000]; p is an integer in [0, 100]. The solution must handle the largest allowed inputs in about one second.

Worked example:
ops = [('insert', 5), ('insert', 1), ('insert', 5), ('distinct',), ('quantile', 50), ('quantile', 100)]
window = 2
After inserts, the window is [1, 5].
Answers: distinct -> 2, quantile 50 -> 1, quantile 100 -> 5.
Return [2, 1, 5].
'''

ENTRY = "rolling_xor_quantile_under_window_evict"


def brute(ops, window):
    window_values = deque()
    answers = []
    for op in ops:
        if op[0] == 'insert':
            window_values.append(op[1])
            while len(window_values) > window:
                window_values.popleft()
        elif op[0] == 'quantile':
            p = op[1]
            values = sorted(window_values)
            n = len(values)
            rank = math.ceil(p * n / 100)
            rank = max(1, min(n, rank))
            answers.append(values[rank - 1])
        elif op[0] == 'distinct':
            answers.append(len(set(window_values)))
        else:
            raise ValueError("unknown op")
    return answers


def gen_small(rng):
    cases = [
        ([], 3),
        ([('insert', 7), ('distinct',)], 5),
        ([('insert', 7), ('quantile', 50)], 5),
        ([('insert', 1), ('insert', 2), ('insert', 3), ('quantile', 50)], 3),
        ([('insert', 5), ('insert', 5), ('insert', 5), ('distinct',), ('quantile', 100)], 3),
        ([('insert', 1), ('insert', 2), ('insert', 3), ('distinct',), ('quantile', 0), ('quantile', 100)], 2),
        ([('insert', 9), ('quantile', 0), ('quantile', 100)], 1),
        ([('insert', 4), ('insert', 4), ('insert', 4), ('quantile', 25), ('quantile', 75)], 3),
        ([('insert', 2), ('insert', 8), ('insert', 5), ('quantile', 50)], 3),
        ([('insert', 10), ('insert', 20), ('insert', 30), ('insert', 40), ('distinct',)], 2),
        ([('insert', 0), ('insert', 0), ('distinct',)], 2),
        ([('insert', 1000000), ('insert', 0), ('quantile', 50)], 2),
        ([('insert', 3), ('insert', 1), ('insert', 2), ('quantile', 33), ('quantile', 67)], 3),
        ([('insert', 6), ('insert', 6), ('insert', 1), ('quantile', 100), ('distinct',)], 3),
        ([('insert', 8), ('insert', 1), ('insert', 7), ('insert', 2), ('quantile', 50)], 2),
        ([('insert', 5), ('insert', 5), ('insert', 5), ('insert', 5), ('quantile', 0), ('quantile', 100)], 4),
        ([('insert', 1), ('insert', 2), ('insert', 3), ('insert', 4), ('insert', 5), ('distinct',)], 5),
        ([('insert', 9), ('insert', 8), ('insert', 7), ('insert', 6), ('insert', 5), ('quantile', 50)], 5),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 12)
        w = rng.randint(1, 4)
        ops = []
        for _ in range(n):
            r = rng.random()
            if r < 0.65:
                ops.append(('insert', rng.randint(0, 9)))
            elif r < 0.9:
                ops.append(('quantile', rng.choice([0, 25, 50, 75, 100])))
            else:
                ops.append(('distinct',))
        cases.append((ops, w))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        w = 50000
        ops = []
        for _ in range(n):
            r = rng.random()
            if r < 0.70:
                ops.append(('insert', rng.randint(0, 1000000)))
            elif r < 0.90:
                ops.append(('quantile', rng.choice([0, 25, 50, 75, 100])))
            else:
                ops.append(('distinct',))
        cases.append((ops, w))
    return cases
