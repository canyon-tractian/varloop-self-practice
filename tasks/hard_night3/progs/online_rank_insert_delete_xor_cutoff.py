SPEC = '''online_rank_insert_delete_xor_cutoff(queries)

Maintain a dynamic ordered set S of 9-bit integers (0 through 511). Process the queries in order and return a list containing the answers to every rank and xor_cutoff query, in query order. Insert and delete queries produce no output.

Function signature:
    online_rank_insert_delete_xor_cutoff(queries)

Arguments:
    queries: a list of query lists. Each query is one of:
        ["insert", x]                 x in [0, 511]
        ["delete", x]                 x in [0, 511]
        ["rank", x]                   x in [0, 512]
        ["xor_cutoff", v, c]          v in [0, 511], c in [0, 511]

Return value:
    A list of integers. For ["rank", x], return the number of elements y in S with y < x.
    For ["xor_cutoff", v, c], return the smallest y in S such that (v XOR y) >= c, or -1 if no such y exists.

Rules:
    - S is a set: inserting an already present value has no effect.
    - Deleting a value not in S has no effect.
    - rank uses strict less-than.
    - xor_cutoff uses bitwise XOR and returns the smallest y in S satisfying the cutoff.
    - All integers are 9-bit except rank's upper bound, which is 512.

Input size limits:
    Up to 100,000 queries per test. Values are 9-bit. A correct solution must handle all three large tests in about one second.

Worked example:
    queries = [["insert", 3], ["insert", 5], ["rank", 4], ["xor_cutoff", 1, 4], ["delete", 3], ["xor_cutoff", 1, 4]]
    output  = [1, 5, 5]
    Explanation: after inserts S = {3, 5}. rank(4) counts only 3, so it is 1. For v=1,c=4, y=3 gives 1 XOR 3 = 2 < 4, while y=5 gives 1 XOR 5 = 4, so the answer is 5. After deleting 3, S = {5}, and the final xor_cutoff is again 5.
'''

ENTRY = "online_rank_insert_delete_xor_cutoff"

def brute(queries):
    S = set()
    out = []
    for q in queries:
        op = q[0]
        if op == "insert":
            S.add(q[1])
        elif op == "delete":
            S.discard(q[1])
        elif op == "rank":
            x = q[1]
            out.append(sum(1 for y in S if y < x))
        elif op == "xor_cutoff":
            v = q[1]
            c = q[2]
            best = None
            for y in S:
                if (v ^ y) >= c:
                    if best is None or y < best:
                        best = y
            out.append(-1 if best is None else best)
        else:
            raise ValueError("unknown query")
    return out

def gen_small(rng):
    queries_list = [
        [],
        [["rank", 0]],
        [["rank", 512]],
        [["insert", 7], ["rank", 7]],
        [["insert", 7], ["rank", 8]],
        [["insert", 7], ["rank", 0]],
        [["insert", 7], ["rank", 512]],
        [["insert", 0], ["insert", 511], ["rank", 256]],
        [["insert", 0], ["insert", 511], ["rank", 512]],
        [["insert", 5], ["delete", 5], ["rank", 6]],
        [["delete", 9], ["rank", 10]],
        [["insert", 5], ["insert", 5], ["rank", 6]],
        [["insert", 3], ["insert", 5], ["xor_cutoff", 1, 4]],
        [["insert", 3], ["insert", 5], ["xor_cutoff", 1, 2]],
        [["xor_cutoff", 1, 0]],
        [["insert", 9], ["xor_cutoff", 9, 0]],
        [["insert", 9], ["xor_cutoff", 9, 1]],
        [["insert", 10], ["xor_cutoff", 10, 1]],
        [["insert", 10], ["xor_cutoff", 11, 1]],
        [["insert", 0], ["xor_cutoff", 511, 511]],
        [["insert", 0], ["insert", 511], ["xor_cutoff", 511, 511]],
        [["insert", 1], ["xor_cutoff", 511, 511]],
        [["insert", 2], ["xor_cutoff", 511, 511]],
        [["insert", 3], ["xor_cutoff", 511, 511]],
        [["insert", 0], ["insert", 1], ["xor_cutoff", 0, 1]],
        [["insert", 0], ["insert", 1], ["xor_cutoff", 0, 0]],
        [["insert", 2], ["insert", 1], ["xor_cutoff", 0, 2]],
        [["insert", 3], ["insert", 1], ["xor_cutoff", 0, 2]],
        [["insert", 5], ["delete", 5], ["xor_cutoff", 0, 0]],
        [["insert", 511], ["insert", 0], ["rank", 1], ["xor_cutoff", 511, 511]],
    ]
    return [(q,) for q in queries_list]

def gen_large(rng):
    tests = []
    for _ in range(3):
        queries = []
        for _ in range(100000):
            r = rng.random()
            if r < 0.35:
                queries.append(["insert", rng.randrange(512)])
            elif r < 0.55:
                queries.append(["delete", rng.randrange(512)])
            elif r < 0.75:
                queries.append(["rank", rng.randrange(513)])
            else:
                queries.append(["xor_cutoff", rng.randrange(512), rng.randrange(512)])
        tests.append((queries,))
    return tests
