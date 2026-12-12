import random
import math
import itertools

SPEC = '''
subsequence_gcd_below_threshold_count(sequence, threshold)

Given a sequence of positive integers `sequence` and a positive integer `threshold`, count all index-ordered subsequences of length at least 2 whose gcd of the endpoint values is strictly below `threshold`.

Rules:
- A subsequence is chosen by increasing indices i_0 < i_1 < ... < i_k, with k >= 1.
- Its endpoint values are `sequence[i_0]` and `sequence[i_k]`.
- The subsequence qualifies iff `gcd(sequence[i_0], sequence[i_k]) < threshold`.
- Return the count modulo 10^9 + 7.
- Empty sequences and sequences of length 1 return 0.
- `gcd` is the usual positive-integer greatest common divisor.

Input size limits:
- 0 <= len(sequence) <= 2000
- 1 <= sequence[i] <= 10^9
- 1 <= threshold <= 10^9
- The largest inputs must be handled in about one second.

Worked example:
- sequence = [6, 10, 15, 4], threshold = 5
- qualifying endpoint pairs and subsequence counts:
  - (0, 1): gcd = 2, count 1
  - (0, 2): gcd = 3, count 2
  - (0, 3): gcd = 2, count 4
  - (1, 2): gcd = 5, count 0
  - (1, 3): gcd = 2, count 2
  - (2, 3): gcd = 1, count 1
- return 10
'''

ENTRY = "subsequence_gcd_below_threshold_count"


def brute(sequence, threshold):
    MOD = 10**9 + 7
    n = len(sequence)
    total = 0
    for size in range(2, n + 1):
        for idxs in itertools.combinations(range(n), size):
            if math.gcd(sequence[idxs[0]], sequence[idxs[-1]]) < threshold:
                total = (total + 1) % MOD
    return total


def gen_small(rng):
    tuples = [
        ([], 5),
        ([7], 5),
        ([5], 1),
        ([1, 1], 2),
        ([2, 4, 8], 3),
        ([6, 10, 15, 4], 5),
        ([12, 18, 24], 6),
        ([9, 15], 3),
        ([9, 15], 4),
        ([1, 2, 3, 4, 5], 1),
        ([100, 200], 100),
        ([100, 200], 101),
        ([7, 7, 7], 7),
        ([7, 7, 7], 8),
        ([2, 2, 2, 2], 3),
        ([6, 9, 12, 15], 3),
        ([8, 12, 18], 5),
        ([20, 30, 45], 5),
        ([14, 21, 35], 7),
        ([14, 21, 35], 8),
        ([3, 6, 9, 12], 4),
        ([5, 10, 15, 20], 6),
        ([4, 6, 9], 5),
        ([2, 4, 6, 8, 10], 3),
        ([1, 1, 1, 1, 1, 1], 2),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 6)
        seq = [rng.randint(1, 12) for _ in range(n)]
        t = rng.randint(1, 10)
        tuples.append((seq, t))
    return tuples[:30]


def gen_large(rng):
    seq1 = [rng.randint(1, 10**9) for _ in range(2000)]
    seq2 = [rng.randint(1, 10**9) for _ in range(2000)]
    seq3 = [(2 ** (i % 20)) * rng.randint(1, 7) for i in range(2000)]
    return [
        (seq1, 1000),
        (seq2, 10**9),
        (seq3, 100),
    ]
