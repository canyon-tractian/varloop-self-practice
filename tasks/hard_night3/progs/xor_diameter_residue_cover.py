SPEC = '''
xor_diameter_residue_cover(vectors, modulus, required)

You are given a list of nonnegative integer vectors, a modulus m >= 2, and a list of required residues. Each vector v has residue v % m. The xor diameter of a nonempty subset S is max(u ^ v for u, v in S, u != v); a singleton has xor diameter 0.

Return the minimum xor diameter over all nonempty subsets S of vectors such that {v % m for v in S} includes every residue in required. Return -1 if no nonempty subset can cover required.

Input limits: 1 <= len(vectors) <= 4000, 2 <= modulus <= 8, 0 <= v < 2^24, and required is a subset of {0, ..., modulus - 1}. The solution must handle the largest sizes in about a second.

Worked example:
xor_diameter_residue_cover([1, 2, 3, 4], 2, [0, 1]) == 1
'''

ENTRY = "xor_diameter_residue_cover"

def brute(vectors, modulus, required):
    req = set(required)
    n = len(vectors)
    best = None
    for mask in range(1, 1 << n):
        vals = [vectors[i] for i in range(n) if (mask >> i) & 1]
        residues = {v % modulus for v in vals}
        if not req.issubset(residues):
            continue
        diameter = 0
        for i in range(len(vals)):
            for j in range(i + 1, len(vals)):
                x = vals[i] ^ vals[j]
                if x > diameter:
                    diameter = x
        if best is None or diameter < best:
            best = diameter
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        ([], 2, []),
        ([], 2, [0]),
        ([0], 2, [0]),
        ([0], 2, [1]),
        ([5], 3, [2]),
        ([7], 2, [1]),
        ([8], 4, [0]),
        ([1, 2, 3, 4], 2, [0, 1]),
        ([1, 2, 3, 4], 2, [0]),
        ([1, 3], 2, [1]),
        ([2, 4], 2, [0]),
        ([1, 2], 2, [0, 1]),
        ([3, 4], 2, [0, 1]),
        ([5, 6], 2, [0, 1]),
        ([6, 9], 2, [0, 1]),
        ([0, 1, 2, 3], 2, [0, 1]),
        ([0, 2, 4, 6], 2, [0]),
        ([1, 3, 5, 7], 2, [1]),
        ([1, 2, 4, 8], 2, [0, 1]),
        ([2, 3, 6, 7], 2, [0, 1]),
        ([1, 4, 5, 8], 2, [0, 1]),
        ([2, 3, 5, 6], 2, [0, 1]),
        ([1, 2, 3, 4, 5], 2, [0, 1]),
        ([1, 2, 3, 4, 5, 6], 2, [0, 1]),
        ([1, 2, 3, 4, 5, 6, 7], 2, [0, 1]),
    ]
    for _ in range(12):
        n = rng.randint(1, 6)
        m = rng.choice([2, 3, 4])
        vectors = [rng.randint(0, 15) for _ in range(n)]
        k = rng.randint(1, m)
        req = sorted(rng.sample(range(m), k))
        cases.append((vectors, m, req))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        high = rng.randint(0, (1 << 20) - 1) << 2
        vectors = []
        for i in range(4000):
            low = i if i < 4 else rng.randint(0, 3)
            vectors.append(high | low)
        cases.append((vectors, 4, [0, 1, 2, 3]))
    return cases
