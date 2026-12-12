import math

SPEC = '''
rolling_gcd_floor_distance_window(a, k, queries)

Given an array `a` of n integers, a window length `k`, and a list `queries` of valid window start indices, return a list of answers in the same order as `queries`.

For each query `q`, consider the window `w = a[q:q+k]`. Let `L` be the index within `w` of the leftmost nonzero element and `R` the index within `w` of the rightmost nonzero element. If `w` contains no nonzero element, the answer is `-1`. Otherwise let `x = w[L]`, `y = w[R]`, `d = R - L`, and `g = gcd(abs(x), abs(y))`. The answer is `floor(g / (d + 1))`, i.e. integer floor division `g // (d + 1)`.

Rules:
- `1 <= k <= n`.
- Every query `q` satisfies `0 <= q <= n - k`.
- Return exactly one answer per query, in query order.
- `n <= 200000`, `k <= 5000`, `len(queries) <= 20000`, and `abs(a[i]) <= 10**9`.
- The solution must handle the largest allowed sizes in about one second.

Worked example:
`a = [0, 6, 0, 9, 0]`, `k = 4`, `queries = [0, 1]`.
- Window `[0, 6, 0, 9]`: `L = 1`, `R = 3`, `x = 6`, `y = 9`, `d = 2`, `g = 3`, answer `3 // (2 + 1) = 1`.
- Window `[6, 0, 9, 0]`: `L = 0`, `R = 2`, `x = 6`, `y = 9`, `d = 2`, `g = 3`, answer `3 // (2 + 1) = 1`.
Return `[1, 1]`.
'''

ENTRY = "rolling_gcd_floor_distance_window"

def brute(a, k, queries):
    n = len(a)
    answers = []
    for q in queries:
        w = a[q:q + k]
        left = None
        right = None
        for i, value in enumerate(w):
            if value != 0:
                if left is None:
                    left = i
                right = i
        if left is None:
            answers.append(-1)
            continue
        x = w[left]
        y = w[right]
        d = right - left
        g = math.gcd(abs(x), abs(y))
        answers.append(g // (d + 1))
    return answers

def gen_small(rng):
    fixed = [
        ([], 1, []),
        ([5], 1, [0]),
        ([0], 1, [0]),
        ([0, 0, 0], 2, [0, 1]),
        ([3, 0, 6], 3, [0]),
        ([0, 6, 0], 3, [0]),
        ([6, 9], 2, [0]),
        ([-6, 9], 2, [0]),
        ([12, 18], 2, [0]),
        ([7, 14, 21], 3, [0]),
        ([0, 0, 4, 0, 0], 5, [0]),
        ([2, 4, 8, 16], 4, [0]),
        ([10, 20, 30, 40], 4, [0]),
        ([1, 2, 3, 4, 5], 5, [0]),
        ([100, 200, 300], 3, [0]),
        ([5, 0, 0, 0, 5], 5, [0]),
        ([0, 5, 0, 5, 0], 5, [0]),
        ([6, 0, 0, 0, 6], 5, [0]),
        ([0, 0, 0, 0], 4, [0]),
        ([9], 1, [0]),
    ]
    cases = list(fixed)
    for _ in range(10):
        n = rng.randint(1, 8)
        k = rng.randint(1, n)
        max_q = n - k
        queries = [rng.randint(0, max_q) for _ in range(rng.randint(1, 3))]
        a = [rng.choice([0, 0, 1, 2, 3, 5, 7, 10, -4, 6]) for _ in range(n)]
        cases.append((a, k, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        k = 5000
        a = [rng.choice([0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]) for _ in range(n)]
        queries = [rng.randint(0, n - k) for _ in range(20000)]
        cases.append((a, k, queries))
    return cases
