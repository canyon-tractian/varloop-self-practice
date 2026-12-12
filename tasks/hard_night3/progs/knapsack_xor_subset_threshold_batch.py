SPEC = '''
knapsack_xor_subset_threshold_batch

Signature:
    knapsack_xor_subset_threshold_batch(vectors, weights, profits, budget, thresholds)

Inputs:
    vectors: list of m binary vectors, each of length n, entries 0 or 1.
    weights: list of m nonnegative integer weights.
    profits: list of m nonnegative integer profits.
    budget: nonnegative integer weight limit.
    thresholds: list of nonnegative integer thresholds.

For a chosen subset S, compute:
    weight(S) = sum(weights[i] for i in S)
    xor(S) = bitwise xor of vectors[i] for i in S
    value(S) = integer obtained by reading xor(S) as a binary number,
               with the first vector bit as the most significant bit.

A subset qualifies for threshold t iff value(S) < t. The empty subset is allowed.
For each threshold t, return the maximum profit achievable by any subset with
weight(S) <= budget and value(S) < t. If no subset qualifies, return -1.

Return value:
    A list of integers, one per threshold, in the same order as thresholds.

Rules:
    - All vector entries are 0 or 1.
    - weights, profits, budget, and thresholds are nonnegative integers.
    - The xor comparison is strict: value(S) < t.
    - The empty subset has value 0 and profit 0.
    - For threshold 0, no subset qualifies, so the answer is -1.
    - For thresholds larger than 2^n, all possible xor values qualify.

Input size limits:
    m up to 1000, n up to 8, budget up to 300, and thresholds up to 64.
    A correct solution must handle the largest allowed inputs in about a second.

Worked example:
    vectors = [[0, 0], [1, 0], [0, 1]]
    weights = [1, 1, 1]
    profits = [5, 3, 4]
    budget = 2
    thresholds = [0, 1, 2, 3, 4]
    returns [-1, 5, 9, 9, 9]

    Explanation:
        value 0 can be achieved with profit 5,
        value 1 with profit 9,
        value 2 with profit 8,
        value 3 with profit 7.
        Thus threshold 1 sees only value 0 and returns 5;
        thresholds 2, 3, and 4 see values 0, 1, and 2 and return 9.
'''

ENTRY = "knapsack_xor_subset_threshold_batch"

def brute(vectors, weights, profits, budget, thresholds):
    m = len(vectors)
    n = len(vectors[0]) if m else 0
    size = 1 << n
    best = [-1] * size

    def value_of(vec):
        if n == 0:
            return 0
        return int("".join(str(bit) for bit in vec), 2)

    for mask in range(1, 1 << m):
        weight = 0
        profit = 0
        vec = [0] * n
        for i in range(m):
            if (mask >> i) & 1:
                weight += weights[i]
                profit += profits[i]
                for j in range(n):
                    vec[j] ^= vectors[i][j]
        if weight <= budget:
            value = value_of(vec)
            if profit > best[value]:
                best[value] = profit

    answers = []
    for threshold in thresholds:
        if threshold <= 0:
            answers.append(-1)
            continue
        limit = min(threshold, size)
        answers.append(max(best[:limit]))
    return answers

def gen_small(rng):
    cases = [
        ([], [], [], 0, [0, 1, 2]),
        ([[0]], [0], [7], 0, [0, 1, 2]),
        ([[1]], [1], [5], 0, [1, 2]),
        ([[1]], [1], [5], 1, [0, 1, 2]),
        ([[0, 0], [1, 1]], [1, 1], [3, 4], 2, [0, 1, 2, 3]),
        ([[0, 1], [1, 0], [1, 1]], [1, 1, 1], [2, 2, 2], 2, [0, 1, 2, 3]),
        ([[0, 0, 0], [1, 1, 1]], [0, 0], [9, 9], 0, [0, 1, 8]),
        ([[0, 0], [1, 1], [1, 0]], [5, 5, 5], [10, 10, 10], 0, [1, 4]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 3)
        m = rng.randint(0, 5)
        vectors = [[rng.randint(0, 1) for _ in range(n)] for _ in range(m)]
        weights = [rng.randint(0, 2) for _ in range(m)]
        profits = [rng.randint(0, 9) for _ in range(m)]
        budget = rng.randint(0, 4)
        thresholds = [rng.randint(0, (1 << n) + 1) for _ in range(rng.randint(1, 3))]
        cases.append((vectors, weights, profits, budget, thresholds))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 8
        m = 1000
        budget = 300
        vectors = [[rng.randint(0, 1) for _ in range(n)] for _ in range(m)]
        weights = [rng.randint(1, 5) for _ in range(m)]
        profits = [rng.randint(1, 20) for _ in range(m)]
        thresholds = [rng.randint(0, 1 << n) for _ in range(64)]
        cases.append((vectors, weights, profits, budget, thresholds))
    return cases
