SPEC = '''
Given a list `bitsets` of n nonnegative integers (each a bitset of at most 20 bits) and an integer `threshold`, return the number of unordered pairs (i, j), i < j, such that the Hamming distance between `bitsets[i]` and `bitsets[j]`, i.e. the number of 1 bits in `bitsets[i] ^ bitsets[j]`, is strictly less than `threshold`.

Rules:
- `bitsets` may be empty.
- Indices are compared by position, not by value.
- Duplicate bitsets at different positions form pairs with distance 0.
- If `threshold <= 0`, the answer is 0.
- If `threshold > 20`, every unordered pair counts.
- Input limits: `0 <= n <= 20000`, `0 <= bitset < 2^20`, `0 <= threshold <= 20`.
- The solution must handle `n = 20000`, 20-bit bitsets, and `threshold = 4` in about one second.

Worked example:
`bitsets = [0, 1, 2]`, `threshold = 2`
returns `2`, because pairs `(0, 1)` and `(0, 2)` have distance 1, while pair `(1, 2)` has distance 2.
'''

ENTRY = "bitset_rank_xor_distance_count"

def brute(bitsets, threshold):
    count = 0
    for i in range(len(bitsets)):
        for j in range(i + 1, len(bitsets)):
            if (bitsets[i] ^ bitsets[j]).bit_count() < threshold:
                count += 1
    return count

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 1),
        ([], 20),
        ([0], 0),
        ([0], 1),
        ([7], 20),
        ([0, 0], 0),
        ([0, 0], 1),
        ([1, 1, 1], 1),
        ([0, 1], 1),
        ([0, 1], 2),
        ([0, 1, 2, 3], 2),
        ([0, 1, 2, 3], 3),
        ([0, 1, 2], 20),
        ([5, 5, 5, 5], 1),
        ([0b1010, 0b0101, 0b1111], 2),
        ([0b0001, 0b0010, 0b0100, 0b1000], 2),
        ([0b1111, 0b0000], 5),
        ([0, 2, 4, 6], 2),
        ([3, 6, 9], 3),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        bitsets = [rng.randint(0, 15) for _ in range(n)]
        threshold = rng.randint(0, 5)
        cases.append((bitsets, threshold))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        bitsets = [rng.getrandbits(20) for _ in range(n)]
        threshold = 4
        cases.append((bitsets, threshold))
    return cases
