import random

SPEC = '''
window_quantile_xor_rank_batch(initial, operations, queries)

You are given a dynamic multiset of nonnegative integers.

- initial: list of ints, length n.
- operations: list of m tuples, each either ("insert", x) or ("delete", x).
  Apply them in order. "insert" adds x to the multiset. "delete" removes one
  occurrence of x if present; otherwise it is a no-op.
- queries: list of q tuples, each either ("rank", k) or ("xor_quantile", k).
  Answer them after all operations, in order.

Definitions after all operations, with current multiset S:
- ("rank", k): return the kth smallest element of S, 1-based.
- ("xor_quantile", k): let total = xor of all elements of S. Let v be the kth
  smallest element of S. Return v xor total.

If k is not a positive integer or k > len(S), return None for that query.
Otherwise return the requested value.

Return a list of answers, one per query, in query order.

Limits: n, m, q <= 200000. Values are ints in [0, 10^9]. The solution must
handle the largest sizes in about a second.

Worked example:
initial = [5, 1, 9, 3]
operations = [("insert", 7), ("delete", 1)]
queries = [("rank", 2), ("xor_quantile", 3)]

After operations S = {3, 5, 7, 9}. Sorted S = [3, 5, 7, 9].
rank k=2 returns 5.
total = 5 xor 9 xor 3 xor 7 = 8.
kth smallest for k=3 is 7, so xor_quantile returns 7 xor 8 = 15.
Return [5, 15].
'''

ENTRY = "window_quantile_xor_rank_batch"


def brute(initial, operations, queries):
    from collections import Counter
    s = Counter(initial)
    for op in operations:
        kind = op[0]
        x = op[1]
        if kind == "insert":
            s[x] += 1
        elif kind == "delete":
            if s.get(x, 0) > 0:
                s[x] -= 1
                if s[x] == 0:
                    del s[x]
        else:
            raise ValueError("bad operation")

    values = sorted(x for x, c in s.items() for _ in range(c))
    total = 0
    for x in values:
        total ^= x

    answers = []
    for q in queries:
        kind = q[0]
        k = q[1]
        if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > len(values):
            answers.append(None)
            continue
        v = values[k - 1]
        if kind == "rank":
            answers.append(v)
        elif kind == "xor_quantile":
            answers.append(v ^ total)
        else:
            raise ValueError("bad query")
    return answers


def gen_small(rng):
    cases = [
        ([], [], [("rank", 1)]),
        ([5], [], [("rank", 1), ("xor_quantile", 1)]),
        ([3, 3, 3], [], [("rank", 2), ("xor_quantile", 3)]),
        ([0, 10**9], [("insert", 10**9), ("delete", 0)], [("rank", 1), ("rank", 2), ("xor_quantile", 2)]),
        ([7], [("delete", 7)], [("rank", 1), ("xor_quantile", 1)]),
        ([1, 2, 3, 4], [("insert", 5), ("delete", 2)], [("rank", 3), ("xor_quantile", 2)]),
        ([9, 9, 1], [("insert", 1)], [("rank", 2), ("xor_quantile", 1)]),
        ([4, 4, 4, 4], [("delete", 4), ("insert", 4)], [("rank", 2), ("xor_quantile", 4)]),
    ]
    for _ in range(22):
        n = rng.randint(0, 8)
        initial = [rng.randint(0, 20) for _ in range(n)]
        m = rng.randint(0, 10)
        operations = [
            ("insert" if rng.random() < 0.5 else "delete", rng.randint(0, 20))
            for _ in range(m)
        ]
        q = rng.randint(1, 5)
        queries = [
            ("rank" if rng.random() < 0.5 else "xor_quantile", rng.randint(1, 10))
            for _ in range(q)
        ]
        cases.append((initial, operations, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        initial = [rng.randint(0, 10**9) for _ in range(n)]
        operations = [
            ("insert" if rng.random() < 0.5 else "delete", rng.randint(0, 10**9))
            for _ in range(200000)
        ]
        queries = [
            ("rank" if rng.random() < 0.5 else "xor_quantile", rng.randint(1, 200000))
            for _ in range(200000)
        ]
        cases.append((initial, operations, queries))
    return cases
