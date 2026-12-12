import collections
from collections import Counter

SPEC = r'''
offline_weighted_quantile_window_batch(ops, queries)

The current multiset of weighted values is the window.

ops is a list of tuples:
  ("add", value, weight): add weight units of value to the window.
  ("remove", value, weight): remove weight units of value from the window.

queries is a list of tuples (num, den), where num and den are positive integers and 1 <= num <= den.

Return a list with one integer per query, in query order. For a query (num, den), let W be the total weight in the current window and let cum(v) be the sum of weights of all values u <= v. The answer is the smallest value v present in the window such that:

  den * cum(v) >= num * W

Ties are handled by returning the smallest qualifying value. Values are integers. Weights are positive integers. Removes are always valid. Queries are only asked when the window is nonempty.

Input limits:
  len(ops) <= 120000
  len(queries) <= 25000
  0 <= value <= 1000000
  1 <= weight <= 1000000
  1 <= num <= den <= 1000000000
  total weight may exceed 64 bits

The solution must handle the largest allowed inputs in about one second.

Worked example:
  ops = [("add", 10, 2), ("add", 20, 3), ("add", 30, 1)]
  queries = [(1, 2), (3, 3)]
  W = 6
  For (1, 2), the threshold is 3; cum(10) = 2 and cum(20) = 5, so the answer is 20.
  For (3, 3), the threshold is 6; cum(30) = 6, so the answer is 30.
  Return [20, 30].
'''

ENTRY = "offline_weighted_quantile_window_batch"

def brute(ops, queries):
    counts = Counter()
    for op in ops:
        kind = op[0]
        if kind == "add":
            counts[op[1]] += op[2]
        elif kind == "remove":
            counts[op[1]] -= op[2]
        else:
            raise ValueError("unknown op")
    items = [(v, w) for v, w in counts.items() if w > 0]
    items.sort(key=lambda item: item[0])
    total = sum(w for _, w in items)
    answers = []
    for num, den in queries:
        cum = 0
        chosen = None
        for v, w in items:
            cum += w
            if den * cum >= num * total:
                chosen = v
                break
        answers.append(chosen)
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([("add", 7, 5)], [(1, 1)]),
        ([("add", 7, 5)], [(1, 2)]),
        ([("add", 7, 5)], [(1, 3)]),
        ([("add", 0, 1), ("add", 10**9, 1)], [(1, 2)]),
        ([("add", 5, 3), ("add", 10, 1)], [(1, 4)]),
        ([("add", 5, 3), ("add", 10, 1)], [(2, 4)]),
        ([("add", 5, 3), ("add", 10, 1)], [(3, 4)]),
        ([("add", 5, 3), ("add", 10, 1)], [(4, 4)]),
        ([("add", 5, 2), ("remove", 5, 1)], [(1, 1)]),
        ([("add", 5, 1), ("add", 5, 2), ("remove", 5, 1)], [(1, 2)]),
        ([("add", 1, 1), ("add", 2, 1), ("add", 3, 1)], [(1, 3)]),
        ([("add", 1, 1), ("add", 2, 1), ("add", 3, 1)], [(2, 3)]),
        ([("add", 1, 1), ("add", 2, 1), ("add", 3, 1)], [(3, 3)]),
        ([("add", 10**9, 10**6), ("add", 0, 1)], [(1, 10**6 + 1)]),
        ([("add", 0, 1), ("add", 10**9, 10**6)], [(10**6, 10**6 + 1)]),
        ([("add", 42, 7)], [(3, 7)]),
        ([("add", 1, 5), ("add", 2, 5)], [(5, 10)]),
        ([("add", 1, 5), ("add", 2, 5)], [(6, 10)]),
        ([("add", 3, 4), ("add", 9, 6)], [(1, 2)]),
        ([("add", 3, 4), ("add", 9, 6)], [(4, 10)]),
        ([("add", 3, 4), ("add", 9, 6)], [(5, 10)]),
        ([("add", 8, 1), ("add", 8, 2), ("remove", 8, 1)], [(1, 2)]),
        ([("add", 1, 2), ("add", 2, 2), ("add", 3, 2)], [(2, 3)]),
    ]
    while len(cases) < 30:
        ops = []
        counts = Counter()
        for _ in range(rng.randint(0, 8)):
            if not counts or rng.random() < 0.7:
                v = rng.randint(0, 5)
                w = rng.randint(1, 3)
                ops.append(("add", v, w))
                counts[v] += w
            else:
                v = rng.choice([x for x, c in counts.items() if c > 0])
                w = rng.randint(1, counts[v])
                ops.append(("remove", v, w))
                counts[v] -= w
        total = sum(counts.values())
        if total == 0:
            queries = []
        else:
            queries = []
            for _ in range(rng.randint(0, 3)):
                d = rng.choice([2, 3, 4])
                queries.append((rng.randint(1, d), d))
        cases.append((ops, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        ops = []
        counts = Counter()
        active = []
        index = {}
        for _ in range(80_000):
            v = rng.randint(0, 200_000)
            w = rng.randint(1, 1_000)
            ops.append(("add", v, w))
            if counts[v] == 0:
                index[v] = len(active)
                active.append(v)
            counts[v] += w
        for _ in range(40_000):
            v = rng.choice(active)
            w = rng.randint(1, min(counts[v], 1_000))
            ops.append(("remove", v, w))
            counts[v] -= w
            if counts[v] == 0:
                i = index.pop(v)
                last = active.pop()
                if i != len(active):
                    active[i] = last
                    index[last] = i
        queries = []
        for _ in range(25_000):
            d = rng.choice([2, 3, 4, 5, 10, 100])
            queries.append((rng.randint(1, d), d))
        cases.append((ops, queries))
    return cases
