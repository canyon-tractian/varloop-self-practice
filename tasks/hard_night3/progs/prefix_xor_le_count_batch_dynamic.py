SPEC = '''prefix_xor_le_count_batch_dynamic(n, p, ops)

Maintain a dynamic array p of length n (0-based indices). p[i] is a prefix-xor value. Process ops in order. Each op is either:
- ("set", i, x): set p[i] = x.
- ("query", l, r, v): count indices i with l <= i <= r (inclusive) such that p[i] <= v.

Return a list of integers, one answer for each query op, in the order the queries appear. Non-query ops produce no output.

Rules: 0 <= n <= 100000; 0 <= len(ops) <= 100000; 0 <= p[i], x, v < 2^20; 0 <= i < n; 0 <= l <= r < n. All inputs are valid. The solution must handle the largest sizes in about one second.

Worked example: prefix_xor_le_count_batch_dynamic(3, [5, 2, 9], [("query", 0, 2, 5), ("set", 2, 4), ("query", 0, 2, 5)]) returns [2, 3]. Initially p = [5, 2, 9]; the first query counts p[0] = 5 and p[1] = 2, so the answer is 2. After setting p[2] = 4, p = [5, 2, 4]; the second query counts p[0] = 5, p[1] = 2, and p[2] = 4, so the answer is 3.'''

ENTRY = "prefix_xor_le_count_batch_dynamic"

def brute(n, p, ops):
    arr = list(p)
    answers = []
    for op in ops:
        if op[0] == "set":
            _, i, x = op
            arr[i] = x
        elif op[0] == "query":
            _, l, r, v = op
            answers.append(sum(1 for j in range(l, r + 1) if arr[j] <= v))
        else:
            raise ValueError("unknown op")
    return answers

def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [0], [("query", 0, 0, 0)]),
        (1, [7], [("query", 0, 0, 6)]),
        (2, [3, 3], [("query", 0, 1, 3)]),
        (2, [3, 4], [("query", 0, 1, 3)]),
        (3, [9, 1, 4], [("query", 0, 2, 4)]),
        (3, [9, 1, 4], [("query", 0, 2, 1)]),
        (4, [5, 5, 5, 5], [("query", 0, 3, 5)]),
        (4, [5, 5, 5, 5], [("query", 0, 3, 4)]),
        (3, [1, 2, 3], [("set", 0, 10), ("query", 0, 2, 10)]),
        (3, [1, 2, 3], [("set", 1, 10), ("query", 0, 2, 2)]),
        (5, [0, 0, 0, 0, 0], [("query", 0, 4, 0)]),
        (5, [0, 0, 0, 0, 0], [("set", 2, 1), ("query", 0, 4, 0)]),
        (2, [6, 7], [("query", 1, 1, 6), ("query", 0, 0, 7)]),
        (2, [6, 7], [("query", 0, 1, 6)]),
        (3, [2, 2, 2], [("set", 0, 2), ("query", 0, 2, 2)]),
        (3, [2, 2, 2], [("set", 0, 3), ("query", 0, 2, 2)]),
        (6, [8, 1, 8, 2, 8, 3], [("query", 0, 5, 2), ("set", 3, 9), ("query", 0, 5, 9)]),
    ]
    for _ in range(7):
        n = rng.randint(1, 5)
        p = [rng.randint(0, 7) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(1, 5)):
            if rng.random() < 0.4:
                ops.append(("set", rng.randrange(n), rng.randint(0, 7)))
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                ops.append(("query", l, r, rng.randint(0, 7)))
        cases.append((n, p, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        p = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        ops = []
        for _ in range(100000):
            if rng.random() < 0.5:
                ops.append(("set", rng.randrange(n), rng.randint(0, (1 << 20) - 1)))
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                ops.append(("query", l, r, rng.randint(0, (1 << 20) - 1)))
        cases.append((n, p, ops))
    return cases
