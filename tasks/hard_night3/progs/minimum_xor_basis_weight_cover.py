SPEC = '''
minimum_xor_basis_weight_cover(vectors, weights, target, r, m)

You are given n vectors over GF(2)^m, each with a nonnegative integer weight.
Vectors and target are nonnegative integers whose bits are read from bit m-1
(most significant) down to bit 0. Bit i of value v is (v >> i) & 1.

For a candidate xor x, define prefix_match(x, target, m) as the number of
leading bits, starting from bit m-1, on which x and target agree, stopping at
the first mismatch. For example, with m = 4 and target = 0b1000, the value
0b1011 has prefix_match 2.

You may choose any subset of the vectors. The xor of the chosen vectors is the
bitwise xor of their values. Find the minimum total weight of a subset whose
xor has prefix_match at least r. The empty subset is allowed. If no subset
achieves prefix_match at least r, return -1.

Return value: a single integer, the minimum total weight, or -1.

Input limits: 0 <= n <= 250, 0 <= m <= 18, 0 <= r <= m, weights are
nonnegative integers up to 10^9, and every vector fits in m bits. The solution
must handle the largest sizes in about a second.

Worked example:
vectors = [11, 6, 12]
weights = [5, 3, 4]
target = 8
r = 2
m = 4

The first vector alone has xor 11 = 0b1011, whose prefix_match with target
0b1000 is 2, with total weight 5. No subset of weight less than 5 achieves
prefix_match at least 2. Return 5.
'''

ENTRY = "minimum_xor_basis_weight_cover"

def brute(vectors, weights, target, r, m):
    n = len(vectors)
    best = None

    def prefix_match(x):
        c = 0
        for j in range(m):
            bit_x = (x >> (m - 1 - j)) & 1
            bit_t = (target >> (m - 1 - j)) & 1
            if bit_x == bit_t:
                c += 1
            else:
                break
        return c

    for mask in range(1, 1 << n):
        x = 0
        w = 0
        for i in range(n):
            if (mask >> i) & 1:
                x ^= vectors[i]
                w += weights[i]
        if prefix_match(x) >= r:
            if best is None or w < best:
                best = w

    if prefix_match(0) >= r:
        best = 0

    return -1 if best is None else best

def gen_small(rng):
    cases = [
        ([], [], 0, 0, 0),
        ([], [], 0b101, 2, 3),
        ([], [], 0b000, 3, 3),
        ([0b101], [7], 0b100, 2, 3),
        ([0b101], [7], 0b100, 3, 3),
        ([0b101], [7], 0b101, 3, 3),
        ([0b1, 0b1], [5, 5], 0b1, 1, 1),
        ([0b0], [0], 0b00, 0, 2),
        ([0b11], [0], 0b00, 2, 2),
        ([0b101, 0b011], [3, 4], 0b100, 2, 3),
        ([0b111, 0b000, 0b101], [1, 2, 3], 0b111, 3, 3),
        ([0b010, 0b101, 0b111], [9, 9, 9], 0b000, 0, 3),
        ([0b100, 0b010, 0b001], [1, 1, 1], 0b111, 3, 3),
        ([0b110, 0b011], [2, 2], 0b101, 1, 3),
        ([0b000, 0b000], [0, 0], 0b000, 2, 2),
        ([0b111, 0b111], [10, 10], 0b000, 1, 3),
        ([0b001, 0b010, 0b100], [5, 5, 5], 0b111, 3, 3),
        ([0b111, 0b111, 0b111], [1, 1, 1], 0b111, 3, 3),
    ]
    for _ in range(30):
        m = rng.randint(0, 4)
        n = rng.randint(0, 6)
        vectors = [rng.getrandbits(m) for _ in range(n)]
        weights = [rng.randint(0, 20) for _ in range(n)]
        target = rng.getrandbits(m)
        r = rng.randint(0, m)
        cases.append((vectors, weights, target, r, m))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        m = 18
        n = 250
        vectors = [rng.getrandbits(m) for _ in range(n)]
        weights = [rng.randint(1, 10 ** 9) for _ in range(n)]
        target = rng.getrandbits(m)
        r = rng.randint(0, m)
        cases.append((vectors, weights, target, r, m))
    return cases
