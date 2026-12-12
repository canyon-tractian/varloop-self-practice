import random

SPEC = '''
online_union_rank_cutoff_xor(n, values, ops, cutoffs)

You are given n items numbered 0..n-1 with initial values values[i]. Operations are applied online:
- ("union", i, j): union the connected components containing i and j using union by rank.
- ("insert", i, v): set values[i] = v.

After each operation, compute the xor of the current values in every connected component. Let M be the maximum of those component xors (if n = 0, M = 0). A cutoff c is feasible iff c >= M. Return a list of length len(ops), where entry t is the number of cutoffs c in cutoffs satisfying c >= M after operation t.

Limits: 0 <= n <= 100000, len(ops) <= 100000, len(cutoffs) <= 100000, and all values, inserted v, and cutoffs are integers 0 <= x < 2^32. A correct solution must finish all three large tests in about one second.

Worked example:
online_union_rank_cutoff_xor(2, [1, 2], [("union", 0, 1), ("insert", 0, 3)], [1, 3, 4])
After the union: the single component xor is 1 ^ 2 = 3, so M = 3 and feasible cutoffs are 3 and 4, giving 2.
After inserting 3 into item 0: the component xor is 3 ^ 2 = 1, so M = 1 and feasible cutoffs are 1, 3, and 4, giving 3.
Return [2, 3].
'''

ENTRY = "online_union_rank_cutoff_xor"

def brute(n, values, ops, cutoffs):
    vals = list(values)
    parent = list(range(n))
    rank = [0] * n

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra == rb:
            return
        if rank[ra] < rank[rb]:
            ra, rb = rb, ra
        parent[rb] = ra
        if rank[ra] == rank[rb]:
            rank[ra] += 1

    answers = []
    for op in ops:
        if op[0] == "union":
            union(op[1], op[2])
        elif op[0] == "insert":
            vals[op[1]] = op[2]
        else:
            raise ValueError("unknown operation")

        component_xor = {}
        for i in range(n):
            root = find(i)
            component_xor[root] = component_xor.get(root, 0) ^ vals[i]

        max_xor = max(component_xor.values()) if component_xor else 0
        answers.append(sum(1 for c in cutoffs if c >= max_xor))
    return answers

def gen_small(rng):
    cases = [
        (0, [], [], []),
        (1, [5], [], [0, 5, 6]),
        (2, [0, 0], [("union", 0, 1)], [0]),
        (2, [1, 1], [("union", 0, 1)], [0, 1]),
        (3, [1, 2, 3], [("union", 0, 1)], [0, 1, 2, 3, 7]),
        (3, [1, 2, 3], [("union", 0, 1), ("union", 1, 2)], [0, 5, 6]),
        (2, [7, 8], [("insert", 0, 9)], [8, 9, 10]),
        (2, [7, 8], [("insert", 0, 7)], [7]),
        (4, [1, 2, 4, 8], [("union", 0, 1), ("union", 2, 3)], [0, 3, 7, 15]),
        (4, [1, 2, 4, 8], [("union", 0, 1), ("union", 2, 3), ("union", 0, 2)], [0, 15, 16]),
        (2, [5, 5], [("union", 0, 1), ("insert", 1, 5)], [0, 5]),
        (3, [9, 9, 9], [("union", 0, 1), ("union", 1, 2)], [8, 9, 10]),
        (2, [0, 0], [("insert", 0, 0), ("insert", 1, 0)], [0]),
        (5, [1, 1, 1, 1, 1], [("union", 0, 1), ("union", 2, 3), ("union", 4, 4)], [0, 1]),
        (2, [4294967295, 4294967295], [("union", 0, 1)], [0, 4294967295]),
        (3, [10, 20, 30], [("insert", 1, 40)], [10, 20, 30, 40]),
        (3, [10, 20, 30], [("union", 0, 1), ("insert", 2, 30)], [0, 30, 31]),
        (2, [1, 2], [("union", 0, 1), ("insert", 0, 3), ("insert", 1, 3)], [0, 3, 4]),
        (4, [1, 2, 3, 4], [("union", 0, 1), ("union", 2, 3), ("union", 0, 2), ("insert", 3, 0)], [0, 5, 6, 7]),
        (1, [123], [("insert", 0, 456)], [123, 456]),
        (2, [0, 1], [("union", 0, 1), ("insert", 0, 1), ("insert", 1, 1)], [0, 1, 2]),
        (3, [5, 5, 5], [("union", 0, 1), ("union", 0, 2)], [5, 6]),
        (2, [0, 0], [("union", 0, 1), ("insert", 0, 7), ("insert", 1, 7)], [7, 8]),
        (6, [1, 2, 3, 4, 5, 6], [("union", 0, 1), ("union", 2, 3), ("union", 4, 5)], [0, 3, 7, 15]),
        (2, [9, 9], [("insert", 0, 0), ("insert", 1, 0), ("union", 0, 1)], [0, 9]),
    ]

    for _ in range(15):
        n = rng.randint(0, 5)
        values = [rng.randint(0, 50) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 6)):
            if n == 0:
                break
            if rng.random() < 0.6:
                ops.append(("union", rng.randrange(n), rng.randrange(n)))
            else:
                ops.append(("insert", rng.randrange(n), rng.randint(0, 50)))
        cutoffs = [rng.randint(0, 50) for _ in range(rng.randint(0, 5))]
        cases.append((n, values, ops, cutoffs))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        values = [rng.randint(0, 4294967295) for _ in range(n)]
        ops = []
        for _ in range(100000):
            if rng.random() < 0.65:
                ops.append(("union", rng.randrange(n), rng.randrange(n)))
            else:
                ops.append(("insert", rng.randrange(n), rng.randint(0, 4294967295)))
        cutoffs = [rng.randint(0, 4294967295) for _ in range(100000)]
        cases.append((n, values, ops, cutoffs))
    return cases
