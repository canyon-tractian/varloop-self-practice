import random

SPEC = '''
online_xor_rank_insert_delete(ops, queries)

Maintain a dynamic set S of integers. ops is a list of ["insert", x] or ["delete", x]. queries is a list of ["rank", x, r] or ["select", x, k].
For ["rank", x, r], return the number of y in S such that (y ^ x) <= r.
For ["select", x, k], return the y in S whose xor cost (y ^ x) is the kth smallest among {y ^ x : y in S}; ties are broken by smaller y. If k < 1 or k > |S|, return -1.
Inserting an already present value and deleting an absent value are no-ops.
Return a list of answers in query order.
Limits: 0 <= x, y, r < 1048576; 1 <= k <= 200000; at most 150000 ops and 150000 queries.
Worked example: ops=[["insert",1],["insert",2],["insert",3],["delete",2]], queries=[["rank",1,1],["select",1,2],["select",1,4]]. The set is {1,3}; answers are [1,3,-1].
'''

ENTRY = "online_xor_rank_insert_delete"

def brute(ops, queries):
    S = set()
    answers = []
    for op in ops:
        if op[0] == "insert":
            S.add(op[1])
        else:
            S.discard(op[1])
    for q in queries:
        if q[0] == "rank":
            x, r = q[1], q[2]
            answers.append(sum(1 for y in S if ((y ^ x) <= r)))
        else:
            x, k = q[1], q[2]
            if k < 1 or k > len(S):
                answers.append(-1)
                continue
            ordered = sorted(((y ^ x, y) for y in S), key=lambda item: (item[0], item[1]))
            answers.append(ordered[k - 1][1])
    return answers

def gen_small(rng):
    tuples = [
        ([], []),
        ([["insert", 0]], [["rank", 0, 0], ["select", 0, 1]]),
        ([["insert", 5]], [["select", 5, 1], ["select", 5, 2]]),
        ([["insert", 7], ["insert", 7], ["delete", 7], ["delete", 7]], [["rank", 7, 0], ["select", 7, 1]]),
        ([["insert", 0], ["insert", 1048575], ["insert", 1]], [["rank", 1048575, 1048575], ["select", 1048575, 1], ["select", 1048575, 3]]),
        ([["insert", 3], ["insert", 5], ["insert", 6]], [["select", 0, 2], ["rank", 0, 3]]),
        ([["insert", 9], ["delete", 9], ["insert", 9]], [["rank", 9, 0], ["select", 9, 1]]),
        ([["insert", 10], ["insert", 11]], [["select", 10, 1], ["select", 10, 2], ["rank", 10, 1]]),
        ([["insert", 4], ["insert", 12]], [["rank", 4, 8], ["select", 4, 1]]),
        ([["insert", 0], ["insert", 1], ["insert", 2], ["insert", 3]], [["rank", 3, 3], ["select", 3, 4]]),
        ([["insert", 8]], [["select", 8, 1], ["rank", 8, 7]]),
        ([["insert", 2], ["insert", 4], ["insert", 6], ["insert", 8]], [["rank", 2, 6], ["select", 2, 3]]),
        ([["insert", 15]], [["rank", 15, 15], ["select", 15, 1]]),
        ([["insert", 1], ["insert", 2], ["insert", 3], ["delete", 2]], [["rank", 1, 1], ["select", 1, 2], ["select", 1, 4]]),
    ]
    while len(tuples) < 30:
        ops = []
        for _ in range(rng.randint(0, 8)):
            if rng.random() < 0.6:
                ops.append(["insert", rng.randint(0, 15)])
            else:
                ops.append(["delete", rng.randint(0, 15)])
        queries = []
        for _ in range(rng.randint(0, 5)):
            if rng.random() < 0.5:
                queries.append(["rank", rng.randint(0, 15), rng.randint(0, 15)])
            else:
                queries.append(["select", rng.randint(0, 15), rng.randint(1, 4)])
        tuples.append((ops, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        ops = []
        for _ in range(150000):
            if rng.random() < 0.55:
                ops.append(["insert", rng.randrange(1048576)])
            else:
                ops.append(["delete", rng.randrange(1048576)])
        queries = []
        for _ in range(150000):
            if rng.random() < 0.5:
                queries.append(["rank", rng.randrange(1048576), rng.randrange(1048576)])
            else:
                queries.append(["select", rng.randrange(1048576), rng.randrange(1, 200001)])
        tuples.append((ops, queries))
    return tuples
