import random
import collections

SPEC = '''
beats_squared_one_query_min_absolute_deviation(n, a, ops)

Maintain an integer array under range increments and answer range mode queries.

Inputs:
- n: nonnegative integer length of a.
- a: list of n integers, each between -1000000000 and 1000000000 inclusive.
- ops: list of m operation lists, where 0 <= m <= 20000. Each operation is either
  ["inc", l, r, delta] or ["query", l, r], where 0 <= l <= r < n and delta is an integer
  between -1000000000 and 1000000000 inclusive.

Operations are applied in order to a copy of a. "inc" adds delta to every index l through r inclusive.
"query" does not modify the array.

For each query, let b be the current subarray a[l:r+1]. Sort b ascending as s. Define med = s[(len(s) - 1) // 2],
the lower median, so med is always an integer. Define mode as the value occurring most often in b; if several
values have the maximum frequency, choose the smallest such value. Return (mode - med) ** 2.

Return a list of integers, one value per query operation, in the order the query operations appear.
The function must not modify the input lists.

Limits: n <= 20000, m <= 20000, and all values and deltas are within the stated bounds.
The solution must handle the largest sizes in about a second.

Worked example:
n = 5
a = [1, 1, 2, 3, 4]
ops = [["inc", 0, 1, 10], ["query", 0, 4]]

After the increment, the array is [11, 11, 2, 3, 4].
For the query, sorted b is [2, 3, 4, 11, 11], so med = s[2] = 4 and mode = 11.
The function returns [(11 - 4) ** 2] = [49].
'''

ENTRY = "beats_squared_one_query_min_absolute_deviation"


def brute(n, a, ops):
    arr = list(a)
    out = []
    for op in ops:
        if op[0] == "inc":
            _, l, r, delta = op
            for i in range(l, r + 1):
                arr[i] += delta
        elif op[0] == "query":
            _, l, r = op
            b = arr[l:r + 1]
            s = sorted(b)
            med = s[(len(s) - 1) // 2]
            counts = collections.Counter(b)
            max_freq = max(counts.values())
            mode = min(value for value, freq in counts.items() if freq == max_freq)
            out.append((mode - med) ** 2)
        else:
            raise ValueError("unknown operation")
    return out


def gen_small(rng):
    manual = [
        (0, [], []),
        (1, [5], []),
        (1, [5], [["query", 0, 0]]),
        (2, [1, 2], [["query", 0, 1]]),
        (2, [7, 7], [["query", 0, 1]]),
        (3, [1, 2, 3], [["query", 0, 2]]),
        (3, [2, 2, 1], [["query", 0, 2]]),
        (4, [1, 2, 2, 4], [["query", 0, 3]]),
        (5, [1, 1, 2, 3, 4], [["query", 0, 4]]),
        (5, [1, 1, 2, 3, 4], [["inc", 0, 1, 10], ["query", 0, 4]]),
        (4, [5, 5, 5, 9], [["query", 0, 3]]),
        (6, [1, 2, 3, 4, 5, 6], [["query", 0, 5]]),
        (5, [9, 9, 9, 9, 1], [["query", 0, 4]]),
        (5, [1, 2, 2, 3, 3], [["query", 0, 4]]),
        (5, [1, 2, 2, 3, 3], [["query", 0, 4], ["query", 0, 2]]),
        (3, [-5, -5, 10], [["query", 0, 2]]),
        (3, [-5, 10, 10], [["query", 0, 2]]),
        (4, [0, 0, 0, 0], [["query", 0, 3]]),
        (4, [3, 3, 1, 1], [["query", 0, 3]]),
        (6, [1, 1, 2, 2, 3, 3], [["query", 0, 5]]),
        (2, [1000000000, -1000000000], [["query", 0, 1]]),
        (2, [1000000000, 1000000000], [["query", 0, 1]]),
        (5, [0, 0, 0, 0, 0], [["inc", 0, 4, -1000000000], ["query", 0, 4]]),
        (5, [0, 0, 0, 0, 0], [["inc", 0, 4, 1000000000], ["query", 0, 4]]),
        (7, [1, 2, 3, 4, 5, 6, 7], [["inc", 1, 5, 100], ["query", 0, 6]]),
    ]
    tuples = list(manual)
    for _ in range(10):
        n = rng.randint(0, 6)
        a = [rng.randint(-20, 20) for _ in range(n)]
        ops = []
        if n:
            for _ in range(rng.randint(0, 6)):
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                if rng.random() < 0.5:
                    ops.append(["inc", l, r, rng.randint(-50, 50)])
                else:
                    ops.append(["query", l, r])
        tuples.append((n, a, ops))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 20000
        a = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        ops = []
        for _ in range(20000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if rng.random() < 0.55:
                ops.append(["inc", l, r, rng.randint(-1000000000, 1000000000)])
            else:
                ops.append(["query", l, r])
        ops[-1] = ["query", 0, n - 1]
        tuples.append((n, a, ops))
    return tuples
