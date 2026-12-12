SPEC = '''binary_trie_nearest_with_popcount_budget(stored, queries, weights, budget)

You are given a list of stored binary vectors, a list of query binary vectors, a list of positive integer bit weights, and an integer budget.

For binary vectors x and y of length n, the popcount-weighted distance is the sum of weights[i] over every position i where x[i] != y[i].

For each query vector independently, find a stored vector whose distance from the query is at most budget. Among all stored vectors satisfying that constraint, choose the one with the smallest distance. If several stored vectors have the same smallest distance, choose the one with the smaller stored index. If no stored vector is within budget, use -1 for that query.

Return a list of length len(queries), where element k is the chosen stored index for queries[k], or -1 if no stored vector is within budget.

Rules:
- stored and queries contain only 0 and 1 integers.
- Every vector has length n, and weights has length n.
- weights[i] is a positive integer.
- budget is an integer with 0 <= budget <= 6.
- Indices are zero-based.
- Ties are broken by smaller stored index.
- The function returns only a list of integers.

Limits:
- 0 <= len(stored) <= 1600
- 0 <= len(queries) <= 1600
- 1 <= n <= 96
- 1 <= weights[i] <= 5
- 0 <= budget <= 6
- The largest cases must be handled in about one second.

Worked example:
stored = [[0, 1], [1, 0]]
queries = [[0, 0]]
weights = [2, 3]
budget = 5

Distance from query [0, 0] to stored vector 0 [0, 1] is 3.
Distance from query [0, 0] to stored vector 1 [1, 0] is 2.
The minimum distance is 2, which is within budget, so the answer is [1].
'''

ENTRY = "binary_trie_nearest_with_popcount_budget"

def brute(stored, queries, weights, budget):
    n = len(weights)
    answers = []
    for query in queries:
        best_distance = None
        best_index = -1
        for index, vector in enumerate(stored):
            distance = 0
            for i in range(n):
                if query[i] != vector[i]:
                    distance += weights[i]
            if distance <= budget:
                if best_distance is None or distance < best_distance:
                    best_distance = distance
                    best_index = index
        answers.append(best_index)
    return answers

def gen_small(rng):
    cases = [
        ([], [], [1], 0),
        ([], [[0]], [1], 0),
        ([[0]], [], [1], 0),
        ([[0]], [[0]], [1], 0),
        ([[0]], [[1]], [1], 0),
        ([[0]], [[1]], [1], 1),
        ([[0], [1]], [[0]], [1], 0),
        ([[0], [1]], [[1]], [1], 0),
        ([[0, 0], [1, 1]], [[0, 1]], [1, 1], 1),
        ([[0, 0], [1, 1]], [[0, 1]], [1, 1], 0),
        ([[0, 0], [1, 1]], [[0, 1]], [1, 1], 2),
        ([[0, 0], [1, 1]], [[1, 1]], [1, 1], 1),
        ([[0, 0], [1, 1]], [[0, 1]], [5, 1], 6),
        ([[0, 0], [1, 1]], [[0, 1]], [5, 1], 4),
        ([[0, 0], [1, 1]], [[0, 1]], [5, 1], 0),
        ([[0, 0], [1, 1]], [[0, 1]], [5, 1], 5),
        ([[0]], [[1]], [1], 100),
        ([[0, 0, 0]], [[1, 1, 1]], [1, 2, 3], 6),
        ([[0, 0, 0]], [[1, 1, 1]], [1, 2, 3], 5),
        ([[0, 1], [1, 0]], [[0, 0]], [2, 3], 5),
        ([[0, 1], [1, 0]], [[0, 0]], [2, 3], 1),
        ([[0, 1], [1, 0]], [[0, 0]], [2, 3], 2),
        ([[0, 1], [1, 0]], [[1, 1]], [2, 3], 5),
        ([[0, 0, 0], [1, 1, 1]], [[0, 1, 0]], [1, 1, 1], 1),
        ([[0, 0, 0], [1, 1, 1]], [[0, 1, 0]], [1, 1, 1], 0),
    ]
    for _ in range(10):
        n = rng.randint(1, 4)
        stored = [[rng.randint(0, 1) for _ in range(n)] for _ in range(rng.randint(0, 4))]
        queries = [[rng.randint(0, 1) for _ in range(n)] for _ in range(rng.randint(0, 4))]
        weights = [rng.randint(1, 3) for _ in range(n)]
        budget = rng.randint(0, 4)
        cases.append((stored, queries, weights, budget))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 96
        stored = [[rng.randint(0, 1) for _ in range(n)] for _ in range(1600)]
        queries = [[rng.randint(0, 1) for _ in range(n)] for _ in range(1600)]
        weights = [rng.randint(1, 5) for _ in range(n)]
        budget = rng.choice([4, 5, 6])
        cases.append((stored, queries, weights, budget))
    return cases
