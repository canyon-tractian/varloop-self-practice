SPEC = '''
sparse_xor_basis_offline_rank_batch(ops, dim)

We work over GF(2). Every vector is a nonnegative integer bitmask with all set bits below dim and at most 4 set bits.

The input ops is a list of operations in order. Each operation is a tuple:
- ("add", mask): insert mask as a new vector. The new vector gets label 0. Vectors are only inserted, never deleted.
- ("flip", index): toggle the label of the index-th inserted vector, where index is 0-based.
- ("query",): ask for the rank over GF(2) of the set of vectors whose labels are currently 1.
- ("conflict",): ask how many inserted vectors are linearly dependent on all previously inserted vectors, in insertion order. A zero vector is dependent on the empty set.

Return a list of integers, one integer for each ("query",) and ("conflict",) operation, in the order they appear.

Input limits: 1 <= dim <= 60; ops length at most 20000; every mask has bits below dim and at most 4 set bits; every flip index refers to an already inserted vector. The solution must handle the largest inputs in about a second.

Worked example:
ops = [("add", 1), ("add", 2), ("add", 3), ("flip", 0), ("query",), ("flip", 1), ("query",), ("conflict",), ("flip", 2), ("query",)]
dim = 2
Returns [1, 2, 1, 2].
'''

ENTRY = "sparse_xor_basis_offline_rank_batch"


def brute(ops, dim):
    vectors = []
    labels = []
    out = []

    def rank_of(items):
        basis = {}
        for v in items:
            x = v
            while x:
                p = x.bit_length() - 1
                if p in basis:
                    x ^= basis[p]
                else:
                    basis[p] = x
                    break
        return len(basis)

    def conflict_count(items):
        basis = {}
        count = 0
        for v in items:
            x = v
            while x:
                p = x.bit_length() - 1
                if p in basis:
                    x ^= basis[p]
                else:
                    basis[p] = x
                    break
            if x == 0:
                count += 1
        return count

    for op in ops:
        kind = op[0]
        if kind == "add":
            vectors.append(op[1])
            labels.append(False)
        elif kind == "flip":
            i = op[1]
            labels[i] = not labels[i]
        elif kind == "query":
            out.append(rank_of([v for v, lab in zip(vectors, labels) if lab]))
        elif kind == "conflict":
            out.append(conflict_count(vectors))
        else:
            raise ValueError("unknown operation")
    return out


def gen_small(rng):
    return [
        ([], 1),
        ([("add", 0)], 1),
        ([("add", 0), ("conflict",)], 1),
        ([("add", 1), ("conflict",)], 1),
        ([("add", 1), ("add", 1), ("conflict",)], 1),
        ([("add", 1), ("add", 2), ("add", 3), ("conflict",)], 2),
        ([("add", 1), ("flip", 0), ("query",)], 2),
        ([("add", 1), ("add", 2), ("flip", 0), ("flip", 1), ("query",)], 2),
        ([("add", 1), ("add", 2), ("add", 3), ("flip", 0), ("flip", 1), ("flip", 2), ("query",)], 2),
        ([("add", 5), ("flip", 0), ("query",)], 3),
        ([("add", 5), ("add", 5), ("flip", 0), ("flip", 1), ("query",)], 3),
        ([("add", 4), ("flip", 0), ("query",)], 3),
        ([("add", 4), ("add", 1), ("flip", 0), ("flip", 1), ("query",)], 3),
        ([("add", 6), ("flip", 0), ("query",)], 3),
        ([("add", 7), ("flip", 0), ("query",)], 3),
        ([("add", 1), ("add", 2), ("add", 4), ("flip", 0), ("flip", 1), ("flip", 2), ("query",)], 3),
        ([("add", 1), ("add", 2), ("add", 3), ("flip", 0), ("flip", 1), ("flip", 2), ("query",), ("conflict",)], 2),
        ([("add", 1), ("flip", 0), ("flip", 0), ("query",)], 2),
        ([("add", 1), ("add", 2), ("flip", 0), ("flip", 0), ("query",)], 2),
        ([("add", 3), ("add", 1), ("add", 2), ("conflict",)], 2),
        ([("add", 3), ("add", 1), ("add", 2), ("flip", 0), ("flip", 1), ("flip", 2), ("query",)], 2),
        ([("add", 5), ("add", 3), ("add", 6), ("conflict",)], 3),
        ([("add", 5), ("add", 3), ("add", 6), ("flip", 0), ("flip", 1), ("flip", 2), ("query",)], 3),
        ([("add", 0), ("add", 0), ("conflict",)], 2),
        ([("add", 1), ("add", 2), ("add", 3), ("add", 0), ("conflict",)], 2),
        ([("add", 1), ("add", 2), ("add", 3), ("flip", 0), ("flip", 1), ("query",), ("conflict",), ("flip", 2), ("query",)], 2),
        ([("add", 1), ("add", 1), ("add", 2), ("flip", 0), ("flip", 1), ("flip", 2), ("query",)], 2),
        ([("add", 2), ("add", 3), ("add", 1), ("flip", 0), ("flip", 1), ("flip", 2), ("query",)], 2),
        ([("add", 4), ("add", 5), ("add", 1), ("flip", 0), ("flip", 1), ("flip", 2), ("query",)], 3),
        ([("add", 5), ("add", 6), ("add", 3), ("flip", 0), ("flip", 1), ("flip", 2), ("query",)], 3),
    ]


def gen_large(rng):
    cases = []
    for _ in range(3):
        dim = 60
        ops = []
        count = 0
        for i in range(14000):
            k = rng.randint(1, 3)
            bits = rng.sample(list(range(dim)), k)
            mask = 0
            for b in bits:
                mask |= 1 << b
            ops.append(("add", mask))
            count += 1
            if i % 6 == 0:
                ops.append(("flip", rng.randrange(count)))
            if i % 8 == 0:
                ops.append(("query",))
            if i % 10 == 0:
                ops.append(("conflict",))
        ops.append(("flip", 0))
        ops.append(("query",))
        ops.append(("conflict",))
        cases.append((ops, dim))
    return cases
