SPEC = '''
lowbit_progressive_fenwick_sparse_search

Signature:
    lowbit_progressive_fenwick_sparse_search(keys, initial, ops) -> list

Problem:
    You are given a compressed dynamic universe represented by the sorted list `keys`.
    `keys` contains m distinct integers in strictly increasing order. Positions are
    1-based: position j corresponds to `keys[j-1]`.

    `initial` is a list of length m containing only 0 and 1. Bit j is 1 when the
    corresponding universe element is "present".

    `ops` is a list of operation tuples. Each operation is exactly one of:
      ("set", i, v): set bit i to v, where 1 <= i <= m and v is 0 or 1.
      ("rank", i):   answer the number of set bits among positions 1..i, where 0 <= i <= m.
      ("kth", k):    answer the 1-based position of the kth set bit in increasing
                     position order. If k < 1 or k is larger than the number of
                     set bits, answer 0.
      ("xor", i):    answer the bitwise XOR of `keys[j-1]` for all set bits j <= i,
                     where 0 <= i <= m. The XOR of an empty set is 0.

    Return a list containing the answers to query operations ("rank", "kth", "xor")
    in the order they appear in `ops`. "set" operations produce no answer.

Limits:
    0 <= m <= 20000.
    0 <= len(ops) <= 60000.
    Keys are distinct integers up to 10^9 in absolute value.
    The solution must handle the largest cases in about one second.

Example:
    keys = [3, 5, 7]
    initial = [1, 0, 1]
    ops = [("rank", 2), ("kth", 1), ("xor", 3), ("set", 2, 1),
            ("rank", 3), ("kth", 2), ("xor", 3)]
    return [1, 1, 4, 3, 2, 1]
'''

ENTRY = "lowbit_progressive_fenwick_sparse_search"


def brute(keys, initial, ops):
    bits = list(initial)
    answers = []
    for op in ops:
        kind = op[0]
        if kind == "set":
            _, i, v = op
            bits[i - 1] = v
        elif kind == "rank":
            _, i = op
            answers.append(sum(bits[:i]))
        elif kind == "kth":
            _, k = op
            pos = 0
            if k >= 1:
                seen = 0
                for idx in range(len(bits)):
                    if bits[idx]:
                        seen += 1
                        if seen == k:
                            pos = idx + 1
                            break
            answers.append(pos)
        elif kind == "xor":
            _, i = op
            x = 0
            for j in range(i):
                if bits[j]:
                    x ^= keys[j]
            answers.append(x)
        else:
            raise ValueError("unknown operation")
    return answers


def gen_small(rng):
    cases = [
        ([], [], []),
        ([7], [0], [("rank", 1), ("kth", 1), ("xor", 1)]),
        ([7], [1], [("rank", 1), ("kth", 1), ("kth", 2), ("xor", 1)]),
        ([1, 2], [1, 1], [("rank", 1), ("kth", 2), ("xor", 2)]),
        ([10, 20], [0, 0], [("set", 1, 1), ("set", 2, 1), ("rank", 2),
                            ("kth", 1), ("kth", 2), ("xor", 2)]),
        ([100, 200, 300], [1, 1, 1], [("rank", 3), ("kth", 3), ("xor", 3)]),
        ([2**31 - 1], [1], [("xor", 1), ("kth", 1)]),
        ([1, 2, 4, 8], [0, 1, 0, 1], [("rank", 4), ("kth", 2), ("xor", 4)]),
        ([3, 6, 9], [1, 0, 0], [("set", 2, 1), ("set", 3, 1), ("rank", 3),
                                ("kth", 3), ("xor", 3)]),
        ([1, 2, 3, 4], [1, 0, 1, 0], [("rank", 2), ("rank", 4), ("kth", 2), ("xor", 4)]),
        ([2, 4, 6, 8, 10], [0, 0, 1, 0, 0], [("kth", 1), ("kth", 2), ("rank", 5), ("xor", 5)]),
        ([15, 16], [1, 1], [("set", 1, 0), ("rank", 2), ("kth", 1), ("xor", 2)]),
        ([1, 2, 3], [1, 1, 1], [("set", 2, 0), ("rank", 3), ("kth", 2), ("xor", 3)]),
        ([5, 6, 7, 8, 9], [1, 0, 1, 0, 1], [("rank", 5), ("kth", 3), ("xor", 5)]),
    ]
    while len(cases) < 28:
        m = rng.randint(0, 5)
        keys = sorted(rng.sample(range(1, 30), m)) if m else []
        initial = [rng.randint(0, 1) for _ in range(m)]
        ops = []
        for _ in range(rng.randint(0, 10)):
            r = rng.random()
            if r < 0.35:
                if m:
                    ops.append(("set", rng.randint(1, m), rng.randint(0, 1)))
                else:
                    ops.append(("rank", 0))
            elif r < 0.60:
                ops.append(("rank", rng.randint(0, m)))
            elif r < 0.80:
                ops.append(("kth", rng.randint(-1, m + 1)))
            else:
                ops.append(("xor", rng.randint(0, m)))
        cases.append((keys, initial, ops))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        m = 20000
        keys = sorted(rng.sample(range(1, 10**9), m))
        initial = [rng.randint(0, 1) for _ in range(m)]
        ops = []
        for _ in range(60000):
            r = rng.random()
            if r < 0.45:
                ops.append(("set", rng.randint(1, m), rng.randint(0, 1)))
            elif r < 0.65:
                ops.append(("rank", rng.randint(0, m)))
            elif r < 0.85:
                ops.append(("kth", rng.randint(-1, m + 1)))
            else:
                ops.append(("xor", rng.randint(0, m)))
        cases.append((keys, initial, ops))
    return cases
