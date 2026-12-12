SPEC = '''xor_basis_rank_batch(arr, queries): arr is a list of nonnegative integers, each < 2^48. queries is a list of integers t with 0 <= t <= len(arr); queries may repeat and may be out of order. The XOR-basis rank of a list of integers is the dimension over GF(2) of the vector space spanned by the integers, viewed as bit vectors. For each query t, report the rank of arr[:t]. Return a list of integers, one per query, in the same order. Limits: len(arr) <= 100000, len(queries) <= 100001, values < 2^48. The largest cases must be solved in about one second. Worked example: arr=[1, 2, 3, 4], queries=[0, 1, 2, 3, 4] -> [0, 1, 2, 2, 3].'''

ENTRY = "xor_basis_rank_batch"

def brute(arr, queries):
    def rank_basis(vals):
        basis = {}
        for v in vals:
            while v:
                b = v.bit_length() - 1
                bv = basis.get(b, 0)
                if bv:
                    v ^= bv
                else:
                    basis[b] = v
                    break
        return len(basis)

    return [rank_basis(arr[:t]) for t in queries]

def gen_small(rng):
    tuples = [
        ([], [0]),
        ([], []),
        ([0], [0, 1]),
        ([5], [0, 1]),
        ([0, 0, 0], [0, 1, 2, 3]),
        ([1, 2, 3], [0, 1, 2, 3]),
        ([1, 2, 3, 4], [0, 1, 2, 3, 4]),
        ([7, 6, 5, 4], [0, 1, 2, 3, 4]),
        ([1, 1, 2, 2, 3], [0, 1, 2, 3, 4, 5]),
        ([2**47, 2**47, 1], [0, 1, 2, 3]),
        ([2**47 - 1, 2**47 - 1], [0, 1, 2]),
        ([0, 2**47 - 1], [0, 1, 2]),
        ([8, 4, 2, 1], [0, 1, 2, 3, 4]),
        ([9, 3, 10], [0, 1, 2, 3]),
        ([15, 10, 5], [0, 1, 2, 3]),
        ([1, 2, 4, 8, 16], [0, 1, 2, 3, 4, 5]),
        ([0xdeadbeef, 0xdeadbeef, 0x1234], [0, 1, 2, 3]),
        ([2**10, 2**10 + 1], [0, 1, 2]),
        ([2**20, 2**20 + 2**10], [0, 1, 2]),
        ([1, 3, 5, 7, 9], [0, 1, 2, 3, 4, 5]),
        ([0, 1, 0, 2, 0, 3], [0, 1, 2, 3, 4, 5, 6]),
        ([2**5, 2**4, 2**3, 2**2, 2, 1], [0, 1, 2, 3, 4, 5, 6]),
        ([0b1010, 0b0101, 0b1111], [0, 1, 2, 3]),
        ([2**40, 2**40 - 1], [0, 1, 2]),
        ([1, 2**47, 2**47 - 1], [0, 1, 2, 3]),
    ]
    for _ in range(10):
        n = rng.randint(0, 8)
        arr = [rng.getrandbits(rng.randint(1, 6)) for _ in range(n)]
        queries = [rng.randint(0, n) for _ in range(rng.randint(1, 5))]
        tuples.append((arr, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 100000
        arr = [rng.getrandbits(48) for _ in range(n)]
        queries = list(range(0, n + 1))
        tuples.append((arr, queries))
    return tuples
