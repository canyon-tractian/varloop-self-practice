SPEC = '''
bitset_rank_prefix_count(n, bits, queries)

You are given a dynamic bitset of length n. Indices are 0-based. `bits` is a list of n integers, each 0 or 1. `queries` is a list of operations applied in order. Update operations do not produce output.

Operations:
- ("set", i, v): set bit i to v, where v is 0 or 1.
- ("toggle", i): flip bit i.
- ("rank", i): return the number of 1-bits in bits[0..i] inclusive.
- ("select", k): k is an integer >= 1. Return the index of the k-th 1-bit, or -1 if there are fewer than k ones.
- ("order", i, j): return 1 if bits[i] == 1 and bits[j] == 0; return -1 if bits[i] == 0 and bits[j] == 1; otherwise return 0.

Return a list of integers containing the answers to rank, select, and order queries, in query order.

Limits: 0 <= n <= 100000, at most 40000 queries, 1 <= k <= n + 1. A correct solution must handle the largest sizes in about one second.

Worked example:
bitset_rank_prefix_count(5, [1, 0, 1, 1, 0], [("rank", 4), ("select", 2), ("order", 0, 4), ("set", 4, 1), ("rank", 4), ("select", 4)])
returns [3, 2, 1, 4, 4].
'''

ENTRY = "bitset_rank_prefix_count"

def brute(n, bits, queries):
    b = list(bits)
    out = []
    for q in queries:
        op = q[0]
        if op == "set":
            _, i, v = q
            b[i] = v
        elif op == "toggle":
            _, i = q
            b[i] ^= 1
        elif op == "rank":
            _, i = q
            out.append(sum(b[:i + 1]))
        elif op == "select":
            _, k = q
            cnt = 0
            found = -1
            for j, bit in enumerate(b):
                if bit:
                    cnt += 1
                    if cnt == k:
                        found = j
                        break
            out.append(found)
        elif op == "order":
            _, i, j = q
            if b[i] == 1 and b[j] == 0:
                out.append(1)
            elif b[i] == 0 and b[j] == 1:
                out.append(-1)
            else:
                out.append(0)
        else:
            raise ValueError("unknown operation")
    return out

def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [0], [("rank", 0), ("select", 1), ("order", 0, 0)]),
        (1, [1], [("rank", 0), ("select", 1), ("order", 0, 0)]),
        (5, [1, 0, 1, 1, 0], [("rank", 4), ("select", 2), ("order", 0, 4), ("set", 4, 1), ("rank", 4), ("select", 4)]),
        (3, [1, 1, 1], [("rank", 0), ("rank", 1), ("rank", 2), ("select", 1), ("select", 2), ("select", 3), ("select", 4)]),
        (3, [0, 0, 0], [("rank", 2), ("select", 1), ("order", 0, 2)]),
        (4, [0, 1, 0, 1], [("toggle", 1), ("rank", 3), ("select", 1), ("order", 1, 3)]),
        (2, [1, 0], [("set", 1, 1), ("rank", 1), ("select", 2), ("order", 0, 1)]),
        (6, [1, 1, 0, 0, 1, 0], [("toggle", 0), ("toggle", 4), ("rank", 5), ("select", 2)]),
        (5, [0, 0, 0, 0, 0], [("set", 2, 1), ("set", 4, 1), ("rank", 4), ("select", 1), ("select", 2), ("select", 3)]),
        (4, [1, 0, 0, 1], [("order", 0, 3), ("order", 3, 0), ("order", 1, 2), ("rank", 3)]),
        (7, [1, 0, 1, 0, 1, 0, 1], [("select", 4), ("rank", 6), ("order", 0, 6), ("toggle", 3), ("rank", 6)]),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        bits = [rng.randint(0, 1) for _ in range(n)]
        queries = []
        if n > 0:
            for _ in range(rng.randint(0, 8)):
                op = rng.choice(["set", "toggle", "rank", "select", "order"])
                if op == "set":
                    queries.append(("set", rng.randrange(n), rng.randint(0, 1)))
                elif op == "toggle":
                    queries.append(("toggle", rng.randrange(n)))
                elif op == "rank":
                    queries.append(("rank", rng.randrange(n)))
                elif op == "select":
                    queries.append(("select", rng.randint(1, n + 1)))
                else:
                    queries.append(("order", rng.randrange(n), rng.randrange(n)))
        cases.append((n, bits, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        bits = [1 if rng.random() < 0.5 else 0 for _ in range(n)]
        queries = []
        for _ in range(40000):
            op = rng.choice(["set", "toggle", "rank", "select", "order"])
            if op == "set":
                queries.append(("set", rng.randrange(n), rng.randint(0, 1)))
            elif op == "toggle":
                queries.append(("toggle", rng.randrange(n)))
            elif op == "rank":
                queries.append(("rank", rng.randrange(n)))
            elif op == "select":
                queries.append(("select", rng.randint(1, n + 1)))
            else:
                queries.append(("order", rng.randrange(n), rng.randrange(n)))
        cases.append((n, bits, queries))
    return cases
