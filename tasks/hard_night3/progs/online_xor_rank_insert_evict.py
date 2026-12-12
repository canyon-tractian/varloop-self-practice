import random

SPEC = '''
online_xor_rank_insert_evict(ops, queries)

Maintain a multiset S of nonnegative integers under insert/evict operations and answer rank queries.

Arguments:
- ops: list of tuples ("insert", x) or ("evict", x).
- queries: list of integers.

Rules:
- "insert", x adds one occurrence of x to S.
- "evict", x removes one occurrence of x from S if present; otherwise it is a no-op.
- For each distinct value v in S, let f(v) be its frequency.
- Define score(v) = v XOR f(v).
- Rank distinct values by score descending; ties are broken by smaller value first. Rank 1 is the best value.
- For a query x: return -1 if x is not in S; otherwise return the rank of x among distinct values in S.
- Return a list of integers, one answer per query, in query order.

Input limits:
- len(ops) <= 20000.
- len(queries) <= 5000.
- 0 <= x < 2^20.
- Frequencies are at most 20000.
- A correct solution should handle the largest inputs in about one second.

Worked example:
ops = [("insert", 1), ("insert", 1), ("insert", 2), ("insert", 3)]
queries = [1, 2, 3, 4]
S has 1 twice, 2 once, 3 once.
score(1) = 1 XOR 2 = 3
score(2) = 2 XOR 1 = 3
score(3) = 3 XOR 1 = 2
Ranks: 1 -> 1, 2 -> 2, 3 -> 3.
Return [1, 2, 3, -1].
'''

ENTRY = "online_xor_rank_insert_evict"

def brute(ops, queries):
    counts = {}
    for op, x in ops:
        if op == "insert":
            counts[x] = counts.get(x, 0) + 1
        elif op == "evict":
            if counts.get(x, 0) > 0:
                counts[x] -= 1
                if counts[x] == 0:
                    del counts[x]
        else:
            raise ValueError("unknown op")

    answers = []
    for x in queries:
        if x not in counts:
            answers.append(-1)
            continue
        distinct = list(counts)
        score = {v: v ^ counts[v] for v in distinct}
        rank = 1
        for u in distinct:
            if u == x:
                continue
            if score[u] > score[x] or (score[u] == score[x] and u < x):
                rank += 1
        answers.append(rank)
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([("insert", 0)], [0]),
        ([("insert", 0), ("evict", 0)], [0]),
        ([("insert", 5), ("evict", 5)], [5]),
        ([("insert", 3), ("insert", 3), ("insert", 7)], [3, 7]),
        ([("insert", 1), ("insert", 1), ("insert", 2), ("insert", 3)], [1, 2, 3, 4]),
        ([("insert", 2), ("insert", 2), ("insert", 3)], [2, 3]),
        ([("insert", 15), ("insert", 15), ("insert", 15)], [15]),
        ([("insert", 31), ("evict", 31), ("insert", 31)], [31]),
        ([("insert", 7), ("insert", 8), ("insert", 9)], [7, 8, 9]),
        ([("insert", 0), ("insert", 0), ("insert", 1)], [0, 1]),
        ([("evict", 9), ("insert", 9)], [9]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 12)
        q = rng.randint(0, 6)
        ops = []
        for _ in range(n):
            op = rng.choice(["insert", "evict"])
            x = rng.choice([0, 1, 2, 3, 5, 7, 8, 15, 31])
            ops.append((op, x))
        queries = [rng.choice([0, 1, 2, 3, 5, 7, 8, 15, 31, 100]) for _ in range(q)]
        cases.append((ops, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        ops = []
        for _ in range(20000):
            if rng.random() < 0.65:
                ops.append(("insert", rng.randrange(0, 2 ** 20)))
            else:
                ops.append(("evict", rng.randrange(0, 2 ** 20)))
        queries = [rng.randrange(0, 2 ** 20) for _ in range(5000)]
        cases.append((ops, queries))
    return cases
