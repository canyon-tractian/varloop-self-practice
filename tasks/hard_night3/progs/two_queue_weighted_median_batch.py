SPEC = '''
two_queue_weighted_median_batch(values, weights, window, queries)

You are given a sliding window of fixed size `window` over a sequence of weighted items.
`values` and `weights` have the same length `n`; every weight is a positive integer.
A window starting at index `left` contains items `left, left+1, ..., left+window-1`.

For each query `[left, mode]`, compute the weighted median of that window.
Let the distinct values in the window be `v1 < v2 < ... < vm`, and let `C_i` be the sum of weights of items with value `<= v_i`. Let `W = C_m`.
- `mode == "lower"`: return the smallest `v_i` such that `C_i >= W / 2`.
- `mode == "upper"`: return the smallest `v_i` such that `C_i > W / 2`.

Return a list of values, one per query, in the same order as `queries`.

Input size limits: `1 <= window <= n <= 150000`, `0 <= len(queries) <= 30000`, `0 <= left <= n - window`, weights are positive integers up to `1000`, values are integers. The solution must handle the largest sizes in about one second.

Worked example:
values = [10, 20, 30, 40]
weights = [1, 1, 1, 1]
window = 2
queries = [[0, "lower"], [0, "upper"], [1, "lower"]]
returns [10, 20, 20]
'''

ENTRY = "two_queue_weighted_median_batch"

def brute(values, weights, window, queries):
    n = len(values)
    answers = []
    for item in queries:
        left, mode = item[0], item[1]
        counts = {}
        for i in range(left, left + window):
            v = values[i]
            w = weights[i]
            counts[v] = counts.get(v, 0) + w
        total = sum(counts.values())
        cum = 0
        lower = None
        upper = None
        for v in sorted(counts):
            cum += counts[v]
            if lower is None and cum >= total / 2:
                lower = v
            if upper is None and cum > total / 2:
                upper = v
        answers.append(lower if mode == "lower" else upper)
    return answers

def gen_small(rng):
    cases = [
        ([], [], 1, []),
        ([5], [3], 1, [[0, "lower"], [0, "upper"]]),
        ([1, 2], [1, 1], 2, [[0, "lower"], [0, "upper"]]),
        ([7, 7, 7], [2, 3, 4], 3, [[0, "lower"], [0, "upper"]]),
        ([3, 1, 2], [5, 1, 1], 3, [[0, "lower"], [0, "upper"]]),
        ([1, 2, 3], [2, 2, 2], 3, [[0, "lower"], [0, "upper"]]),
        ([1, 2], [3, 1], 2, [[0, "lower"], [0, "upper"]]),
        ([1, 2], [2, 2], 2, [[0, "lower"], [0, "upper"]]),
        ([5, 5, 1], [1, 1, 10], 3, [[0, "lower"], [0, "upper"]]),
        ([9, 8, 7], [1, 1, 1], 2, [[0, "lower"], [0, "upper"], [1, "lower"]]),
        ([2, 2, 2, 2], [1, 1, 1, 1], 4, [[0, "lower"], [0, "upper"]]),
        ([4, 1, 3], [1, 1, 1], 2, [[0, "lower"], [0, "upper"], [1, "lower"], [1, "upper"]]),
    ]
    for _ in range(20):
        n = rng.randint(1, 8)
        values = [rng.randint(-5, 5) for _ in range(n)]
        weights = [rng.randint(1, 5) for _ in range(n)]
        window = rng.randint(1, n)
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            left = rng.randint(0, n - window)
            mode = rng.choice(["lower", "upper"])
            queries.append([left, mode])
        cases.append((values, weights, window, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150000
        window = 30000
        values = [rng.randint(1, 1000) for _ in range(n)]
        weights = [rng.randint(1, 10) for _ in range(n)]
        queries = []
        for _ in range(30000):
            left = rng.randint(0, n - window)
            mode = rng.choice(["lower", "upper"])
            queries.append([left, mode])
        cases.append((values, weights, window, queries))
    return cases
