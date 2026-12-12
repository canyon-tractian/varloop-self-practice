SPEC = '''
rolling_prefix_xor_floor_window(arr, k, queries)

arr: list of nonnegative integers, length n.
k: positive integer window size.
queries: list of operations, each either
  ("update", i, v)  -- set arr[i] = v
  ("query", s)      -- answer for the sliding window arr[s:s+k]

Define prefix xor p_i = xor of arr[0..i].
Define prefix-xor floor f_i = p_i // 2 (floor division).
For ("query", s), let vals = [f_i for i in range(s, s+k)] and return the k-th smallest value in vals (equivalently max(vals)).
Return a list of query answers in the order the query operations appear.

Constraints: 0 <= n <= 100000, 1 <= k <= 100, 0 <= len(queries) <= 20000,
0 <= arr[i], v < 2**20. Update indices and query starts are always valid.
The solution must handle the largest sizes in about a second.

Worked example:
rolling_prefix_xor_floor_window([3, 5], 2, [("query", 0)])
p = [3, 6], f = [1, 3], vals = [1, 3], k-th smallest = 3.
Returns [3].
'''

ENTRY = "rolling_prefix_xor_floor_window"

def brute(arr, k, queries):
    a = list(arr)
    n = len(a)
    answers = []
    for op in queries:
        if op[0] == "update":
            _, i, v = op
            a[i] = v
        elif op[0] == "query":
            _, s = op
            p = 0
            f = []
            for x in a:
                p ^= x
                f.append(p // 2)
            vals = f[s:s + k]
            answers.append(sorted(vals)[k - 1])
        else:
            raise ValueError("unknown operation")
    return answers

def gen_small(rng):
    out = [
        ([], 1, []),
        ([0], 1, [("query", 0)]),
        ([7], 1, [("query", 0)]),
        ([2**20 - 1], 1, [("query", 0)]),
        ([1, 1], 2, [("query", 0)]),
        ([3, 5], 2, [("query", 0)]),
        ([0, 0, 0, 0], 2, [("query", 0), ("query", 1), ("query", 2)]),
        ([5, 5, 5], 3, [("query", 0)]),
        ([2, 2, 2], 2, [("query", 0), ("query", 1)]),
        ([2, 3, 1], 2, [("query", 0), ("query", 1)]),
        ([9, 1, 4, 7], 2, [("query", 0), ("query", 1), ("query", 2)]),
        ([1, 2, 3, 4], 2, [("update", 0, 0), ("query", 0)]),
        ([4, 4, 4, 4], 2, [("update", 1, 0), ("query", 0), ("query", 1)]),
        ([1, 2, 3, 4, 5], 3, [("query", 0), ("query", 1), ("query", 2)]),
    ]
    for _ in range(20):
        n = rng.randint(0, 5)
        if n == 0:
            k = 1
            ops = []
        else:
            k = rng.randint(1, min(3, n))
            ops = []
            for _ in range(rng.randint(0, 5)):
                if rng.random() < 0.4 or n < k:
                    ops.append(("update", rng.randrange(n), rng.randint(0, 15)))
                else:
                    ops.append(("query", rng.randint(0, n - k)))
        arr = [rng.randint(0, 15) for _ in range(n)]
        out.append((arr, k, ops))
    return out

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 100000
        k = 100
        arr = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        ops = []
        for _ in range(20000):
            if rng.random() < 0.5:
                ops.append(("update", rng.randrange(n), rng.randint(0, (1 << 20) - 1)))
            else:
                ops.append(("query", rng.randint(0, n - k)))
        out.append((arr, k, ops))
    return out
