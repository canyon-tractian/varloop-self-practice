SPEC = '''
lex_min_subsequence_matching_xor_prefix_depth(A, T)

Given a sequence A of n nonnegative integers and a target list T of m integers, find the lexicographically smallest subsequence B of A (preserving order) such that, if p_i is the xor of the first i elements of B, the "prefix-xor depth" of B is the list [depth(p_1), depth(p_2), ..., depth(p_len(B))], and this list equals T.

depth(x) is the number of trailing zero bits in the binary representation of x; depth(0) is defined as 32.

Rules:
- B must be a subsequence of A: choose indices i_1 < ... < i_k and take A[i_1], ..., A[i_k].
- The length of B must equal len(T); otherwise the depth vector cannot equal T.
- Lexicographic order compares the values of B element by element. If one candidate is a prefix of another, the shorter one is smaller.
- Return the list of values of B. Return [] if no such subsequence exists.

Input size limits:
- 0 <= n <= 2000.
- 0 <= len(T) <= 1000.
- Every A[i] is an integer in [0, 2**32 - 1].
- Every T[j] is an integer in [0, 32].
- A correct solution must handle the largest inputs in about a second.

Worked example:
A = [1, 2, 3]
T = [0, 0]
The subsequence [1, 2] has prefix xors 1 and 1 xor 2 = 3. depth(1) = 0 and depth(3) = 0, so its prefix-xor depth vector is [0, 0]. It is lexicographically smaller than the other length-2 subsequences, so the return value is [1, 2].
'''

ENTRY = "lex_min_subsequence_matching_xor_prefix_depth"

def brute(A, T):
    from itertools import combinations

    def depth(x):
        if x == 0:
            return 32
        return (x & -x).bit_length() - 1

    m = len(T)
    best = None
    for idxs in combinations(range(len(A)), m):
        vals = [A[i] for i in idxs]
        x = 0
        ok = True
        for j, v in enumerate(vals):
            x ^= v
            if depth(x) != T[j]:
                ok = False
                break
        if ok:
            if best is None or vals < best:
                best = vals
    return best if best is not None else []

def gen_small(rng):
    fixed = [
        ([], []),
        ([7], []),
        ([7], [0]),
        ([0], [32]),
        ([0], [0]),
        ([1, 2, 3], [0, 0]),
        ([1, 2, 3], [0, 1]),
        ([1, 1], [0, 32]),
        ([2 ** 31], [31]),
        ([2 ** 32 - 1], [0]),
        ([4, 8], [2, 3]),
        ([4, 8], [2, 2]),
        ([8, 4], [3, 2]),
        ([5, 3], [0, 0]),
        ([5, 7], [0, 0]),
        ([6, 3], [1, 0]),
        ([9, 3], [0, 0]),
        ([12, 12], [2, 32]),
        ([0, 1], [32, 0]),
        ([1, 0], [0, 32]),
        ([2, 2, 2], [1, 32, 1]),
        ([3, 1], [0, 1]),
        ([6, 5], [1, 0]),
        ([10, 6], [1, 0]),
        ([7, 8], [0, 3]),
    ]
    cases = list(fixed)
    for _ in range(12):
        n = rng.randint(0, 5)
        m = rng.randint(0, n)
        A = [rng.randint(0, 15) for _ in range(n)]
        T = [rng.randint(0, 4) for _ in range(m)]
        cases.append((A, T))
    return cases

def gen_large(rng):
    return [
        ([0] * 2000, [32] * 1000),
        ([1] * 2000, [0, 32] * 500),
        ([2] * 2000, [1, 32] * 500),
    ]
