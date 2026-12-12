SPEC = '''
maximum_common_subsequence_prefix_xor(A, B, K)

You are given two binary sequences A and B, where every entry is 0 or 1.
A common subsequence is a sequence S that can be obtained by deleting elements
from both A and B without changing the relative order of the remaining elements.

For a sequence S = [s_1, ..., s_m], define its prefix XORs as
p_i = s_1 xor s_2 xor ... xor s_i for i = 1, ..., m.
The total prefix-xor of S is sum_{i=1}^m p_i.

Return the maximum total prefix-xor over all common subsequences S of A and B
such that |S| >= K. If no such common subsequence exists, return -1.

Input limits:
- len(A) <= 80 and len(B) <= 80.
- Every entry of A and B is 0 or 1.
- K is an integer with 0 <= K <= min(len(A), len(B)).
- The solution must handle the largest inputs in about one second.

Worked example:
A = [1, 0, 1]
B = [1, 0, 1]
K = 2
The best common subsequences of length at least 2, such as [1, 0] or [1, 0, 1],
have total prefix-xor 2, so the function returns 2.
'''

ENTRY = "maximum_common_subsequence_prefix_xor"


def brute(A, B, K):
    def is_subsequence(S, T):
        it = iter(T)
        return all(any(x == s for x in it) for s in S)

    def total_prefix_xor(S):
        cur = 0
        total = 0
        for x in S:
            cur ^= x
            total += cur
        return total

    if K < 0 or K > min(len(A), len(B)):
        return -1

    best = None
    for mask in range(1, 1 << len(A)):
        S = [A[i] for i in range(len(A)) if (mask >> i) & 1]
        if len(S) < K:
            continue
        if not is_subsequence(S, B):
            continue
        value = total_prefix_xor(S)
        if best is None or value > best:
            best = value

    if K == 0:
        best = 0

    return -1 if best is None else best


def gen_small(rng):
    tuples = [
        ([], [], 0),
        ([], [0], 0),
        ([1], [1], 1),
        ([1], [0], 1),
        ([0, 1, 0], [1, 0], 2),
        ([1, 1, 1], [1, 1, 1], 3),
        ([1, 0, 1], [1, 0, 1], 2),
        ([0, 0, 0], [0, 0, 0], 2),
        ([1, 0, 1, 0], [0, 1, 0, 1], 2),
        ([1, 1, 0, 0], [0, 0, 1, 1], 2),
        ([1, 0, 1, 0, 1], [1, 0, 1, 0, 1], 3),
        ([1, 1, 1, 1], [1, 1, 1, 1], 4),
        ([1, 0, 0, 1], [0, 1, 0, 1], 2),
        ([1, 1, 0, 1], [1, 0, 1, 1], 3),
        ([0, 1, 1, 0], [1, 1, 0, 0], 2),
        ([1, 0, 1, 1, 0], [0, 1, 1, 0, 1], 3),
        ([1, 1, 1, 0, 0], [0, 0, 1, 1, 1], 3),
        ([0, 1, 0, 1, 0], [1, 0, 1, 0, 1], 2),
        ([1, 0, 1, 0, 1, 0], [0, 1, 0, 1, 0, 1], 3),
        ([1, 1, 0, 1, 0, 1], [1, 0, 1, 0, 1, 1], 4),
        ([0, 0, 1, 1, 0, 0], [1, 1, 0, 0, 1, 1], 2),
        ([1, 0, 0, 0, 1], [1, 0, 0, 0, 1], 2),
        ([1, 1, 1, 0, 0, 0], [0, 0, 0, 1, 1, 1], 3),
        ([1, 0, 1, 0, 1, 0, 1], [1, 0, 1, 0, 1, 0, 1], 4),
        ([1, 0, 1, 0, 1, 0, 1], [0, 1, 0, 1, 0, 1, 0], 4),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 6)
        m = rng.randint(0, 6)
        K = rng.randint(0, min(n, m))
        A = [rng.randint(0, 1) for _ in range(n)]
        B = [rng.randint(0, 1) for _ in range(m)]
        tuples.append((A, B, K))
    return tuples


def gen_large(rng):
    tuples = [
        ([0] * 80, [0] * 80, 40),
        ([1] * 80, [1] * 80, 80),
        ([rng.randint(0, 1) for _ in range(80)], [rng.randint(0, 1) for _ in range(80)], 40),
    ]
    return tuples
