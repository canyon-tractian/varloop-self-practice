import random

SPEC = '''
nearest_vector_binary_trie_pruned_search(vectors, weights, queries)

You are given:
- vectors: a list of binary strings of length n, where n = len(weights). Each string contains only '0' and '1'.
- weights: a list of n nonnegative floats. weights[j] is the cost of differing in bit position j.
- queries: a list of tuples (prefix, target, max_distance), where:
  - prefix is a binary string of length at most n,
  - target is a binary string of length n,
  - max_distance is a nonnegative float.

For a query, consider only vectors whose first len(prefix) bits equal prefix. For each considered vector, compute the weighted Hamming distance to target: the sum of weights[j] over all bit positions j where vector[j] != target[j].

Return a list of the same length as queries. For each query, return the 0-based index of the nearest considered vector whose weighted Hamming distance to target is at most max_distance. If several considered vectors have the same minimal distance, return the smallest index. If no considered vector has distance at most max_distance, return -1.

Limits: 1 <= n <= 64, 0 <= len(vectors) <= 20000, 0 <= len(queries) <= 1000, 0 <= len(prefix) <= n, weights are nonnegative, max_distance >= 0. The largest inputs must be handled in about one second.

Worked example:
vectors = ['00', '01', '10']
weights = [1.0, 2.0]
queries = [('0', '11', 3.0), ('1', '00', 1.0), ('', '00', 0.0)]
Return [1, 2, 0].
'''

ENTRY = "nearest_vector_binary_trie_pruned_search"

def brute(vectors, weights, queries):
    n = len(weights)
    answers = []
    for query in queries:
        prefix, target, max_distance = query
        best_index = -1
        best_distance = None
        for index, vector in enumerate(vectors):
            if vector[:len(prefix)] != prefix:
                continue
            distance = 0.0
            for j in range(n):
                if vector[j] != target[j]:
                    distance += weights[j]
            if distance <= max_distance:
                if best_distance is None or distance < best_distance:
                    best_distance = distance
                    best_index = index
        answers.append(best_index)
    return answers

def gen_small(rng):
    cases = [
        ([], [1.0], [('', '0', 0.0)]),
        (['0'], [1.0], [('0', '0', 0.0)]),
        (['0'], [1.0], [('1', '0', 10.0)]),
        (['00', '11'], [1.0, 1.0], [('', '01', 2.0)]),
        (['01', '01'], [1.0, 1.0], [('', '01', 0.0)]),
        (['01'], [0.0, 0.0], [('', '10', 0.0)]),
        (['01'], [1.0, 1.0], [('0', '11', 0.0)]),
        (['01'], [1.0, 1.0], [('0', '11', 1.0)]),
        (['01'], [1.0, 1.0], [('01', '01', 0.0)]),
        (['01'], [1.0, 1.0], [('10', '01', 10.0)]),
        (['00', '01', '10', '11'], [1.0, 1.0], [('', '00', 0.0)]),
        (['00', '01', '10', '11'], [1.0, 1.0], [('', '11', 0.0)]),
        (['00', '01', '10', '11'], [1.0, 1.0], [('', '00', 0.5)]),
        (['00', '01', '10', '11'], [1.0, 1.0], [('', '00', 1.0)]),
        (['00', '01', '10', '11'], [1.0, 1.0], [('', '01', 1.0)]),
        (['000', '001', '010'], [0.5, 1.0, 2.0], [('00', '111', 3.5)]),
        (['000', '001', '010'], [0.5, 1.0, 2.0], [('00', '000', 0.0)]),
        (['000', '001', '010'], [0.5, 1.0, 2.0], [('0', '111', 3.5)]),
        (['abc'], [1.0], [('', 'abc', 0.0)]),
        (['00', '01'], [2.0, 1.0], [('0', '11', 3.0)]),
        (['00', '01'], [2.0, 1.0], [('0', '11', 2.0)]),
        (['00', '01'], [2.0, 1.0], [('0', '00', 0.0)]),
        (['00', '01'], [2.0, 1.0], [('0', '01', 0.0)]),
        (['00', '01'], [2.0, 1.0], [('0', '10', 10.0)]),
        (['00', '01'], [2.0, 1.0], [('1', '00', 10.0)]),
    ]
    while len(cases) < 25:
        n = rng.randint(1, 4)
        vector_count = rng.randint(0, 5)
        vectors = [''.join(rng.choice('01') for _ in range(n)) for _ in range(vector_count)]
        weights = [rng.choice([0.0, 0.5, 1.0, 2.0]) for _ in range(n)]
        query_count = rng.randint(0, 4)
        queries = []
        for _ in range(query_count):
            prefix_length = rng.randint(0, n)
            prefix = ''.join(rng.choice('01') for _ in range(prefix_length))
            target = ''.join(rng.choice('01') for _ in range(n))
            max_distance = rng.choice([0.0, 0.5, 1.0, 2.5, 10.0])
            queries.append((prefix, target, max_distance))
        cases.append((vectors, weights, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 64
        vector_count = 20000
        vectors = [''.join(rng.choice('01') for _ in range(n)) for _ in range(vector_count)]
        weights = [rng.uniform(0.2, 1.0) for _ in range(n)]
        query_count = 1000
        queries = []
        for _ in range(query_count):
            prefix_length = rng.randint(0, n)
            prefix = ''.join(rng.choice('01') for _ in range(prefix_length))
            target = ''.join(rng.choice('01') for _ in range(n))
            queries.append((prefix, target, 0.0))
        cases.append((vectors, weights, queries))
    return cases
