SPEC = '''
offline_xor_rank_insert_delete_batch(ops, queries)

ops is a list of operations in order. Each operation is a tuple (op, x), where op is either "insert" or "delete" and x is an integer in [0, 2**18 - 1].
- "insert" adds one occurrence of x to a multiset S.
- "delete" removes one occurrence of x from S if present; otherwise it is a no-op.

After all operations are processed, S is the final multiset.

queries is a list of query tuples (k, m), where k is an integer and m is an integer in [0, 2**18 - 1]. For each query, consider the multiset T = {s ^ m : s in S}, where ^ is bitwise xor. Return the kth smallest element of T, using 1-based ranks and counting multiplicities.

Return a list of integers, one answer per query, in the same order as queries.
- If k < 1, return -1.
- If k > |S|, return -1.
- Otherwise return the kth smallest element of T.

Limits: |ops| <= 120000, |queries| <= 2500, values and masks are in [0, 2**18 - 1]. A correct solution must handle the largest cases in about one second.

Worked example:
ops = [("insert", 1), ("insert", 2), ("insert", 3), ("delete", 2), ("insert", 6)]
queries = [(1, 1), (2, 1), (3, 1), (4, 1)]
S = {1, 3, 6}. For m = 1, T = {0, 2, 7}. Answers: k=1 -> 0, k=2 -> 2, k=3 -> 7, k=4 -> -1.
Return [0, 2, 7, -1].
'''

ENTRY = "offline_xor_rank_insert_delete_batch"

def brute(ops, queries):
    counts = {}
    for op, x in ops:
        if op == "insert":
            counts[x] = counts.get(x, 0) + 1
        elif op == "delete":
            if counts.get(x, 0) > 0:
                counts[x] -= 1
                if counts[x] == 0:
                    del counts[x]

    S = []
    for x, c in counts.items():
        S.extend([x] * c)

    answers = []
    for k, m in queries:
        if not isinstance(k, int) or k < 1:
            answers.append(-1)
            continue
        if k > len(S):
            answers.append(-1)
            continue
        T = sorted(s ^ m for s in S)
        answers.append(T[k - 1])
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([], [(1, 0)]),
        ([("insert", 5)], [(1, 0)]),
        ([("insert", 5), ("delete", 5)], [(1, 3)]),
        ([("insert", 7), ("insert", 7), ("insert", 2)], [(1, 0), (2, 0), (3, 0)]),
        ([("insert", 0), ("insert", 2**18 - 1)], [(1, 2**18 - 1), (2, 2**18 - 1)]),
        ([("insert", 10), ("delete", 10), ("insert", 10)], [(1, 5)]),
        ([("delete", 9)], [(1, 0)]),
        ([("insert", 1), ("insert", 2), ("insert", 3), ("insert", 4)], [(2, 1), (3, 2), (4, 3)]),
        ([("insert", 8), ("insert", 8), ("insert", 8)], [(1, 7), (2, 7), (3, 7)]),
        ([("insert", 15), ("delete", 15)], [(1, 15)]),
        ([("insert", 3), ("insert", 6), ("insert", 9)], [(2, 5)]),
        ([("insert", 4), ("insert", 4), ("insert", 8)], [(2, 4), (3, 4)]),
        ([("insert", 1), ("insert", 1), ("insert", 2), ("insert", 2)], [(1, 3), (2, 3), (3, 3), (4, 3)]),
        ([("insert", 2**18 - 1), ("insert", 0)], [(1, 2**18 - 1), (2, 2**18 - 1)]),
        ([("insert", 5), ("insert", 5), ("insert", 5), ("insert", 5)], [(4, 5), (5, 5)]),
        ([("insert", 6), ("delete", 6), ("insert", 6), ("delete", 6)], [(1, 6)]),
        ([("insert", 2), ("insert", 3), ("insert", 5), ("insert", 7)], [(2, 6), (3, 6)]),
        ([("insert", 1), ("insert", 2), ("insert", 3), ("insert", 4), ("insert", 5)], [(1, 0), (5, 0)]),
        ([("insert", 9), ("insert", 9), ("insert", 1)], [(2, 8)]),
        ([("insert", 0), ("insert", 0), ("insert", 1)], [(1, 1), (2, 1), (3, 1)]),
        ([("insert", 12), ("insert", 3), ("insert", 12)], [(1, 9), (2, 9), (3, 9)]),
        ([("insert", 7), ("insert", 14), ("insert", 21)], [(2, 7)]),
        ([("insert", 2**18 - 1), ("insert", 2**18 - 2), ("insert", 2**18 - 3)], [(1, 2**18 - 1), (2, 2**18 - 1), (3, 2**18 - 1)]),
        ([("insert", 5), ("insert", 10), ("insert", 15), ("insert", 20)], [(2, 7), (3, 7), (4, 7)]),
    ]

    for _ in range(15):
        n = rng.randint(0, 12)
        ops = []
        for i in range(n):
            if i == 0 or rng.random() < 0.65:
                ops.append(("insert", rng.randint(0, 15)))
            else:
                ops.append(("delete", rng.randint(0, 15)))
        q = rng.randint(0, 5)
        queries = [(rng.randint(1, 6), rng.randint(0, 15)) for _ in range(q)]
        cases.append((ops, queries))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        ops = []
        for i in range(120000):
            if i % 3 == 2:
                ops.append(("delete", rng.randint(0, 2**18 - 1)))
            else:
                ops.append(("insert", rng.randint(0, 2**18 - 1)))
        queries = [(rng.randint(1, 90000), rng.randint(0, 2**18 - 1)) for _ in range(2500)]
        cases.append((ops, queries))
    return cases
