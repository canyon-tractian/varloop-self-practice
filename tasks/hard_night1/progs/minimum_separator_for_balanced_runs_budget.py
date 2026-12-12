import random

SPEC = '''
minimum_separator_for_balanced_runs_budget(s, b) -> int

Given a binary string s of length n (0 <= n <= 3000), made only of '0' and '1', and an integer b (0 <= b <= 6), partition s into contiguous blocks by placing separators between adjacent positions.

A block is balanced when its first and last characters are equal. The cost of a block is 0 if it is already balanced, otherwise 1, meaning one endpoint bit may be flipped. The total flip cost is the sum of the block costs.

Return the minimum number of separators needed so that the total flip cost is at most b. The number of separators equals the number of blocks minus 1. For the empty string, return 0. Singleton blocks always have cost 0, so a feasible partition always exists.

Input size limits: n <= 3000 and 0 <= b <= 6. The solution must handle the largest sizes in about one second.

Worked example: s = "001", b = 0. One block has cost 1 > 0. The partition "00" | "1" has cost 0, so the answer is 1 separator.
'''

ENTRY = "minimum_separator_for_balanced_runs_budget"

def brute(s, b):
    n = len(s)
    if n == 0:
        return 0

    best_blocks = n

    def rec(start, blocks, cost):
        nonlocal best_blocks
        if start == n:
            if cost <= b and blocks < best_blocks:
                best_blocks = blocks
            return
        for end in range(start + 1, n + 1):
            block = s[start:end]
            block_cost = 0 if block[0] == block[-1] else 1
            if cost + block_cost <= b:
                rec(end, blocks + 1, cost + block_cost)

    rec(0, 0, 0)
    return best_blocks - 1

def gen_small(rng):
    fixed = [
        ("", 0), ("", 2),
        ("0", 0), ("0", 1), ("1", 0), ("1", 1),
        ("00", 0), ("01", 0), ("01", 1), ("10", 0), ("11", 0),
        ("001", 0), ("001", 1), ("010", 0), ("010", 1),
        ("011", 0), ("011", 1), ("0001", 0), ("0001", 1),
        ("0011", 0), ("0101", 0), ("0101", 1), ("0110", 0),
        ("00100", 0), ("00100", 1), ("01001", 0), ("01001", 1),
        ("111000", 0), ("111000", 2),
    ]
    tuples = list(fixed)
    while len(tuples) < 30:
        n = rng.randint(0, 7)
        s = "".join(rng.choice("01") for _ in range(n))
        b = rng.randint(0, 3)
        tuples.append((s, b))
    return tuples

def gen_large(rng):
    n = 3000
    s1 = "0" * n
    s2 = "".join("01"[i % 2] for i in range(n))
    s3 = "".join(rng.choice("01") for _ in range(n))
    return [(s1, 6), (s2, 6), (s3, 6)]
