SPEC = '''
range_chmin_xor_query_batch(a, requests)

You are given an integer array `a` of length `n` and a list of requests. Process the requests in order.

Each request is a tuple:
- `("chmin", l, r, v)`: for every index `i` with `l <= i <= r`, replace `a[i]` by `min(a[i], v)`.
- `("xor", l, r)`: query the bitwise XOR of `a[l], a[l+1], ..., a[r]`.

Return a list of integers containing the answers to all `"xor"` requests, in the order they were requested.

Rules:
- `0 <= l <= r < n`.
- All array values and `v` are nonnegative integers.
- `n` and the number of requests are at most 100000.
- Values are at most 10^9.
- The solution must handle the largest sizes in about a second.

Worked example:
`a = [5, 3, 8]`
`requests = [("chmin", 0, 2, 4), ("xor", 0, 2)]`
After the chmin operation, `a = [4, 3, 4]`.
The XOR query returns `4 ^ 3 ^ 4 = 3`.
Return `[3]`.
'''

ENTRY = "range_chmin_xor_query_batch"

def brute(a, requests):
    arr = list(a)
    out = []
    for req in requests:
        if req[0] == "chmin":
            _, l, r, v = req
            for i in range(l, r + 1):
                if arr[i] > v:
                    arr[i] = v
        elif req[0] == "xor":
            _, l, r = req
            x = 0
            for i in range(l, r + 1):
                x ^= arr[i]
            out.append(x)
        else:
            raise ValueError("unknown request")
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([7], []),
        ([7], [("xor", 0, 0)]),
        ([5, 3, 8], [("chmin", 0, 2, 4), ("xor", 0, 2)]),
        ([10, 20, 30], [("chmin", 0, 1, 100), ("xor", 0, 2)]),
        ([5, 5, 5], [("chmin", 0, 2, 5), ("xor", 0, 2)]),
        ([0, 0, 0], [("chmin", 0, 2, 0), ("xor", 0, 2)]),
        ([10**9, 10**9], [("chmin", 0, 1, 10**9), ("xor", 0, 1)]),
        ([1, 2, 3, 4], [("chmin", 1, 2, 1), ("xor", 0, 3)]),
        ([9, 8, 7, 6, 5], [("xor", 0, 4), ("chmin", 0, 4, 0), ("xor", 0, 4)]),
        ([4, 4, 4, 4], [("chmin", 0, 3, 2), ("xor", 0, 3)]),
        ([2, 4, 6, 8], [("chmin", 0, 3, 3), ("xor", 0, 3)]),
    ]
    for _ in range(20):
        n = rng.randint(0, 5)
        a = [rng.randint(0, 20) for _ in range(n)]
        reqs = []
        for _ in range(rng.randint(0, 6)):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if rng.random() < 0.5:
                reqs.append(("chmin", l, r, rng.randint(0, 20)))
            else:
                reqs.append(("xor", l, r))
        cases.append((a, reqs))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        a = [rng.randint(0, 10**9) for _ in range(n)]
        reqs = []
        for _ in range(100000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if rng.random() < 0.5:
                reqs.append(("chmin", l, r, rng.randint(0, 10**9)))
            else:
                reqs.append(("xor", l, r))
        cases.append((a, reqs))
    return cases
