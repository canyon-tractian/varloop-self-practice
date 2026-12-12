SPEC = '''
prefix_xor_range_count_queries(a, queries)

Given a list of integers `a` and a list of queries `queries`, return a list of integers.

Each query is a tuple `(l, r, target)` meaning: consider every nonempty contiguous subarray `a[i:j+1]` with `l <= i <= j <= r`, compute the bitwise XOR of its elements, and count how many such subarrays have XOR exactly `target`.

Rules:
- Indices are 0-based and inclusive.
- `a` may be empty; then `queries` must be empty and the return value is `[]`.
- Every query is valid: `0 <= l <= r < len(a)`.
- `target` is a nonnegative integer.
- Return one integer per query, in the same order as `queries`.
- Input limits: `0 <= len(a) <= 200000`, `0 <= len(queries) <= 200000`, and all values are nonnegative integers less than `2**20`.
- The solution must handle the largest sizes in about a second.

Worked example:
`a = [4, 7, 5, 2]`
`queries = [(0, 3, 6), (1, 2, 2)]`
Returns `[1, 1]`.
'''

ENTRY = "prefix_xor_range_count_queries"

def brute(a, queries):
    ans = []
    n = len(a)
    for l, r, target in queries:
        count = 0
        for i in range(l, r + 1):
            cur = 0
            for j in range(i, r + 1):
                cur ^= a[j]
                if cur == target:
                    count += 1
        ans.append(count)
    return ans

def gen_small(rng):
    cases = [
        ([], []),
        ([0], [(0, 0, 0)]),
        ([0], [(0, 0, 1)]),
        ([1048575], [(0, 0, 1048575)]),
        ([1, 2, 3], [(0, 2, 0)]),
        ([3, 3], [(0, 1, 0)]),
        ([7, 7, 7], [(0, 2, 7)]),
        ([1, 2, 3, 4], [(0, 3, 0)]),
        ([2, 3, 1, 6], [(0, 3, 0), (1, 2, 2)]),
        ([5, 5, 5, 5], [(0, 3, 0), (0, 3, 5)]),
        ([9, 9, 9, 9, 9], [(0, 4, 9)]),
        ([1, 2, 3, 1, 2, 3], [(0, 5, 0)]),
    ]
    while len(cases) < 30:
        n = rng.randrange(0, 7)
        a = [rng.randrange(0, 8) for _ in range(n)]
        q = rng.randrange(0, 5)
        queries = []
        for _ in range(q):
            if n == 0:
                break
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            queries.append((l, r, rng.randrange(0, 8)))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    n = 200000
    q = 200000
    for _ in range(3):
        a = [rng.randrange(0, 1 << 20) for _ in range(n)]
        queries = []
        for _ in range(q):
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            queries.append((l, r, rng.randrange(0, 1 << 20)))
        cases.append((a, queries))
    return cases
