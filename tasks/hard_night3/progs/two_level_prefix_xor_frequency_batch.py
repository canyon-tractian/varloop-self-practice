SPEC = r'''
two_level_prefix_xor_frequency_batch(a, ops, queries)

Given a list `a` of n nonnegative integers, compute the nonempty prefix xors
`p_i = a_0 xor a_1 xor ... xor a_i` for `i = 0 .. n-1`.
The maintained array is `p`.

Operations are `("toggle", i, bit)`: flip bit `bit` in `p[i]`.
Queries are:
- `("count_at_least", k)`: how many distinct values in `p` occur at least `k` times.
- `("min_value_at_least", k)`: the smallest value in `p` whose frequency is at least `k`, or `-1` if none exists.
- `("max_frequency",)`: the largest frequency of any distinct value in `p`, or `0` if `p` is empty.

Return a list of answers in query order.

Limits: `0 <= n <= 100000`, `0 <= len(ops) <= 20000`, `0 <= len(queries) <= 20000`,
`0 <= a_i < 2^20`, `0 <= bit < 20`, and `1 <= k <= n + 1`.
The solution must handle the largest sizes in about one second.

Worked example:
`a = [1, 2, 3]`, `ops = [("toggle", 0, 0)]`,
`queries = [("count_at_least", 2), ("min_value_at_least", 2), ("max_frequency",)]`.
Initially `p = [1, 3, 0]`. The toggle flips bit 0 of `p[0]`, giving `p = [0, 3, 0]`.
Frequencies are `{0: 2, 3: 1}`, so the return value is `[1, 0, 2]`.
'''

ENTRY = "two_level_prefix_xor_frequency_batch"

def brute(a, ops, queries):
    p = []
    acc = 0
    for x in a:
        acc ^= x
        p.append(acc)
    for op in ops:
        _, i, bit = op
        p[i] ^= (1 << bit)

    answers = []
    for query in queries:
        kind = query[0]
        freq = {}
        for v in p:
            freq[v] = freq.get(v, 0) + 1
        if kind == "count_at_least":
            k = query[1]
            answers.append(sum(1 for f in freq.values() if f >= k))
        elif kind == "min_value_at_least":
            k = query[1]
            vals = [v for v, f in freq.items() if f >= k]
            answers.append(min(vals) if vals else -1)
        elif kind == "max_frequency":
            answers.append(max(freq.values()) if freq else 0)
        else:
            raise ValueError("unknown query")
    return answers

def gen_small(rng):
    cases = [
        ([], [], [("count_at_least", 1), ("min_value_at_least", 1), ("max_frequency",)]),
        ([5], [], [("count_at_least", 1), ("min_value_at_least", 1), ("max_frequency",)]),
        ([1, 1], [], [("count_at_least", 1), ("min_value_at_least", 1), ("max_frequency",)]),
        ([1, 1, 1], [], [("count_at_least", 2), ("min_value_at_least", 2), ("max_frequency",)]),
        ([0, 0], [("toggle", 0, 0)], [("count_at_least", 1), ("min_value_at_least", 1), ("max_frequency",)]),
        ([0, 0], [("toggle", 0, 0), ("toggle", 0, 0)], [("count_at_least", 2), ("min_value_at_least", 2), ("max_frequency",)]),
        ([1, 2, 3], [], [("count_at_least", 1), ("min_value_at_least", 1), ("max_frequency",)]),
        ([7, 7, 7, 7], [], [("count_at_least", 4), ("min_value_at_least", 4), ("max_frequency",)]),
        ([1, 2], [("toggle", 1, 1)], [("count_at_least", 1), ("min_value_at_least", 1), ("max_frequency",)]),
        ([0], [("toggle", 0, 19)], [("count_at_least", 1), ("min_value_at_least", 1), ("max_frequency",)]),
        ([3, 3, 1], [("toggle", 0, 1), ("toggle", 2, 0)], [("count_at_least", 1), ("min_value_at_least", 2), ("max_frequency",)]),
        ([5, 5, 5, 5, 5], [("toggle", 0, 2)], [("count_at_least", 4), ("min_value_at_least", 4), ("max_frequency",)]),
    ]
    for _ in range(30):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 7) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 5)):
            if n == 0:
                break
            ops.append(("toggle", rng.randrange(n), rng.randint(0, 2)))
        queries = []
        for _ in range(rng.randint(1, 4)):
            kind = rng.choice(["count_at_least", "min_value_at_least", "max_frequency"])
            if kind == "max_frequency":
                queries.append((kind,))
            else:
                queries.append((kind, rng.randint(1, n + 1)))
        cases.append((a, ops, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        a = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        ops = [("toggle", rng.randrange(n), rng.randint(0, 19)) for _ in range(20000)]
        queries = []
        for _ in range(20000):
            kind = rng.choice(["count_at_least", "min_value_at_least", "max_frequency"])
            if kind == "max_frequency":
                queries.append((kind,))
            else:
                queries.append((kind, rng.randint(1, n + 1)))
        cases.append((a, ops, queries))
    return cases
