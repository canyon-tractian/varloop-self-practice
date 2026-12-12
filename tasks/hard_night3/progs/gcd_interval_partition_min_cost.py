import math
import random

SPEC = '''
gcd_interval_partition_min_cost(n, k)

Partition the consecutive integer interval [1, n] into exactly k nonempty consecutive blocks.
For a block (l, r), its cost is (r - l + 1) * gcd(l, r), where gcd is the greatest common divisor.
The total cost is the sum of block costs. Return the minimum possible total cost.

Rules:
- n and k are integers.
- If n == 0 and k == 0, return 0.
- If k > n or k < 0, return None.
- If n > 0 and k == 0, return None.
- Blocks must be nonempty, consecutive, and cover [1, n] exactly once.
- gcd(l, r) uses the usual positive-integer gcd.

Input size limits:
- 0 <= n <= 300
- 0 <= k <= n
- The largest cases must be solved in about one second.

Worked example:
gcd_interval_partition_min_cost(3, 2) == 3
Reason: the best partition is [1][2, 3], with cost 1 * gcd(1, 1) + 2 * gcd(2, 3) = 1 + 2 * 1 = 3.
'''

ENTRY = "gcd_interval_partition_min_cost"


def brute(n, k):
    if k < 0:
        return None
    if n == 0:
        return 0 if k == 0 else None
    if k == 0 or k > n:
        return None

    def rec(start, blocks_left):
        if blocks_left == 0:
            return 0 if start == n + 1 else None
        best = None
        for end in range(start, n + 1):
            block_cost = (end - start + 1) * math.gcd(start, end)
            rest = rec(end + 1, blocks_left - 1)
            if rest is None:
                continue
            total = block_cost + rest
            if best is None or total < best:
                best = total
        return best

    return rec(1, k)


def gen_small(rng):
    cases = [
        (0, 0), (0, 1), (1, 1), (1, 2), (2, 1), (2, 2), (3, 1), (3, 2),
        (3, 3), (4, 1), (4, 2), (4, 3), (4, 4), (5, 2), (5, 3), (5, 5),
        (6, 2), (6, 3), (6, 4), (6, 6), (7, 3), (7, 4), (8, 2), (8, 3),
        (8, 4), (9, 3), (9, 5), (9, 9), (10, 4), (10, 5),
    ]
    for _ in range(8):
        n = rng.randint(0, 7)
        k = rng.randint(0, n + 1)
        cases.append((n, k))
    return cases


def gen_large(rng):
    return [(300, 150), (260, 130), (220, 110)]
