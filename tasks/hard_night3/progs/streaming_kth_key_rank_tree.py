import random

SPEC = '''
streaming_kth_key_rank_tree(ops)

ops is a list of operation tuples. Each operation is either:
  ("insert", key)  -- insert integer key into the multiset; or
  ("kth", k)       -- ask for the kth smallest key among all inserted keys.

Keys are integers in [0, 1000000000]. For a kth operation, 1 <= k <= the number of inserts seen so far.
Duplicates are counted with multiplicity. Ties are stable: the answer depends only on the multiset of keys, not on insertion order.
Return a list of integers: the answer to each kth operation, in the order the kth operations appear.

Input size limits: at most 200000 operations total; at most 180000 inserts and at most 20000 kth queries.
The solution must handle the largest allowed inputs in about a second.

Worked example:
ops = [("insert", 5), ("insert", 3), ("insert", 5), ("kth", 1), ("kth", 2), ("kth", 3)]
returns [3, 5, 5]
'''

ENTRY = "streaming_kth_key_rank_tree"

def brute(ops):
    keys = []
    answers = []
    for op in ops:
        if op[0] == "insert":
            keys.append(op[1])
        elif op[0] == "kth":
            k = op[1]
            answers.append(sorted(keys)[k - 1])
        else:
            raise ValueError("unknown operation")
    return answers

def gen_small(rng):
    cases = [
        [],
        [("insert", 7)],
        [("insert", 7), ("kth", 1)],
        [("insert", 0), ("kth", 1)],
        [("insert", 1000000000), ("kth", 1)],
        [("insert", 5), ("insert", 3), ("insert", 5), ("kth", 1), ("kth", 2), ("kth", 3)],
        [("insert", 4), ("insert", 4), ("insert", 4), ("kth", 2)],
        [("insert", 9), ("insert", 1), ("kth", 2)],
        [("insert", 2), ("insert", 2), ("insert", 2), ("insert", 2), ("kth", 4)],
        [("insert", 8), ("insert", 8), ("kth", 1), ("kth", 2)],
        [("insert", 1), ("kth", 1), ("insert", 2), ("kth", 2)],
        [("insert", 6), ("insert", 3), ("insert", 9), ("kth", 2)],
        [("insert", 5), ("insert", 5), ("insert", 1), ("insert", 5), ("kth", 4)],
        [("insert", 10), ("insert", 20), ("insert", 30), ("insert", 40), ("kth", 3)],
        [("insert", 3), ("insert", 1), ("insert", 2), ("kth", 1), ("kth", 2), ("kth", 3)],
        [("insert", 0), ("insert", 1000000000), ("kth", 1), ("kth", 2)],
        [("insert", 5), ("insert", 1), ("insert", 4), ("insert", 4), ("insert", 2), ("kth", 3)],
        [("insert", 2), ("insert", 1), ("insert", 2), ("insert", 1), ("kth", 2), ("kth", 3)],
    ]
    for _ in range(12):
        n_inserts = rng.randint(0, 8)
        n_queries = rng.randint(0, 4)
        ops = [("insert", rng.randint(0, 20)) for _ in range(n_inserts)]
        for _ in range(n_queries):
            if n_inserts > 0:
                ops.append(("kth", rng.randint(1, n_inserts)))
        cases.append(ops)
    return [(ops,) for ops in cases]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n_inserts = 150000
        n_queries = 20000
        ops = [("insert", rng.randint(0, 1000000000)) for _ in range(n_inserts)]
        ops.extend(("kth", rng.randint(1, n_inserts)) for _ in range(n_queries))
        cases.append((ops,))
    return cases
