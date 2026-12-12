SPEC = '''
upper_lower_bitset_rank_difference(bitsets, queries)

You are given several integer bitsets. Bit position p (0-based) of bitset b is set iff (b >> p) & 1 == 1. Let n be the maximum bit length of the bitsets; if every bitset is 0, then n == 0.

Queries are tuples (i, j, m, l, r), where 0 <= i, j, m < len(bitsets) and 0 <= l <= r < n. For each query, consider the candidate positions p in [l, r] that are set in bitset m. Let count_i be the number of those candidates that are also set in bitset i, and let count_j be the number of those candidates that are also set in bitset j. Return a list of integers, one per query, equal to count_i - count_j.

Input limits: 1 <= len(bitsets) <= 6; 0 <= n <= 150000; 0 <= len(queries) <= 150000; l <= r < n; all indices are valid. If all bitsets are zero, n == 0 and queries must be empty. The largest case is len(bitsets) == 6, n == 150000, and len(queries) == 150000, and a correct solution must handle it in about a second.

Worked example:
bitsets = [5, 3]
queries = [(0, 1, 0, 0, 2), (1, 0, 1, 0, 2), (0, 0, 0, 0, 2)]
returns [1, 1, 0]
'''

ENTRY = "upper_lower_bitset_rank_difference"


def brute(bitsets, queries):
    n = 0
    for b in bitsets:
        if b:
            n = max(n, b.bit_length())
    out = []
    for q in queries:
        i, j, m, l, r = q
        count_i = 0
        count_j = 0
        for p in range(l, r + 1):
            if (bitsets[m] >> p) & 1:
                if (bitsets[i] >> p) & 1:
                    count_i += 1
                if (bitsets[j] >> p) & 1:
                    count_j += 1
        out.append(count_i - count_j)
    return out


def gen_small(rng):
    cases = [
        ([0], []),
        ([0, 0, 0], []),
        ([1], [(0, 0, 0, 0, 0)]),
        ([1, 2], [(0, 1, 0, 0, 1), (1, 0, 1, 0, 1), (0, 0, 0, 0, 1)]),
        ([0b101, 0b011], [(0, 1, 0, 0, 2), (1, 0, 1, 0, 2), (0, 1, 1, 0, 2), (0, 0, 0, 0, 2)]),
        ([0b111], [(0, 0, 0, 0, 2)]),
        ([0b111, 0, 0], [(0, 1, 0, 0, 2), (1, 2, 0, 0, 2), (0, 2, 1, 0, 2)]),
        ([0b111, 0b000], [(0, 1, 0, 0, 2), (1, 0, 1, 0, 2), (0, 1, 0, 2, 2)]),
        ([0b101, 0b101], [(0, 1, 0, 0, 2), (0, 0, 1, 0, 2), (1, 1, 0, 0, 2)]),
        ([0b001, 0b010, 0b100], [(0, 1, 2, 0, 2), (1, 2, 0, 0, 2), (2, 0, 1, 0, 2)]),
    ]
    for _ in range(20):
        k = rng.randint(1, 3)
        bitsets = [rng.getrandbits(rng.randint(1, 4)) for _ in range(k)]
        if all(b == 0 for b in bitsets):
            bitsets[0] = 1
        n = max(b.bit_length() for b in bitsets)
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            i = rng.randrange(k)
            j = rng.randrange(k)
            m = rng.randrange(k)
            l = rng.randrange(n)
            r = rng.randint(l, n - 1)
            queries.append((i, j, m, l, r))
        cases.append((bitsets, queries))
    return cases


def gen_large(rng):
    cases = []
    k = 6
    n = 150000
    q = 150000
    for _ in range(3):
        bitsets = []
        for _ in range(k):
            arr = bytearray((n + 7) // 8)
            for p in range(n):
                if rng.random() < 0.5:
                    arr[p >> 3] |= 1 << (p & 7)
            bitsets.append(int.from_bytes(arr, "little"))
        queries = []
        for _ in range(q):
            i = rng.randrange(k)
            j = rng.randrange(k)
            m = rng.randrange(k)
            l = rng.randrange(n)
            r = rng.randint(l, n - 1)
            queries.append((i, j, m, l, r))
        cases.append((bitsets, queries))
    return cases
