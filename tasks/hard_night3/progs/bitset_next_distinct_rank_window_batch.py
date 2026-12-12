SPEC = '''
bitset_next_distinct_rank_window_batch(bits, queries, radius)

Given a binary list `bits` of length `n`, a list of query positions `queries`, and a nonnegative integer `radius`, for each query position `p` consider the clipped window
`W(p) = [max(0, p - radius), min(n - 1, p + radius)]`.

For `q` in `W(p)`, define `rank(q)` as the 1-based rank of `q` among indices in `W(p)` having the same bit value as `q`:
`rank(q) = 1 + count(q' in W(p) : bits[q'] == bits[q] and q' < q)`.

Let `current_rank = rank(p)`. Return the smallest index `q` in `W(p)` such that `q > p` and `rank(q) != current_rank`; if no such index exists, return `-1`.

Return a list of integers in the same order as `queries`. Empty inputs return `[]`.

Input size limits: `0 <= n <= 100000`, `0 <= len(queries) <= 10000`, `0 <= radius <= 500`, `0 <= p < n` for every query, and every bit is `0` or `1`. The solution must handle the largest sizes in about a second.

Worked example: `bits = [0, 0, 1]`, `queries = [0, 2]`, `radius = 2`.
For `p = 0`, `W = [0, 1, 2]`, ranks are `[1, 2, 1]`, `current_rank = 1`, and the first `q > 0` with rank different from `1` is `1`.
For `p = 2`, `W = [0, 1, 2]`, ranks are `[1, 2, 1]`, `current_rank = 1`, and there is no `q > 2`, so the answer is `-1`.
Return `[1, -1]`.
'''

ENTRY = "bitset_next_distinct_rank_window_batch"

def brute(bits, queries, radius):
    n = len(bits)
    answers = []
    for p in queries:
        lo = max(0, p - radius)
        hi = min(n - 1, p + radius)
        window = list(range(lo, hi + 1))
        ranks = {}
        seen = {0: 0, 1: 0}
        for q in window:
            seen[bits[q]] += 1
            ranks[q] = seen[bits[q]]
        current = ranks[p]
        found = -1
        for q in window:
            if q <= p:
                continue
            if ranks[q] != current:
                found = q
                break
        answers.append(found)
    return answers

def gen_small(rng):
    cases = [
        ([], [], 0),
        ([1], [0], 0),
        ([0, 1], [0], 1),
        ([0, 0, 1], [0], 2),
        ([1, 1, 0], [0], 2),
        ([1, 0, 1], [0], 2),
        ([0, 1], [0], 10),
        ([1, 0], [1], 5),
        ([0, 1, 0], [1], 5),
        ([0, 1], [0], 0),
        ([0, 0, 1], [0, 2], 2),
        ([1, 1, 1], [0], 2),
        ([0, 0, 0], [0], 2),
        ([0, 1, 0, 1], [0], 3),
        ([1, 0, 1, 0], [1], 2),
        ([1, 0, 1], [2], 5),
        ([1, 0, 1], [0], 5),
        ([0, 0, 0, 1], [0], 3),
        ([1, 0, 0, 1], [0], 3),
        ([0, 1, 1, 0], [0], 3),
        ([1, 0, 1, 0, 1], [2], 2),
        ([0, 1, 0, 1, 0], [2], 2),
        ([1, 1, 0, 0, 1], [0], 4),
        ([0, 0, 1, 1, 0], [0], 4),
        ([1, 0, 1, 0, 1, 0], [3], 2),
    ]
    for _ in range(12):
        n = rng.randint(0, 8)
        bits = [rng.randint(0, 1) for _ in range(n)]
        queries = [rng.randrange(n) for _ in range(rng.randint(0, 4))] if n else []
        radius = rng.randint(0, 3)
        cases.append((bits, queries, radius))
    return cases

def gen_large(rng):
    cases = []
    n = 100000
    radius = 500
    query_count = 10000
    for _ in range(3):
        bits = [rng.randint(0, 1) for _ in range(n)]
        queries = rng.sample(range(n), query_count)
        cases.append((bits, queries, radius))
    return cases
