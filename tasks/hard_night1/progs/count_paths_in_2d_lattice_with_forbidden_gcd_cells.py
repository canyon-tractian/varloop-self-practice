import math

SPEC = '''Count lattice paths from (0,0) to (n,m) using steps (1,0) and (0,1). A lattice point (i,j) is forbidden when gcd(i,j) is in forbidden, where gcd(0,0)=0 and gcd(a,0)=gcd(0,a)=a for a >= 0. The origin is always allowed. Count paths whose every lattice point, including the target, is not forbidden. Return the number of such paths modulo 1000000007.

Signature: count_paths_in_2d_lattice_with_forbidden_gcd_cells(n, m, forbidden)

Rules:
- n and m are nonnegative integers.
- forbidden is a list of distinct positive integers.
- A path is a sequence of n right steps and m up steps.
- The path may not visit a lattice point whose coordinate gcd is in forbidden.
- The origin is not forbidden.
- The answer is the count of valid paths modulo 1000000007.

Input size limits:
- 0 <= n, m <= 1500.
- len(forbidden) <= 50.
- Every forbidden value is a positive integer at most 1500.
- The solution must handle the largest inputs in about one second.

Worked example:
count_paths_in_2d_lattice_with_forbidden_gcd_cells(2, 1, [2]) returns 2.
The valid paths are RUR and URR; RRU visits (2,0), whose gcd is 2.'''

ENTRY = "count_paths_in_2d_lattice_with_forbidden_gcd_cells"

def brute(n, m, forbidden):
    MOD = 1000000007
    banned = set(forbidden)
    count = 0

    def dfs(i, j):
        nonlocal count
        if i == n and j == m:
            count = (count + 1) % MOD
            return
        for di, dj in ((1, 0), (0, 1)):
            ni, nj = i + di, j + dj
            if ni <= n and nj <= m:
                if math.gcd(ni, nj) in banned:
                    continue
                dfs(ni, nj)

    dfs(0, 0)
    return count

def gen_small(rng):
    return [
        (0, 0, []),
        (0, 1, []),
        (1, 0, []),
        (0, 2, []),
        (2, 0, []),
        (1, 1, []),
        (2, 1, []),
        (1, 2, []),
        (2, 2, []),
        (3, 1, []),
        (1, 3, []),
        (3, 2, []),
        (2, 3, []),
        (3, 3, []),
        (4, 1, []),
        (1, 4, []),
        (4, 2, []),
        (2, 4, []),
        (4, 3, []),
        (3, 4, []),
        (2, 1, [2]),
        (2, 1, [1]),
        (2, 1, [3]),
        (2, 2, [2]),
        (2, 2, [1, 2]),
        (3, 2, [2]),
        (3, 2, [3]),
        (3, 3, [3]),
        (4, 2, [2]),
        (4, 2, [4]),
        (2, 2, [1, 2, 3]),
        (3, 3, [1, 2, 3]),
    ]

def gen_large(rng):
    large = []
    for _ in range(3):
        forbidden = rng.sample(list(range(1, 1501)), 50)
        large.append((1500, 1500, forbidden))
    return large
