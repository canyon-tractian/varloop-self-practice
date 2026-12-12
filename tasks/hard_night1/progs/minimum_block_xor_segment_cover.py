SPEC = '''minimum_block_xor_segment_cover(a, parity)

Given an integer array `a`, partition it into consecutive nonempty blocks. Every block must satisfy two conditions:

1. The XOR of all elements in the block is 0.
2. The length of the block has the fixed parity given by `parity`: `0` means even length, `1` means odd length.

The cost of a partition is the number of blocks. Return the minimum possible number of blocks over all valid partitions of `a`. Return `0` for the empty array. Return `-1` if no valid partition exists.

Input limits: `0 <= len(a) <= 200000`, `0 <= a[i] < 2**31`, and `parity` is either `0` or `1`. The solution must handle the largest sizes in about a second.

Worked example: `minimum_block_xor_segment_cover([1, 2, 3, 0], 1) == 2`. One optimal partition is `[1, 2, 3]` (XOR `1 ^ 2 ^ 3 = 0`, length `3`, odd) followed by `[0]` (XOR `0`, length `1`, odd).'''

ENTRY = "minimum_block_xor_segment_cover"

def brute(a, parity):
    n = len(a)
    if n == 0:
        return 0
    pref = [0]
    for x in a:
        pref.append(pref[-1] ^ x)
    INF = 10 ** 9
    dp = [INF] * (n + 1)
    dp[0] = 0
    for j in range(1, n + 1):
        best = INF
        for i in range(j):
            if (j - i) % 2 != parity:
                continue
            if (pref[j] ^ pref[i]) != 0:
                continue
            if dp[i] != INF:
                best = min(best, dp[i] + 1)
        dp[j] = best
    return -1 if dp[n] == INF else dp[n]

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 1),
        ([0], 0),
        ([0], 1),
        ([1], 1),
        ([0, 0], 0),
        ([0, 0], 1),
        ([1, 1], 0),
        ([1, 1], 1),
        ([1, 2, 3, 0], 1),
        ([1, 2, 3, 0], 0),
        ([2 ** 31 - 1, 2 ** 31 - 1], 0),
        ([2 ** 31 - 1, 2 ** 31 - 1], 1),
        ([0, 0, 0, 0], 1),
        ([0] * 7, 1),
        ([0] * 6, 0),
        ([1, 1, 1, 1], 0),
        ([1, 1, 1, 1], 1),
        ([0, 1, 1, 0], 1),
        ([2, 3, 1, 0], 1),
        ([2, 3, 1, 0], 0),
    ]
    while len(cases) < 28:
        n = rng.randint(0, 7)
        a = [rng.randint(0, 7) for _ in range(n)]
        cases.append((a, rng.randint(0, 1)))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(0, 2 ** 31 - 1) for _ in range(n)]
        cases.append((a, rng.randint(0, 1)))
    return cases
