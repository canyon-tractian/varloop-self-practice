import random

SPEC = r'''
weighted_sliding_median_batch(initial, ops, queries, window)

You are given a list of weighted items and a sequence of operations.
initial is a list of [value, weight] pairs. value is an integer and weight is a positive integer.
ops is a list of operations applied in order:
  ["append", value, weight] appends [value, weight] to the right end of the current list;
  ["pop"] removes the rightmost item, or does nothing if the list is empty.
queries is a list of integers k.
window is a positive integer.

After all operations are applied, let tail be the last `window` items of the current list, or an empty list if fewer than `window` items remain.
For each query k, compute the weighted kth order statistic of tail:
  sort the items by value;
  accumulate weights in increasing value order;
  return the smallest value v such that the cumulative weight of all items with value <= v is at least k.
If k is not a positive integer, or k is greater than the total weight of tail, return None.
Otherwise return that value.

Return a list containing one answer per query, in query order.

Limits: len(initial) <= 60000, len(ops) <= 60000, len(queries) <= 60000,
window <= 5000, abs(value) <= 10^9, 1 <= weight <= 1000.
A correct solution must handle the largest inputs in about a second.

Worked example:
initial = [[1, 1], [2, 1], [3, 1]]
ops = [["append", 4, 2], ["pop"]]
queries = [2, 4]
window = 2
After ops, the list is [[1, 1], [2, 1], [3, 1]].
tail = [[2, 1], [3, 1]], total weight = 2.
For k = 2, cumulative weight reaches 2 at value 3, so the answer is 3.
For k = 4, k exceeds the total weight, so the answer is None.
Return [3, None].
'''

ENTRY = "weighted_sliding_median_batch"


def brute(initial, ops, queries, window):
    seq = [list(item) for item in initial]
    for op in ops:
        if op[0] == "append":
            seq.append([op[1], op[2]])
        elif op[0] == "pop":
            if seq:
                seq.pop()
    tail = seq[-window:] if len(seq) >= window else []
    total = sum(weight for _, weight in tail)
    answers = []
    for k in queries:
        if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > total:
            answers.append(None)
            continue
        cumulative = 0
        found = None
        for value, weight in sorted(tail, key=lambda item: item[0]):
            cumulative += weight
            if cumulative >= k:
                found = value
                break
        answers.append(found)
    return answers


def gen_small(rng):
    cases = [
        ([], [], [1], 1),
        ([[7, 2]], [], [1, 2, 3], 1),
        ([[1, 1], [1, 1], [2, 1]], [], [1, 2, 3], 3),
        ([[5, 1]], [["append", 5, 1], ["pop"]], [1, 2], 2),
        ([[1, 5], [2, 1], [3, 1]], [], [6, 7], 3),
        ([[1, 1], [2, 1], [3, 1], [4, 1]], [], [2, 3], 2),
        ([[1, 2], [2, 2], [3, 2]], [], [1, 2, 3, 4, 5, 6], 3),
        ([[10, 1], [20, 1], [30, 1]], [["append", 40, 1], ["pop"], ["pop"]], [1, 2, 3], 2),
        ([[1, 1], [2, 1]], [["append", 3, 1], ["append", 4, 1]], [1, 2, 3, 4], 3),
        ([[1, 1], [2, 1], [3, 1]], [["pop"], ["pop"], ["pop"]], [1], 1),
        ([[1, 1], [2, 1], [3, 1]], [["pop"]], [1, 2], 2),
        ([[1, 1], [2, 1], [3, 1], [4, 1]], [], [1, 2, 3, 4, 5], 4),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 6)
        initial = [[rng.randint(-3, 3), rng.randint(1, 3)] for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 6)):
            if rng.random() < 0.55:
                ops.append(["append", rng.randint(-3, 3), rng.randint(1, 3)])
            else:
                ops.append(["pop"])
        queries = [rng.randint(1, 12) for _ in range(rng.randint(1, 5))]
        window = rng.randint(1, 5)
        cases.append((initial, ops, queries, window))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 60000
        window = 5000
        initial = [[rng.randint(-1000, 1000), rng.randint(1, 5)] for _ in range(n)]
        ops = []
        for _ in range(60000):
            if rng.random() < 0.5:
                ops.append(["append", rng.randint(-1000, 1000), rng.randint(1, 5)])
            else:
                ops.append(["pop"])
        queries = [rng.randint(1, 30000) for _ in range(60000)]
        cases.append((initial, ops, queries, window))
    return cases
