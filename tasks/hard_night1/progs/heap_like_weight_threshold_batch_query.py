import itertools

SPEC = '''
heap_like_weight_threshold_batch_query(intervals, queries)

intervals is a list of n lists [l, r, w, t], where 0 <= l <= r, w >= 0, and t >= 0.
Interval i is the closed interval [l, r] with current weight w and threshold t.
queries is a list of q lists [L, R, k], where 0 <= L <= R and 0 <= k <= n.

For one query [L, R, k], consider exactly the intervals that intersect [L, R], using the closed-interval rule l <= R and r >= L.
We may add nonnegative integer weight to any chosen interval at cost equal to the amount added.
We want to choose a subset S of those intersecting intervals so that at least k of them have weight at least their thresholds, minimizing the total added weight.
Return the minimum total added weight, or -1 if fewer than k intervals intersect [L, R].

Return a list of q integers, one answer per query, in query order.

Limits: 0 <= n <= 3000, 0 <= q <= 3000, 0 <= k <= n, 0 <= l <= r <= 10^9, 0 <= L <= R <= 10^9, 0 <= w,t <= 10^9.
A solution must handle the largest sizes in about one second.

Worked example:
intervals = [[0, 10, 5, 8], [2, 20, 7, 7], [5, 15, 1, 4], [8, 9, 0, 10]]
queries = [[0, 10, 2], [3, 7, 1], [20, 30, 1], [0, 100, 5]]
Return [3, 0, 0, -1].
'''

ENTRY = "heap_like_weight_threshold_batch_query"

def brute(intervals, queries):
    answers = []
    for query in queries:
        L, R, k = query
        deficits = []
        for interval in intervals:
            l, r, w, t = interval
            if l <= R and r >= L:
                deficits.append(max(0, t - w))
        if k < 0 or len(deficits) < k:
            answers.append(-1)
            continue
        best = None
        for chosen in itertools.combinations(deficits, k):
            total = sum(chosen)
            if best is None or total < best:
                best = total
        answers.append(best)
    return answers

def gen_small(rng):
    tuples = []
    tuples.append(([], []))
    tuples.append(([], [[0, 10, 1]]))
    tuples.append(([[0, 10, 5, 8]], []))
    tuples.append(([[0, 10, 5, 8]], [[0, 10, 1]]))
    tuples.append(([[0, 10, 5, 8]], [[0, 10, 0]]))
    tuples.append(([[0, 10, 5, 8]], [[0, 10, 2]]))
    tuples.append(([[0, 10, 8, 8]], [[0, 10, 1]]))
    tuples.append(([[0, 10, 9, 8]], [[0, 10, 1]]))
    tuples.append(([[0, 10, 0, 100], [0, 10, 0, 100], [0, 10, 0, 100]], [[0, 10, 2]]))
    tuples.append(([[0, 10, 1, 2], [0, 10, 2, 3], [0, 10, 3, 4]], [[0, 10, 2]]))
    tuples.append(([[0, 5, 0, 10], [5, 10, 0, 10], [2, 8, 0, 1]], [[5, 5, 2]]))
    tuples.append(([[0, 10, 0, 10], [20, 30, 0, 10]], [[0, 30, 2]]))
    tuples.append(([[0, 10, 0, 10], [20, 30, 0, 10]], [[0, 15, 1]]))
    tuples.append(([[0, 10, 0, 10], [20, 30, 0, 10]], [[15, 25, 1]]))
    tuples.append(([[0, 10, 0, 10], [20, 30, 0, 10]], [[11, 19, 1]]))
    tuples.append(([[0, 10, 0, 10], [20, 30, 0, 10]], [[11, 19, 0]]))
    tuples.append(([[0, 10, 0, 10], [20, 30, 0, 10]], [[0, 30, 3]]))
    tuples.append(([[0, 10, 0, 10], [20, 30, 0, 10]], [[0, 30, 2], [11, 19, 1], [0, 30, 0]]))
    tuples.append(([[0, 10, 5, 5], [0, 10, 5, 5]], [[0, 10, 2]]))
    tuples.append(([[0, 10, 0, 1], [0, 10, 0, 1]], [[0, 10, 2]]))
    tuples.append(([[0, 10, 0, 10], [0, 10, 0, 10], [0, 10, 0, 10], [0, 10, 0, 10]], [[0, 10, 4]]))
    tuples.append(([[0, 10, 0, 10], [0, 10, 0, 10], [0, 10, 0, 10], [0, 10, 0, 10]], [[0, 10, 3]]))
    tuples.append(([[0, 10, 0, 10], [0, 10, 0, 10], [0, 10, 0, 10], [0, 10, 0, 10]], [[0, 10, 1]]))
    tuples.append(([[0, 10, 0, 10], [0, 10, 0, 10], [0, 10, 0, 10], [0, 10, 0, 10]], [[0, 10, 5]]))
    tuples.append(([[0, 10, 0, 10], [0, 10, 0, 10], [0, 10, 0, 10], [0, 10, 0, 10]], [[0, 10, 2], [0, 10, 2], [0, 10, 2]]))
    for _ in range(8):
        n = rng.randint(0, 4)
        q = rng.randint(0, 3)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 5)
            r = l + rng.randint(0, 5)
            w = rng.randint(0, 5)
            t = rng.randint(0, 6)
            intervals.append([l, r, w, t])
        queries = []
        for _ in range(q):
            L = rng.randint(0, 6)
            R = L + rng.randint(0, 5)
            k = rng.randint(0, 4)
            queries.append([L, R, k])
        tuples.append((intervals, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 3000
        q = 3000
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 1000)
            r = l + rng.randint(0, 1000)
            w = rng.randint(0, 1000)
            t = rng.randint(0, 1100)
            intervals.append([l, r, w, t])
        queries = []
        for _ in range(q):
            L = rng.randint(0, 1000)
            R = L + rng.randint(0, 1000)
            k = rng.randint(0, n)
            queries.append([L, R, k])
        tuples.append((intervals, queries))
    return tuples
