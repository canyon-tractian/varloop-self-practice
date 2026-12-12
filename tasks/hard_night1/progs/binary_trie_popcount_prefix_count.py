SPEC = '''
binary_trie_popcount_prefix_count(n, prefix_counts, updates, thresholds)

You are given a binary trie of depth n. A prefix is a length-n bit string. Let popcount(x) be the number of 1 bits in x.

prefix_counts is a list of length n + 1 of 0/1 integers. prefix_counts[k] == 1 means every length-n bit string with popcount k is selected; otherwise it is not selected.

updates is a list of integers x_i with 0 <= x_i < 2^n. Maintain b = 0. For each update in order, set b = b XOR x_i.

For every selected bit string p of length n, compute q = p XOR b and let s = popcount(q). For each threshold t in thresholds, count how many selected p have s <= t.

Return a list of integers, one per threshold in the same order: the number of selected p whose popcount(p XOR b) is at most that threshold.

Rules:
- n is an integer with 0 <= n <= 30.
- prefix_counts has exactly n + 1 entries, each 0 or 1.
- updates may be empty; each x satisfies 0 <= x < 2^n.
- thresholds may be empty; each threshold is an integer with -1 <= t <= n + 1. A negative threshold counts nothing.
- Return exactly a list of integers.
- The solution must handle n = 30, updates of length up to 500, and thresholds of length up to 40 in about one second.

Worked example:
binary_trie_popcount_prefix_count(2, [1, 1, 1], [1], [0, 1, 2])
b = 0 XOR 1 = 1. Selected p are 00, 01, 10, 11. p XOR b is 01, 00, 11, 10, with popcounts 1, 0, 2, 1. Counts with popcount <= 0, <= 1, <= 2 are 1, 3, 4. Return [1, 3, 4].
'''

ENTRY = "binary_trie_popcount_prefix_count"

def brute(n, prefix_counts, updates, thresholds):
    b = 0
    for x in updates:
        b ^= x
    ans = [0] * len(thresholds)
    for p in range(1 << n):
        if not prefix_counts[bin(p).count('1')]:
            continue
        s = bin(p ^ b).count('1')
        for i, t in enumerate(thresholds):
            if s <= t:
                ans[i] += 1
    return ans

def gen_small(rng):
    cases = [
        (0, [1], [], [0]),
        (0, [0], [], [0]),
        (1, [1, 1], [], [0, 1, 2]),
        (1, [1, 0], [], [0, 1]),
        (1, [0, 1], [], [0, 1]),
        (2, [1, 1, 1], [], [0, 1, 2, 3]),
        (2, [1, 0, 1], [], [0, 1, 2]),
        (2, [0, 1, 0], [], [0, 1, 2]),
        (3, [1, 0, 0, 1], [], [0, 1, 2, 3]),
        (3, [0, 0, 0, 0], [], [0, 1, 2, 3]),
        (3, [1, 1, 1, 1], [], [0, 1, 2, 3]),
        (2, [1, 1, 1], [1], [0, 1, 2]),
        (2, [1, 1, 1], [2], [0, 1, 2]),
        (2, [1, 1, 1], [1, 2], [0, 1, 2]),
        (2, [1, 1, 1], [3, 3], [0, 1, 2]),
        (3, [1, 1, 1, 1], [1, 2, 4], [0, 1, 2, 3]),
        (3, [1, 0, 1, 0], [5], [0, 1, 2, 3]),
        (4, [1, 0, 1, 0, 1], [9, 6], [0, 2, 4]),
        (4, [1, 1, 1, 1, 1], [], []),
        (4, [1, 1, 1, 1, 1], [15], [0]),
        (4, [1, 1, 1, 1, 1], [15], [4]),
        (4, [1, 1, 1, 1, 1], [15], [5]),
        (5, [1, 0, 1, 0, 1, 0], [7, 8], [0, 1, 2, 3, 4, 5]),
        (5, [0, 1, 0, 1, 0, 1], [31], [0, 5]),
        (2, [1, 1, 1], [1, 1], [0, 1, 2]),
    ]
    for _ in range(12):
        n = rng.randrange(0, 6)
        pc = [rng.randrange(0, 2) for _ in range(n + 1)]
        updates = [rng.randrange(0, 1 << n) for _ in range(rng.randrange(0, 4))]
        thresholds = [rng.randrange(-1, n + 2) for _ in range(rng.randrange(0, 5))]
        cases.append((n, pc, updates, thresholds))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 30
        pc = [rng.randrange(0, 2) for _ in range(n + 1)]
        updates = [rng.randrange(0, 1 << n) for _ in range(rng.randrange(50, 501))]
        thresholds = [rng.randrange(-1, n + 2) for _ in range(rng.randrange(20, 41))]
        cases.append((n, pc, updates, thresholds))
    return cases
