import random

SPEC = '''
offline_rank_select_xor_batch(keys, xor, queries)

Given a list `keys` of n nonnegative integers, a nonnegative integer `xor`, and a list `queries` of `(op, value)` tuples, compute answers for offline rank-select queries over xor-mapped keys.

Definitions:
- The mapped multiset is [k XOR xor for k in keys].
- For op "rank", return the number of mapped values <= value.
- For op "select", return the value-th smallest mapped value, using 1-based indexing. If value < 1 or value > n, return -1.
- Return a list of integers in the same order as queries.

Rules:
- keys may be empty.
- Keys may contain duplicates.
- Queries may be empty.
- op is either "rank" or "select".
- All keys, xor, rank values, and select values are plain Python integers.
- Do not print anything; return only the list.

Input size limits:
- 0 <= n <= 200000.
- 0 <= len(queries) <= 200000.
- keys, xor, and rank values are nonnegative integers below 2^31.
- select values are integers.
- The solution must handle the largest sizes in about a second.

Worked example:
keys = [1, 2, 3]
xor = 1
queries = [("rank", 2), ("select", 2), ("select", 4)]

Mapped values are [0, 3, 2], sorted as [0, 2, 3].
rank(2) = 2 because 0 and 2 are <= 2.
select(2) = 2.
select(4) = -1 because there are only 3 mapped values.

Return: [2, 2, -1]
'''

ENTRY = "offline_rank_select_xor_batch"


def brute(keys, xor, queries):
    answers = []
    for op, value in queries:
        mapped = [k ^ xor for k in keys]
        mapped.sort()
        if op == "rank":
            answers.append(sum(1 for x in mapped if x <= value))
        elif op == "select":
            if 1 <= value <= len(mapped):
                answers.append(mapped[value - 1])
            else:
                answers.append(-1)
        else:
            raise ValueError("unknown op")
    return answers


def gen_small(rng):
    cases = [
        ([], 0, [("rank", 0), ("select", 1), ("select", 0)]),
        ([5], 7, [("rank", 2), ("select", 1), ("select", 2)]),
        ([9, 9, 9], 3, [("rank", 12), ("select", 1), ("select", 3), ("select", 4)]),
        ([0, 2**31 - 1], 2**31 - 1, [("rank", 2**31 - 1), ("select", 1), ("select", 2)]),
        ([10, 20, 30], 5, [("rank", 25), ("select", 2), ("select", 3)]),
        ([1, 2, 3], 1, [("rank", 2), ("select", 2), ("select", 4)]),
        ([100, 200], 0, [("rank", 150), ("select", 1), ("select", 2)]),
        ([7, 7, 8], 15, [("rank", 8), ("select", 2), ("select", 3)]),
    ]
    while len(cases) < 28:
        n = rng.randint(0, 7)
        keys = [rng.randint(0, 12) for _ in range(n)]
        xor = rng.randint(0, 12)
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            op = rng.choice(["rank", "select"])
            if op == "rank":
                value = rng.randint(0, 20)
            else:
                value = rng.randint(0, n + 1)
            queries.append((op, value))
        cases.append((keys, xor, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        keys = [rng.randint(0, 10**9) for _ in range(n)]
        xor = rng.randint(0, 10**9)
        q = 200000
        queries = []
        for i in range(q):
            if i % 2 == 0:
                queries.append(("rank", rng.randint(0, 10**9)))
            else:
                queries.append(("select", rng.randint(1, n + 1)))
        cases.append((keys, xor, queries))
    return cases
