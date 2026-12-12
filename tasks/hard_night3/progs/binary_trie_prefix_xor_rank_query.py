import random

SPEC = '''
binary_trie_prefix_xor_rank_query(L, ops, queries)

Maintain a dynamic set of nonnegative integers of exactly L bits. Keys are integers from 0 to 2^L - 1.

ops is a list of tuples applied in order:
  ("insert", key): add key to the set; inserting an already present key is a no-op.
  ("delete", key): remove key if present; deleting a missing key is a no-op.

queries is a list of tuples answered after all ops are applied, in query order. Each query is one of:
  ("rank", prefix, target_suffix, budget, key)
  ("select", prefix, target_suffix, budget, k)

Here prefix is a binary string of length m (0 <= m <= L), target_suffix is a binary string of length L - m, budget is an integer 0 <= budget <= L - m, and key is an integer 0 <= key < 2^L. For a key, its suffix is the low L - m bits of key. The Hamming distance between a key's suffix and target_suffix is the number of differing bit positions.

A key is eligible for a query iff:
  1. the first m bits of key equal prefix, and
  2. the Hamming distance between key's suffix and target_suffix is at most budget.

For ("rank", prefix, target_suffix, budget, key), return the number of eligible keys whose numeric value is <= key. If key does not match prefix, return 0.

For ("select", prefix, target_suffix, budget, k), return the k-th eligible key in increasing numeric order, where k is 1-based. If k is not between 1 and the number of eligible keys, return None.

Return a list with one answer per query, in the same order.

Input limits: 1 <= L <= 20; len(ops) <= 30000; len(queries) <= 30000; 0 <= budget <= L - len(prefix); 1 <= k <= 10^9. The solution must handle the largest sizes in about one second.

Worked example:
L = 3
ops = [("insert", 0), ("insert", 1), ("insert", 2), ("insert", 3), ("insert", 4)]
queries = [
  ("rank", "0", "00", 1, 3),
  ("select", "0", "00", 1, 3),
  ("select", "0", "00", 1, 4),
]
Eligible keys with prefix "0" and suffix Hamming distance <= 1 from "00" are keys 0, 1, and 2.
Answers: [3, 2, None]
'''

ENTRY = "binary_trie_prefix_xor_rank_query"


def brute(L, ops, queries):
    keys = set()
    for op in ops:
        kind = op[0]
        key = op[1]
        if kind == "insert":
            keys.add(key)
        elif kind == "delete":
            keys.discard(key)

    answers = []
    for query in queries:
        qtype = query[0]
        prefix = query[1]
        target = query[2]
        budget = query[3]
        m = len(prefix)
        n = L - m
        prefix_int = int(prefix, 2) if prefix else 0
        target_int = int(target, 2) if target else 0
        mask = (1 << n) - 1 if n else 0

        if qtype == "rank":
            key = query[4]
            if prefix and ((key >> n) != prefix_int):
                answers.append(0)
                continue
            count = 0
            for other in keys:
                if prefix and ((other >> n) != prefix_int):
                    continue
                other_suffix = (other & mask) if n else 0
                if bin(other_suffix ^ target_int).count("1") <= budget and other <= key:
                    count += 1
            answers.append(count)
        else:
            k = query[4]
            eligible = []
            for other in keys:
                if prefix and ((other >> n) != prefix_int):
                    continue
                other_suffix = (other & mask) if n else 0
                if bin(other_suffix ^ target_int).count("1") <= budget:
                    eligible.append(other)
            eligible.sort()
            if 1 <= k <= len(eligible):
                answers.append(eligible[k - 1])
            else:
                answers.append(None)
    return answers


def gen_small(rng):
    tuples = [
        (1, [], []),
        (1, [("insert", 0)], [("select", "", "0", 0, 1)]),
        (1, [("insert", 1)], [("select", "", "1", 0, 1)]),
        (2, [("insert", 0), ("insert", 3)], [("rank", "0", "0", 0, 0)]),
        (2, [("insert", 1), ("insert", 1)], [("select", "0", "1", 0, 1)]),
        (2, [("delete", 2)], [("select", "0", "0", 0, 1)]),
        (2, [("insert", 1), ("delete", 1)], [("select", "0", "1", 0, 1)]),
        (2, [("insert", 1)], [("rank", "1", "0", 0, 1)]),
        (2, [("insert", 1)], [("select", "0", "1", 0, 2)]),
        (3, [("insert", 1)], [("select", "0", "01", 0, 1)]),
        (3, [("insert", 0), ("insert", 1), ("insert", 2), ("insert", 3)], [("select", "0", "00", 2, 4)]),
        (2, [("insert", 3)], [("select", "", "11", 0, 1)]),
        (2, [("insert", 3)], [("select", "11", "", 0, 1)]),
        (1, [("insert", 0), ("insert", 1)], [("select", "", "0", 0, 2)]),
        (4, [("insert", 0), ("insert", 15)], [("rank", "1111", "", 0, 15)]),
        (4, [("insert", 15)], [("select", "1111", "", 0, 1)]),
        (3, [("insert", 5)], [("rank", "0", "00", 1, 5)]),
        (3, [("insert", 5)], [("select", "1", "01", 0, 1)]),
        (2, [("insert", 2)], [("rank", "1", "0", 0, 2)]),
        (2, [("insert", 2)], [("select", "1", "1", 0, 1)]),
        (3, [("insert", 7)], [("select", "111", "", 0, 1)]),
        (3, [("insert", 7)], [("select", "000", "000", 0, 1)]),
    ]
    while len(tuples) < 28:
        L = rng.randint(1, 4)
        ops = []
        for _ in range(rng.randint(0, 6)):
            key = rng.randint(0, (1 << L) - 1)
            if rng.random() < 0.7:
                ops.append(("insert", key))
            else:
                ops.append(("delete", key))
        queries = []
        for _ in range(rng.randint(0, 4)):
            m = rng.randint(0, L)
            prefix = "".join(rng.choice("01") for _ in range(m))
            target = "".join(rng.choice("01") for _ in range(L - m))
            budget = rng.randint(0, L - m)
            if rng.random() < 0.5:
                key = rng.randint(0, (1 << L) - 1)
                queries.append(("rank", prefix, target, budget, key))
            else:
                k = rng.randint(1, 5)
                queries.append(("select", prefix, target, budget, k))
        tuples.append((L, ops, queries))
    return tuples[:30]


def gen_large(rng):
    out = []
    for _ in range(3):
        L = 20
        ops = []
        for _ in range(30000):
            key = rng.randint(0, (1 << L) - 1)
            if rng.random() < 0.75:
                ops.append(("insert", key))
            else:
                ops.append(("delete", key))
        queries = []
        for _ in range(30000):
            m = rng.randint(0, L)
            prefix = "".join(rng.choice("01") for _ in range(m))
            target = "".join(rng.choice("01") for _ in range(L - m))
            budget = rng.randint(0, min(2, L - m))
            if rng.random() < 0.5:
                key = rng.randint(0, (1 << L) - 1)
                queries.append(("rank", prefix, target, budget, key))
            else:
                k = rng.randint(1, 1000)
                queries.append(("select", prefix, target, budget, k))
        out.append((L, ops, queries))
    return out
