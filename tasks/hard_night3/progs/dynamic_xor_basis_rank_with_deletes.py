SPEC = '''
dynamic_xor_basis_rank_with_deletes(n, ops, queries)

Maintain a multiset of vectors over GF(2) of length n. ops is a list of [op, vec], where op is "+" or "-" and vec is a list of n bits. "+" inserts vec; "-" deletes one copy of vec. Deletes are valid: a vector is deleted only when it is present. Duplicate insertions of the same vector count as one vector for rank purposes.

For each query k in queries, compute the rank over GF(2) of the set of distinct vectors present after processing the first k operations. Return a list of integers, one rank per query, in the same order as queries.

Limits: 1 <= n <= 24; len(ops) <= 2500; len(queries) <= 2500; each vec has length n; each query is an integer between 1 and len(ops). Queries may repeat and are not necessarily sorted. The largest inputs must be handled in about one second.

Worked example:
dynamic_xor_basis_rank_with_deletes(2, [["+", [1, 0]], ["+", [0, 1]], ["-", [1, 0]], ["+", [1, 1]]], [1, 2, 3, 4])
returns [1, 2, 1, 2].
'''

ENTRY = "dynamic_xor_basis_rank_with_deletes"

def brute(n, ops, queries):
    answers = []
    for k in queries:
        counts = {}
        for op, vec in ops[:k]:
            key = tuple(vec)
            if op == "+":
                counts[key] = counts.get(key, 0) + 1
            else:
                counts[key] = counts.get(key, 0) - 1
                if counts[key] == 0:
                    del counts[key]
        basis = {}
        for vec in counts:
            x = 0
            for i, b in enumerate(vec):
                if b:
                    x |= (1 << i)
            while x:
                p = x.bit_length() - 1
                if p in basis:
                    x ^= basis[p]
                else:
                    basis[p] = x
                    break
        answers.append(len(basis))
    return answers

def gen_small(rng):
    cases = [
        (1, [], []),
        (1, [["+", [1]]], [1]),
        (1, [["+", [1]], ["-", [1]]], [1, 2]),
        (2, [["+", [1, 0]], ["+", [1, 0]], ["-", [1, 0]]], [1, 2, 3]),
        (2, [["+", [1, 1]], ["+", [1, 1]], ["-", [1, 1]]], [1, 2, 3]),
        (2, [["+", [1, 0]], ["+", [0, 1]], ["+", [1, 1]]], [1, 2, 3]),
        (3, [["+", [1, 0, 0]], ["+", [0, 1, 0]], ["+", [0, 0, 1]], ["+", [1, 1, 1]]], [4]),
        (3, [["+", [1, 1, 0]], ["+", [1, 0, 1]], ["+", [0, 1, 1]]], [3]),
        (2, [["+", [1, 0]], ["-", [1, 0]], ["+", [1, 0]]], [1, 2, 3]),
        (4, [["+", [1, 0, 0, 0]], ["+", [0, 1, 0, 0]], ["+", [0, 0, 1, 0]], ["+", [0, 0, 0, 1]]], [4]),
        (2, [["+", [1, 0]], ["+", [1, 1]], ["-", [1, 0]], ["-", [1, 1]]], [1, 2, 3, 4]),
        (3, [["+", [1, 1, 1]], ["+", [1, 1, 0]], ["+", [0, 0, 1]]], [1, 2, 3]),
        (2, [["+", [1, 1]], ["+", [1, 0]], ["+", [0, 1]]], [1, 2, 3]),
        (1, [["+", [0]]], [1]),
        (2, [["+", [0, 0]], ["+", [1, 0]]], [1, 2]),
        (3, [["+", [1, 0, 0]], ["+", [1, 0, 0]], ["+", [0, 1, 0]]], [1, 2, 3]),
        (2, [["+", [1, 0]], ["+", [0, 1]], ["-", [0, 1]], ["-", [1, 0]]], [1, 2, 3, 4]),
        (3, [["+", [1, 1, 0]], ["+", [1, 0, 1]], ["+", [0, 1, 1]], ["-", [1, 1, 0]]], [1, 2, 3, 4]),
        (2, [["+", [1, 0]], ["+", [1, 1]], ["-", [1, 1]], ["-", [1, 0]]], [1, 2, 3, 4]),
        (4, [["+", [1, 0, 0, 0]], ["+", [0, 1, 0, 0]], ["+", [0, 0, 1, 0]], ["+", [0, 0, 0, 1]], ["+", [1, 1, 1, 1]]], [5]),
    ]

    for _ in range(20):
        n = rng.randint(1, 3)
        m = rng.randint(0, 6)
        ops = []
        counts = {}
        for _ in range(m):
            if counts and rng.random() < 0.45:
                vec = rng.choice(list(counts.keys()))
                ops.append(["-", list(vec)])
                counts[vec] -= 1
                if counts[vec] == 0:
                    del counts[vec]
            else:
                vec = tuple(rng.randint(0, 1) for _ in range(n))
                ops.append(["+", list(vec)])
                counts[vec] = counts.get(vec, 0) + 1
        if m == 0:
            queries = []
        else:
            queries = [rng.randint(1, m) for _ in range(rng.randint(1, 3))]
        cases.append((n, ops, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 24
        m = 2500
        ops = []
        counts = {}
        for _ in range(m):
            if counts and rng.random() < 0.5:
                vec = rng.choice(list(counts.keys()))
                ops.append(["-", list(vec)])
                counts[vec] -= 1
                if counts[vec] == 0:
                    del counts[vec]
            else:
                vec = tuple(rng.randint(0, 1) for _ in range(n))
                ops.append(["+", list(vec)])
                counts[vec] = counts.get(vec, 0) + 1
        queries = [rng.randint(1, m) for _ in range(2500)]
        cases.append((n, ops, queries))
    return cases
