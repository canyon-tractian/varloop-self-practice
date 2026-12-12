import itertools
import random

SPEC = r'''
prefix_xor_zonotope_coordinate_depth(vectors, n)

You are given m vectors v_1,...,v_m over GF(2)^n. Coordinates are numbered 0..n-1 from the least significant bit. A vector is an n-bit integer; bit j is 1 iff coordinate j is 1.

For a prefix i (1 <= i <= m), let V_i be the GF(2)-span of v_1,...,v_i. For a kept coordinate set C subseteq {0,...,n-1}, let pi_C keep only coordinates in C. C is rank-preserving for the prefixes if, for every i, rank(pi_C(V_i)) == rank(V_i).

Return the maximum number of coordinates that can be deleted, i.e. max |{0,...,n-1}\C| over all rank-preserving kept sets C. If m = 0, return n.

Limits: 1 <= n <= 2000, 0 <= m <= 2000, and each vector is an n-bit integer. The solution must handle n = m = 2000 in about one second.

Worked example: vectors=[1,2,3], n=3. Prefix ranks are 1,2,2. Keeping coordinates {0,1} preserves all prefix ranks; keeping only one coordinate cannot preserve prefix 2. Thus one coordinate can be deleted and the answer is 1.
'''

ENTRY = "prefix_xor_zonotope_coordinate_depth"

def brute(vectors, n):
    vectors = [int(v) for v in vectors]

    def rank(vecs):
        basis = {}
        for v in vecs:
            x = int(v)
            while x:
                p = x.bit_length() - 1
                b = basis.get(p)
                if b is None:
                    basis[p] = x
                    break
                x ^= b
        return len(basis)

    original = [rank(vectors[:i]) for i in range(1, len(vectors) + 1)]
    for k in range(0, n + 1):
        for C in itertools.combinations(range(n), k):
            mask = 0
            for j in C:
                mask |= 1 << j
            proj = [v & mask for v in vectors]
            ok = True
            for i in range(1, len(vectors) + 1):
                if rank(proj[:i]) != original[i - 1]:
                    ok = False
                    break
            if ok:
                return n - k
    return n

def gen_small(rng):
    cases = [
        ([], 1),
        ([], 3),
        ([0], 4),
        ([0], 1),
        ([1], 1),
        ([1], 2),
        ([2], 2),
        ([3], 2),
        ([1, 2], 2),
        ([1, 2, 3], 3),
        ([1, 2, 3, 0], 3),
        ([1, 1], 2),
        ([1, 2, 1], 2),
        ([3, 1], 2),
        ([3, 2], 2),
        ([3, 3], 2),
        ([5, 3], 3),
        ([5, 6], 3),
        ([5, 7], 3),
        ([5, 6, 7], 3),
        ([1, 2, 4], 3),
        ([1, 2, 4, 7], 3),
        ([1, 2, 3, 4], 3),
        ([0, 0], 2),
        ([1, 0], 2),
        ([0, 1], 2),
        ([2, 1], 2),
        ([3, 0], 2),
        ([0, 3], 2),
        ([1, 3], 2),
        ([2, 3], 2),
        ([1, 2, 3, 4, 5], 3),
    ]
    for _ in range(15):
        n = rng.randint(1, 4)
        m = rng.randint(0, 5)
        vectors = [rng.getrandbits(n) for _ in range(m)]
        cases.append((vectors, n))
    return cases

def gen_large(rng):
    cases = []
    for k in (500, 1000, 1800):
        n = 2000
        m = 2000
        vectors = [rng.getrandbits(k) for _ in range(m)]
        cases.append((vectors, n))
    return cases
