SPEC = '''
kth_lex_xor_basis_sequence(operations, k)

operations is a list of operations. Each operation is a tuple ("insert", x) or ("delete", x).
x is an integer with 0 <= x < 2^64. The set S starts empty.
- ("insert", x) adds x to S if it is absent.
- ("delete", x) removes x from S if it is present; otherwise it does nothing.

For a nonnegative integer y, its highest set bit position is msb(y) = y.bit_length() - 1.
The xor basis of S is built as follows: basis[i] is initially 0 for i in 0..63. For each x in S, reduce x by the current basis: while x != 0, let i = msb(x); if basis[i] == 0, set basis[i] = x and stop; otherwise set x = x XOR basis[i]. After all elements are processed, the nonzero basis[i] are the basis vectors.
The xor key of basis vector basis[i] is i.
The xor keys of S are the sorted list [i for i in 0..63 if basis[i] != 0].

Return the kth smallest xor key, using 1-based indexing. If k is not between 1 and the number of xor keys, return -1.

Limits: len(operations) <= 100000; 0 <= x < 2^64; 1 <= k <= 64. The solution must handle the largest sizes in about a second.

Worked example:
operations = [("insert", 12), ("insert", 8), ("insert", 1)]
k = 2
The basis has keys {0, 2, 3}; the second smallest key is 2, so return 2.
'''

ENTRY = "kth_lex_xor_basis_sequence"

def brute(operations, k):
    S = set()
    for op in operations:
        if op[0] == "insert":
            S.add(op[1])
        elif op[0] == "delete":
            S.discard(op[1])
        else:
            raise ValueError("unknown operation")

    basis = [0] * 64
    for x in S:
        y = x
        while y:
            i = y.bit_length() - 1
            if basis[i] == 0:
                basis[i] = y
                break
            y ^= basis[i]

    keys = [i for i, b in enumerate(basis) if b != 0]
    if k < 1 or k > len(keys):
        return -1
    return keys[k - 1]

def gen_small(rng):
    return [
        ([], 1),
        ([("insert", 0)], 1),
        ([("insert", 1)], 1),
        ([("insert", 2)], 1),
        ([("insert", 4)], 1),
        ([("insert", 8)], 1),
        ([("insert", 3)], 1),
        ([("insert", 3), ("insert", 5)], 1),
        ([("insert", 3), ("insert", 5)], 2),
        ([("insert", 6)], 1),
        ([("insert", 6), ("insert", 3)], 1),
        ([("insert", 12), ("insert", 8)], 1),
        ([("insert", 1), ("delete", 1)], 1),
        ([("delete", 5)], 1),
        ([("insert", 7), ("insert", 7), ("delete", 7)], 1),
        ([("insert", 2 ** 64 - 1)], 1),
        ([("insert", 1)], 2),
        ([("insert", 1), ("insert", 2), ("insert", 4), ("insert", 8)], 4),
        ([("insert", 1), ("insert", 2), ("insert", 4), ("insert", 8)], 5),
        ([("insert", 9), ("insert", 6)], 1),
        ([("insert", 10), ("insert", 5)], 1),
        ([("insert", 12), ("insert", 4)], 1),
        ([("insert", 14), ("insert", 6)], 1),
        ([("insert", 15)], 1),
        ([("insert", 15), ("insert", 1)], 1),
        ([("insert", 15), ("insert", 2)], 1),
        ([("insert", 15), ("insert", 4)], 1),
        ([("insert", 15), ("insert", 8)], 1),
        ([("insert", 0), ("insert", 1), ("delete", 1)], 1),
        ([("insert", 2 ** 63), ("insert", 2 ** 63 - 1)], 1),
    ]

def gen_large(rng):
    result = []
    for _ in range(3):
        ops = []
        for _ in range(100000):
            if rng.random() < 0.5:
                ops.append(("insert", rng.getrandbits(64)))
            else:
                ops.append(("delete", rng.getrandbits(64)))
        k = rng.randint(1, 64)
        result.append((ops, k))
    return result
