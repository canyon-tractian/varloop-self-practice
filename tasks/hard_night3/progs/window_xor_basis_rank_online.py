SPEC = '''
window_xor_basis_rank_online(a, W, queries)

Given a streaming array `a` of nonnegative integers, a window size `W`, and a list of query times, return the XOR rank of the basis induced by the last `W` elements after processing the first `t + 1` elements, for each requested time `t`.

Definitions:
- The XOR rank of a collection of integers is the dimension over GF(2) of the span of those integers, treating each integer as a bit vector.
- Duplicates do not increase the rank.
- For query time `t`, consider the last `min(W, t + 1)` elements of `a[:t + 1]`.
- `W` may be larger than `len(a)`.
- `queries` contains only valid times `t` with `0 <= t < len(a)`.
- If `a` is empty, `queries` is empty and the return value is `[]`.

Return value:
- A list of integers, one rank per query, in the same order as `queries`.

Input limits:
- `0 <= len(a) <= 150000`
- `W` is a positive integer, possibly larger than `len(a)`
- `0 <= len(queries) <= 150000`
- `0 <= a[i] < 2**30`
- The solution must handle the largest sizes in about one second.

Worked example:
`a = [5, 5, 5]`, `W = 2`, `queries = [0, 1, 2]`
- After processing `a[:1] = [5]`, the rank is `1`.
- After processing `a[:2] = [5, 5]`, the rank is `1`.
- After processing `a[:3] = [5, 5, 5]`, the last two elements are `[5, 5]`, so the rank is `1`.
Return value: `[1, 1, 1]`
'''

ENTRY = "window_xor_basis_rank_online"


def brute(a, W, queries):
    def rank_of(vals):
        basis = [0] * 31
        rank = 0
        for v in vals:
            x = v
            for b in range(30, -1, -1):
                if (x >> b) & 1:
                    if basis[b]:
                        x ^= basis[b]
                    else:
                        basis[b] = x
                        rank += 1
                        break
        return rank

    if not a:
        return []
    out = []
    n = len(a)
    for t in queries:
        start = max(0, t - W + 1)
        out.append(rank_of(a[start:t + 1]))
    return out


def gen_small(rng):
    cases = [
        ([], 1, []),
        ([0], 1, [0]),
        ([5], 1, [0]),
        ([5], 10, [0]),
        ([0, 0, 0], 3, [0, 1, 2]),
        ([1, 1, 1], 2, [0, 1, 2]),
        ([0b1010, 0b0011, 0b1001], 3, [0, 1, 2]),
        ([2 ** 29, 2 ** 29 + 1], 2, [0, 1]),
        ([7, 7, 7, 7], 4, [0, 1, 2, 3]),
        ([0, 8, 8, 0], 2, [0, 1, 2, 3]),
        ([1, 2, 3], 3, [0, 1, 2]),
        ([1, 2, 3, 1, 2], 3, [2, 3, 4]),
    ]
    for _ in range(20):
        n = rng.randint(1, 8)
        a = [rng.randint(0, 15) for _ in range(n)]
        W = rng.randint(1, n + 3)
        k = rng.randint(1, 3)
        queries = [rng.randint(0, n - 1) for _ in range(k)]
        cases.append((a, W, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150000
        a = [rng.randint(0, 2 ** 30 - 1) for _ in range(n)]
        W = rng.randint(50000, n)
        queries = list(range(n))
        cases.append((a, W, queries))
    return cases
