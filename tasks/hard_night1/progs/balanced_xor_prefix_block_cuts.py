SPEC = '''balanced_xor_prefix_block_cuts(a, p)

You are given a list a of n nonnegative integers and a list p of length n + 1. p[0] is ignored. For each block that ends at 1-based position j (1 <= j <= n), the xor of that block must equal p[j].

Count the number of partitions of a into consecutive nonempty blocks such that every block satisfies this condition. Return the count modulo 1,000,000,007. If a is empty, return 1.

Input limits: 0 <= n <= 200000; every value in a and every p[j] for j >= 1 is in [0, 2^31 - 1]; p[0] is arbitrary and ignored. The solution must handle the largest sizes in about one second.

Worked example: a = [0, 0], p = [0, 0, 0]. The valid partitions are [0, 0] and [0], [0], so the return value is 2.'''

ENTRY = "balanced_xor_prefix_block_cuts"

def brute(a, p):
    MOD = 1_000_000_007
    n = len(a)
    if n == 0:
        return 1

    def rec(i):
        if i == n:
            return 1
        total = 0
        cur = 0
        for j in range(i, n):
            cur ^= a[j]
            end = j + 1
            if cur == p[end]:
                total += rec(end)
        return total

    return rec(0) % MOD

def gen_small(rng):
    cases = [
        ([], [0]),
        ([0], [0, 0]),
        ([0], [0, 1]),
        ([0, 0], [0, 0, 0]),
        ([0, 0], [0, 1, 0]),
        ([1, 1], [0, 1, 0]),
        ([1, 2, 3], [0, 1, 2, 3]),
        ([1, 2, 3], [0, 1, 3, 0]),
        ([5, 5, 5], [0, 5, 5, 5]),
        ([9, 9, 9, 9], [0, 9, 9, 9, 9]),
        ([3, 1, 2, 1], [0, 3, 2, 0, 3]),
        ([2**31 - 1], [0, 2**31 - 1]),
        ([2**31 - 1, 2**31 - 1], [0, 2**31 - 1, 0]),
        ([2**31 - 1, 2**31 - 1, 2**31 - 1], [0, 2**31 - 1, 0, 2**31 - 1]),
        ([7, 7, 7, 7, 7], [0, 7, 7, 7, 7, 7]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        a = [rng.randint(0, 7) for _ in range(n)]
        p = [rng.randint(0, 7) for _ in range(n + 1)]
        cases.append((a, p))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(0, 2**31 - 1) for _ in range(n)]
        p = [0] + [rng.randint(0, 2**31 - 1) for _ in range(n)]
        cases.append((a, p))
    return cases
