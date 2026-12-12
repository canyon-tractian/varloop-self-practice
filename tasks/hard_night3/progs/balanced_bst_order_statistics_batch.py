import bisect

SPEC = '''
balanced_bst_order_statistics_batch(ops, queries)

ops is a list of operations, each either ["insert", key] or ["delete", key]. key is an integer in [1, 60000].
queries is a list of ["kth", k]. k is an integer.
The function returns a list with one answer per query, in the same order. For ["kth", k], return the key of the kth smallest element currently present in the set, using 1-based indexing, or None if k < 1 or k > current size. Inserting an already present key is a no-op. Deleting an absent key is a no-op.
Limits: 0 <= len(ops) <= 120000, 0 <= len(queries) <= 120000. Keys are integers in [1, 60000]. The solution must handle the largest sizes in about a second.
Worked example:
ops = [["insert", 5], ["insert", 1], ["insert", 9], ["insert", 3], ["delete", 9]]
queries = [["kth", 1], ["kth", 2], ["kth", 4], ["kth", 0]]
return [1, 3, None, None]
'''

ENTRY = "balanced_bst_order_statistics_batch"

def brute(ops, queries):
    items = []
    answers = []
    for op in ops:
        kind = op[0]
        key = op[1]
        if kind == "insert":
            i = bisect.bisect_left(items, key)
            if i == len(items) or items[i] != key:
                bisect.insort(items, key)
        elif kind == "delete":
            i = bisect.bisect_left(items, key)
            if i < len(items) and items[i] == key:
                del items[i]
    for query in queries:
        k = query[1]
        if k < 1 or k > len(items):
            answers.append(None)
        else:
            answers.append(items[k - 1])
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([], [["kth", 1]]),
        ([["insert", 7]], [["kth", 1], ["kth", 2]]),
        ([["insert", 7], ["insert", 7]], [["kth", 1], ["kth", 2]]),
        ([["insert", 1], ["insert", 60000]], [["kth", 1], ["kth", 2]]),
        ([["insert", 10], ["delete", 10]], [["kth", 1]]),
        ([["delete", 10]], [["kth", 1]]),
        ([["insert", 5], ["insert", 5], ["insert", 5]], [["kth", 1], ["kth", 2]]),
        ([["insert", 3], ["insert", 1], ["insert", 2]], [["kth", 1], ["kth", 2], ["kth", 3], ["kth", 4]]),
        ([["insert", 8], ["insert", 4], ["insert", 6], ["delete", 4]], [["kth", 1], ["kth", 2], ["kth", 3]]),
        ([["insert", 1], ["insert", 2], ["insert", 3], ["insert", 4], ["insert", 5]], [["kth", 3]]),
        ([["insert", 2], ["insert", 1], ["insert", 3]], [["kth", 2]]),
        ([["insert", 50], ["delete", 50], ["insert", 50]], [["kth", 1]]),
        ([["insert", 1], ["insert", 2], ["delete", 2], ["insert", 2]], [["kth", 1], ["kth", 2]]),
        ([["insert", 9], ["insert", 8], ["insert", 7], ["insert", 6]], [["kth", 2], ["kth", 3]]),
    ]
    while len(cases) < 30:
        n_ops = rng.randint(0, 8)
        n_queries = rng.randint(0, 8)
        ops = []
        for _ in range(n_ops):
            if rng.random() < 0.65:
                ops.append(["insert", rng.randint(1, 12)])
            else:
                ops.append(["delete", rng.randint(1, 12)])
        queries = [["kth", rng.randint(-1, 6)] for _ in range(n_queries)]
        cases.append((ops, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        ops = []
        for _ in range(120000):
            if rng.random() < 0.55:
                ops.append(["insert", rng.randint(1, 60000)])
            else:
                ops.append(["delete", rng.randint(1, 60000)])
        queries = [["kth", rng.randint(1, 60000)] for _ in range(120000)]
        cases.append((ops, queries))
    return cases
