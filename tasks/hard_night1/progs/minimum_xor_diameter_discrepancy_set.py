import random
import itertools
import collections

SPEC = '''
minimum_xor_diameter_discrepancy_set(vectors, r)

You are given a multiset `vectors` of binary vectors over GF(2). Every vector has the same length n. `r` is an integer with 0 <= r <= n. The residue class of a vector is the integer formed by its first r bits; if r = 0, all vectors are in residue class 0.

For a subset S of indices, let V_c be the chosen vectors in residue class c. If |V_c| >= 2, the xor diameter of that class is the maximum Hamming distance between any two chosen vectors in c; otherwise it is 0. The internal xor diameter of S is the maximum of these class diameters.

A subset S is feasible iff every residue class that occurs in the input has at least two chosen vectors. Among feasible subsets, choose one with minimal internal xor diameter; among those, minimal cardinality; among those, the lexicographically smallest sorted list of indices. Return that list of indices in increasing order. Return [] if no feasible subset exists.

Input size limits: 0 <= n <= 64, 0 <= m <= 200, 0 <= r <= n, where m = len(vectors), and each vector has length n. The solution must handle the largest sizes in about a second.

Worked example: vectors = [[0,0,0], [0,1,1], [1,0,0], [1,1,1], [0,1,0]], r = 1. Residue classes are the first bit: class 0 contains indices 0,1,4; class 1 contains indices 2,3. The class-1 pair has xor distance 2, so the internal diameter is at least 2. Choosing indices [0,1,2,3] gives class 0 vectors 000 and 011 (distance 2) and class 1 vectors 100 and 111 (distance 2), internal diameter 2, size 4, and lexicographically smallest. Return [0,1,2,3].
'''

ENTRY = "minimum_xor_diameter_discrepancy_set"

def brute(vectors, r):
    m = len(vectors)
    if m == 0:
        return []
    n = len(vectors[0])

    def residue(v):
        value = 0
        for bit in v[:r]:
            value = (value << 1) | bit
        return value

    residues = [residue(v) for v in vectors]
    input_counts = collections.Counter(residues)
    if any(count < 2 for count in input_counts.values()):
        return []

    best = None
    for size in range(0, m + 1):
        for idxs in itertools.combinations(range(m), size):
            chosen_counts = collections.Counter(residues[i] for i in idxs)
            if any(chosen_counts[c] < 2 for c in input_counts):
                continue
            groups = {}
            for i in idxs:
                groups.setdefault(residues[i], []).append(vectors[i])
            diameter = 0
            for c, vs in groups.items():
                if len(vs) < 2:
                    continue
                class_diameter = 0
                for a in range(len(vs)):
                    for b in range(a + 1, len(vs)):
                        distance = sum(1 for x, y in zip(vs[a], vs[b]) if x != y)
                        if distance > class_diameter:
                            class_diameter = distance
                if class_diameter > diameter:
                    diameter = class_diameter
            key = (diameter, size, idxs)
            if best is None or key < best:
                best = key
    if best is None:
        return []
    return list(best[2])

def gen_small(rng):
    cases = [
        ([], 0),
        ([[0]], 0),
        ([[0], [1]], 0),
        ([[0, 0], [1, 1]], 1),
        ([[0, 0], [0, 1], [1, 0], [1, 1]], 1),
        ([[0, 0], [1, 1], [0, 1], [1, 0]], 1),
        ([[0, 0], [0, 1], [1, 0], [1, 1], [0, 1]], 1),
        ([[0, 0, 0], [0, 0, 1], [1, 1, 1], [1, 1, 0]], 2),
        ([[1, 1, 1, 1], [0, 0, 0, 0], [1, 0, 1, 0], [0, 1, 0, 1]], 2),
        ([[0, 1, 0, 1], [0, 1, 1, 0], [1, 0, 0, 1], [1, 0, 1, 1]], 3),
        ([[0, 0], [0, 0], [1, 1], [1, 1]], 1),
        ([[0, 1], [1, 0], [0, 1], [1, 0]], 1),
    ]
    for _ in range(24):
        n = rng.randint(1, 3)
        m = rng.randint(0, 7)
        r = rng.randint(0, n)
        vectors = [[rng.randint(0, 1) for _ in range(n)] for _ in range(m)]
        cases.append((vectors, r))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 64
        m = 200
        r = 4
        vectors = []
        for i in range(m):
            residue = i % (1 << r)
            vector = [(residue >> (r - 1 - j)) & 1 for j in range(r)]
            vector.extend(rng.randint(0, 1) for _ in range(n - r))
            vectors.append(vector)
        cases.append((vectors, r))
    return cases
