SPEC = '''
offline_domination_count_under_xor_budget(points, queries)

You are given weighted points in 2D and queries.

- points is a list of [x, y, weight].
- queries is a list of [qx, qy, min_weight, budget].
- For a point p = [x, y, weight], define xor_free_product(p) as the number of set bits in the bitwise AND x & y (popcount).
- A point p dominates a query q = [qx, qy, min_weight, budget] iff:
  - p.x >= qx,
  - p.y >= qy,
  - p.weight >= min_weight.
- Count p for q iff p dominates q and xor_free_product(p) <= budget.
- Return a list of integers, one per query, giving the number of points counted for that query.

Rules:
- Coordinates x, y, weights, qx, qy, and min_weight are integers in [0, 31].
- budget is an integer in [0, 5].
- Ties count each point separately.
- The solution must handle n = len(points) and m = len(queries) up to 30000 each in about one second.

Worked example:
points = [[1, 1, 2], [3, 1, 2], [2, 2, 3]]
queries = [[0, 0, 0, 1], [2, 2, 2, 1]]
xor_free_product values are: point 0 -> popcount(1 & 1) = 1, point 1 -> popcount(3 & 1) = 1, point 2 -> popcount(2 & 2) = 1.
Query 0 counts all 3 points. Query 1 only point 2 dominates it and has xor_free_product 1 <= 1, so it counts 1 point.
Return [3, 1].
'''

ENTRY = "offline_domination_count_under_xor_budget"

def brute(points, queries):
    answer = []
    for q in queries:
        qx, qy, min_weight, budget = q
        count = 0
        for p in points:
            x, y, weight = p
            if x >= qx and y >= qy and weight >= min_weight:
                if bin(x & y).count("1") <= budget:
                    count += 1
        answer.append(count)
    return answer

def gen_small(rng):
    cases = [
        ([], []),
        ([], [[0, 0, 0, 5]]),
        ([[0, 0, 0]], []),
        ([[0, 0, 0]], [[0, 0, 0, 5]]),
        ([[31, 31, 31]], [[0, 0, 0, 5]]),
        ([[0, 0, 0]], [[31, 31, 31, 0]]),
        ([[5, 7, 3]], [[5, 7, 3, 0]]),
        ([[6, 3, 2]], [[0, 0, 0, 1]]),
        ([[15, 15, 10], [15, 15, 10], [15, 15, 10]], [[15, 15, 10, 4]]),
        ([[0, 0, 0], [31, 31, 31], [16, 16, 16]], [[0, 0, 0, 0], [31, 31, 31, 5]]),
        ([[1, 2, 4], [2, 1, 4], [3, 3, 4]], [[0, 0, 0, 5]]),
        ([[31, 0, 31], [0, 31, 31], [31, 31, 0]], [[0, 0, 0, 5]]),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        m = rng.randint(0, 6)
        points = [[rng.randint(0, 31), rng.randint(0, 31), rng.randint(0, 31)] for _ in range(n)]
        queries = [[rng.randint(0, 31), rng.randint(0, 31), rng.randint(0, 31), rng.randint(0, 5)] for _ in range(m)]
        cases.append((points, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 30000
        m = 30000
        points = [[rng.randint(0, 31), rng.randint(0, 31), rng.randint(0, 31)] for _ in range(n)]
        queries = [[rng.randint(0, 31), rng.randint(0, 31), rng.randint(0, 31), rng.randint(0, 5)] for _ in range(m)]
        cases.append((points, queries))
    return cases
