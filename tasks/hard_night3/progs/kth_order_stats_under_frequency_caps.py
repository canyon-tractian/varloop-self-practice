import random

SPEC = '''
kth_order_stats_under_frequency_caps(operations, caps) -> list

You are given a multiset of integers and a hard per-value frequency cap.

- operations is a list of operations. Each operation is a list:
  ["insert", v], ["delete", v], or ["query", k].
- caps is a dict mapping integer values to positive integer caps. Every value that appears in operations appears in caps.
- Initially the multiset is empty.
- insert v adds one occurrence of v only if the current number of occurrences of v is already below caps[v]; otherwise it does nothing.
- delete v removes one occurrence of v if one exists; otherwise it does nothing.
- query k returns the kth smallest element of the current multiset, using 1-based indexing. If k < 1 or k is larger than the current multiset size, it returns None.
- The function returns a list containing the answers to all query operations, in the order they appear.

Limits: len(operations) <= 150000, len(caps) <= 1500, cap values are positive integers, values are integers in [-10^9, 10^9], and k is a positive integer. The current multiset size is at most 150000. A correct solution must handle the largest cases in about one second.

Worked example:
caps = {5: 2, 10: 1, 20: 1}
operations = [
    ["insert", 5], ["insert", 5], ["insert", 5],
    ["insert", 10], ["insert", 20],
    ["query", 1], ["query", 2], ["query", 3], ["query", 4], ["query", 5],
    ["delete", 5],
    ["query", 2], ["query", 4]
]
Return [5, 5, 10, 20, None, 10, None].
'''

ENTRY = "kth_order_stats_under_frequency_caps"


def brute(operations, caps):
    freq = {}
    answers = []
    for op in operations:
        kind = op[0]
        if kind == "insert":
            v = op[1]
            if freq.get(v, 0) < caps.get(v, 0):
                freq[v] = freq.get(v, 0) + 1
        elif kind == "delete":
            v = op[1]
            if freq.get(v, 0) > 0:
                freq[v] -= 1
                if freq[v] == 0:
                    del freq[v]
        elif kind == "query":
            k = op[1]
            arr = []
            for v, c in freq.items():
                arr.extend([v] * c)
            arr.sort()
            if k < 1 or k > len(arr):
                answers.append(None)
            else:
                answers.append(arr[k - 1])
        else:
            raise ValueError("unknown operation")
    return answers


def gen_small(rng):
    tuples = [
        ([], {}),
        ([["insert", 7], ["query", 1]], {7: 1}),
        ([["insert", 5], ["insert", 5], ["query", 1], ["query", 2]], {5: 1}),
        ([["insert", 5], ["insert", 5], ["query", 1], ["query", 2], ["query", 3]], {5: 2}),
        ([["insert", 5], ["insert", 5], ["insert", 5], ["query", 3]], {5: 2}),
        ([["delete", 9], ["query", 1]], {9: 1}),
        ([["insert", -3], ["insert", -3], ["insert", 4], ["query", 1], ["query", 2], ["query", 3]], {-3: 2, 4: 1}),
        ([["insert", 10], ["insert", 10], ["delete", 10], ["query", 1], ["query", 2]], {10: 2}),
        ([["insert", 1], ["insert", 2], ["insert", 3], ["query", 2]], {1: 1, 2: 1, 3: 1}),
        ([["insert", 100], ["insert", -100], ["query", 1], ["query", 2]], {100: 1, -100: 1}),
        ([["insert", 5], ["insert", 5], ["insert", 5], ["insert", 5], ["query", 4]], {5: 4}),
        ([["insert", 1], ["insert", 1], ["insert", 1], ["insert", 1], ["insert", 1], ["query", 5], ["query", 6]], {1: 5}),
        ([["insert", 2], ["insert", 2], ["insert", 3], ["insert", 3], ["query", 2], ["query", 3]], {2: 2, 3: 2}),
        ([["insert", 8], ["delete", 8], ["insert", 8], ["query", 1]], {8: 1}),
        ([["insert", 4], ["insert", 4], ["delete", 4], ["delete", 4], ["query", 1], ["query", 2]], {4: 2}),
        ([["insert", 6], ["query", 5]], {6: 1}),
        ([["insert", 6], ["insert", 6], ["query", 1], ["query", 2], ["query", 3]], {6: 2}),
        ([["insert", -50], ["insert", 50], ["insert", 0], ["query", 1], ["query", 2], ["query", 3]], {-50: 1, 50: 1, 0: 1}),
        ([["insert", 3], ["insert", 3], ["insert", 3], ["insert", 3], ["insert", 3], ["insert", 3], ["query", 6]], {3: 6}),
        ([["insert", 7], ["insert", 7], ["insert", 7], ["insert", 7], ["insert", 7], ["insert", 7], ["insert", 7], ["query", 7], ["query", 8]], {7: 7}),
    ]
    for _ in range(10):
        n_vals = rng.randint(1, 4)
        values = list(range(1, n_vals + 1))
        caps = {v: rng.randint(1, 3) for v in values}
        ops = []
        for _ in range(rng.randint(1, 12)):
            r = rng.random()
            if r < 0.55:
                ops.append(["insert", rng.choice(values)])
            elif r < 0.80:
                ops.append(["delete", rng.choice(values)])
            else:
                ops.append(["query", rng.randint(1, 6)])
        tuples.append((ops, caps))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n_values = 1500
        caps = {v: rng.randint(80, 120) for v in range(1, n_values + 1)}
        ops = []
        for _ in range(150000):
            r = rng.random()
            if r < 0.70:
                ops.append(["insert", rng.randint(1, n_values)])
            elif r < 0.90:
                ops.append(["delete", rng.randint(1, n_values)])
            else:
                ops.append(["query", rng.randint(1, 1200)])
        tuples.append((ops, caps))
    return tuples
