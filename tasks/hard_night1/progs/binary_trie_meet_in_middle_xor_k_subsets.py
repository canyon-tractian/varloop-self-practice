import itertools

SPEC = '''
binary_trie_meet_in_middle_xor_k_subsets(values, weights, k, bits, target_prefix, prefix_len, max_hamming, max_weight) -> int

You are given n items with distinct indices 0..n-1. Each item i has a nonnegative integer value values[i] in [0, 2^bits - 1] and a nonnegative integer weight weights[i]. Choose exactly k items.

Return the number of k-element subsets S of indices such that both conditions hold:

1. sum(weights[i] for i in S) <= max_weight.
2. Let z = xor of values[i] for i in S. The subset is accepted if z == 0, or if the top prefix_len bits of z are within max_hamming Hamming distance of target_prefix.

Definitions:
- The top prefix_len bits of z are (z >> (bits - prefix_len)).
- Hamming distance between two prefix_len-bit integers a and b is the number of positions where a and b differ, equivalently popcount(a ^ b).
- The empty subset has xor 0 and weight 0.
- Duplicate values still represent distinct items and are counted separately.

Input limits:
- 0 <= n <= 34.
- 0 <= k <= n.
- bits is between 1 and 8.
- prefix_len is between 1 and bits.
- max_hamming is between 0 and prefix_len.
- target_prefix is between 0 and 2^prefix_len - 1.
- weights[i] are 0 or 1.
- max_weight is between 0 and 4.
- The solution must handle the largest sizes in about a second.

Worked example:
binary_trie_meet_in_middle_xor_k_subsets([1, 2, 3], [0, 0, 0], 2, 4, 0, 2, 0, 0)
returns 3.
The accepted pairs are (0, 1), (0, 2), and (1, 2): their xors are 3, 2, and 1, whose top 2 bits are all 0, matching target_prefix 0 with max_hamming 0.
'''

ENTRY = "binary_trie_meet_in_middle_xor_k_subsets"

def brute(values, weights, k, bits, target_prefix, prefix_len, max_hamming, max_weight):
    from itertools import combinations
    n = len(values)
    if k < 0 or k > n:
        return 0
    answer = 0
    shift = bits - prefix_len
    for idxs in combinations(range(n), k):
        total_weight = 0
        z = 0
        for i in idxs:
            total_weight += weights[i]
            z ^= values[i]
        if total_weight > max_weight:
            continue
        if z == 0:
            answer += 1
            continue
        prefix = z >> shift
        if bin(prefix ^ target_prefix).count('1') <= max_hamming:
            answer += 1
    return answer

def gen_small(rng):
    return [
        ([], [], 0, 4, 0, 2, 1, 0),
        ([7], [1], 0, 4, 0, 2, 1, 5),
        ([7], [1], 1, 4, 0, 2, 1, 5),
        ([7], [1], 1, 4, 3, 2, 0, 5),
        ([7], [1], 1, 4, 1, 2, 0, 5),
        ([0, 0], [0, 0], 2, 4, 0, 2, 0, 0),
        ([0, 0], [0, 0], 1, 4, 0, 2, 0, 0),
        ([5, 5, 5], [1, 1, 1], 2, 4, 0, 2, 0, 1),
        ([5, 5, 5], [1, 1, 1], 2, 4, 0, 2, 0, 2),
        ([1, 2, 4, 8], [1, 1, 1, 1], 2, 4, 0, 2, 0, 2),
        ([1, 2, 4, 8], [1, 1, 1, 1], 2, 4, 1, 2, 1, 2),
        ([1, 2, 4, 8], [1, 1, 1, 1], 4, 4, 0, 2, 0, 4),
        ([1, 2, 3], [0, 0, 0], 3, 4, 0, 2, 2, 0),
        ([1, 2, 3], [0, 0, 0], 2, 4, 0, 2, 0, 0),
        ([9, 9, 9, 9], [0, 0, 0, 0], 4, 4, 2, 2, 0, 0),
        ([9, 9, 9, 9], [0, 0, 0, 0], 2, 4, 2, 2, 0, 0),
        ([9, 9, 9, 9], [0, 0, 0, 0], 3, 4, 2, 2, 0, 0),
        ([15], [0], 1, 4, 3, 2, 0, 0),
        ([15], [0], 1, 4, 0, 2, 0, 0),
        ([15, 15], [0, 0], 2, 4, 3, 2, 0, 0),
        ([15, 15], [0, 0], 1, 4, 3, 2, 0, 0),
        ([1, 2, 3, 4], [0, 0, 0, 0], 2, 4, 0, 4, 0, 0),
        ([1, 2, 3, 4], [0, 0, 0, 0], 2, 4, 3, 4, 0, 0),
        ([1, 2, 3, 4], [0, 0, 0, 0], 2, 4, 3, 4, 1, 0),
        ([1, 2, 3, 4], [0, 0, 0, 0], 2, 4, 0, 4, 2, 0),
        ([1, 2, 3, 4], [0, 0, 0, 0], 2, 4, 0, 4, 4, 0),
        ([1, 2, 3, 4], [1, 1, 1, 1], 2, 4, 0, 4, 4, 1),
        ([1, 2, 3, 4], [1, 1, 1, 1], 2, 4, 0, 4, 4, 2),
        ([1, 2, 3, 4], [1, 1, 1, 1], 2, 4, 0, 4, 4, 1),
        ([7, 7, 7, 7, 7], [1, 1, 1, 1, 1], 5, 4, 1, 2, 2, 5),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 34
        k = 17
        bits = 8
        prefix_len = 2
        max_hamming = 1
        max_weight = 4
        values = [rng.randrange(0, 1 << bits) for _ in range(n)]
        weights = [1] * 12 + [0] * (n - 12)
        rng.shuffle(weights)
        target_prefix = rng.randrange(0, 1 << prefix_len)
        cases.append((values, weights, k, bits, target_prefix, prefix_len, max_hamming, max_weight))
    return cases
