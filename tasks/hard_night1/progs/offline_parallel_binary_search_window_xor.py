SPEC = '''
offline_parallel_binary_search_window_xor(a, queries)

Given a list `a` of integers and a list `queries` of `[w, t]` pairs, determine for each query whether there exists a contiguous window of length `w` whose bitwise XOR is strictly below `t`.

Return a list of booleans, one per query, in the same order. A query is `True` iff at least one window starting at index `i` with `0 <= i <= len(a) - w` has `xor(a[i:i+w]) < t`; otherwise it is `False`.

Rules:
- `a` may be empty.
- `queries` may be empty.
- `w` is a positive integer. If `w > len(a)`, the answer for that query is `False`.
- XOR is the usual bitwise XOR of the selected elements.
- The comparison is strict: `xor == t` is not below `t`.
- Elements of `a` are integers from `0` to `2**32 - 1`.
- `t` is an integer from `0` to `2**32 - 1`.
- The largest inputs have `len(a)` up to `200000`, `len(queries)` up to `200000`, and `1 <= w <= len(a)`. A correct solution must finish all three largest test cases in about a second.

Worked example:
`a = [1, 2, 3, 4]`
`queries = [[2, 3], [2, 4], [3, 5], [4, 5], [4, 4]]`
Returns `[True, True, True, True, False]`.
'''

ENTRY = "offline_parallel_binary_search_window_xor"

def brute(a, queries):
    n = len(a)
    out = []
    for q in queries:
        w, t = q[0], q[1]
        found = False
        if w >= 1 and w <= n:
            for i in range(0, n - w + 1):
                x = 0
                for j in range(i, i + w):
                    x ^= a[j]
                if x < t:
                    found = True
                    break
        out.append(found)
    return out

def gen_small(rng):
    fixed = [
        ([], [[1, 5]]),
        ([5], [[1, 5]]),
        ([5], [[1, 6]]),
        ([5], [[2, 10]]),
        ([0], [[1, 1]]),
        ([0], [[1, 0]]),
        ([7, 7], [[2, 0]]),
        ([7, 7], [[2, 1]]),
        ([1, 2, 3], [[3, 0]]),
        ([1, 2, 3], [[3, 1]]),
        ([1, 2, 3], [[2, 2]]),
        ([1, 2, 3], [[2, 1]]),
        ([15, 15, 15], [[3, 1]]),
        ([15, 15, 15], [[2, 1]]),
        ([0, 0, 0, 0], [[4, 0]]),
        ([0, 0, 0, 0], [[4, 1]]),
        ([8, 9, 1], [[2, 8]]),
        ([8, 9, 1], [[2, 1]]),
        ([255, 255, 255], [[3, 256]]),
        ([255, 255, 255], [[3, 255]]),
        ([10, 20, 30, 40], [[4, 1]]),
        ([1, 2, 3, 4], [[2, 3], [2, 4], [3, 5], [4, 5], [4, 4]]),
    ]
    cases = list(fixed)
    for _ in range(12):
        n = rng.randint(0, 5)
        a = [rng.randint(0, 15) for _ in range(n)]
        m = rng.randint(0, 4)
        queries = []
        for _ in range(m):
            w = rng.randint(1, max(1, n))
            t = rng.randint(0, 15)
            queries.append([w, t])
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(0, 2**32 - 1) for _ in range(n)]
        k = 200000
        queries = []
        for _ in range(k):
            w = rng.randint(1, n)
            t = rng.randint(0, 2**32 - 1)
            queries.append([w, t])
        cases.append((a, queries))
    return cases
