SPEC = '''binary_trie_nearest_vector_prefix(vectors, queries)

You are given two lists of binary strings over GF(2): `vectors` and `queries`.
All strings have the same length `n`, where `0 <= n <= 20`.
Each string consists only of characters '0' and '1'.

Hamming distance between two equal-length binary strings is the number of positions at which they differ.

Return a list of integers, one per query, giving the smallest Hamming distance from that query to any string in `vectors`.

Rules:
- If `vectors` is empty, return a list of `-1` with length `len(queries)`.
- If `queries` is empty, return `[]`.
- If `n == 0`, the distance between the empty strings is `0`.
- Duplicate vectors and duplicate queries are allowed.
- Input limits: `len(vectors) <= 6000`, `len(queries) <= 6000`, `0 <= n <= 20`.
- The solution must handle the largest inputs in about one second.

Worked example:
vectors = ['01', '10']
queries = ['00', '11', '01']
distances: '00' -> 1, '11' -> 1, '01' -> 0
return [1, 1, 0]
'''

ENTRY = "binary_trie_nearest_vector_prefix"

def brute(vectors, queries):
    if not vectors:
        return [-1] * len(queries)
    result = []
    for query in queries:
        best = None
        for vector in vectors:
            distance = 0
            for a, b in zip(vector, query):
                if a != b:
                    distance += 1
            if best is None or distance < best:
                best = distance
        result.append(best)
    return result

def gen_small(rng):
    cases = [
        ([], []),
        ([], ['0', '1']),
        (['0'], []),
        (['0'], ['0']),
        (['0'], ['1']),
        (['01', '10'], ['00', '11', '01']),
        (['00', '11'], ['01']),
        (['000', '111'], ['001', '110']),
        (['001', '010', '100'], ['111']),
        (['00000', '11111'], ['00000', '11111', '00111']),
        (['101', '010', '011'], ['100', '011']),
        (['111'], ['000']),
        (['000', '001', '010', '011', '100', '101', '110', '111'], ['000', '111', '101']),
        (['000'], ['111']),
        (['010', '101', '110'], ['001', '010']),
        (['001', '010', '100'], ['000', '111']),
        (['001', '010', '100'], ['111', '000']),
        (['000', '111', '001'], ['110']),
        (['000', '111'], ['000', '111', '001', '110']),
        (['000', '111'], ['001', '010', '100']),
        (['000', '111'], ['011', '101', '110']),
        (['000', '111'], ['000', '111', '000']),
        (['000', '111', '000'], ['001']),
        (['000', '111'], ['001', '010', '100', '011', '101', '110']),
        (['000', '111'], ['000', '000', '000']),
    ]
    for _ in range(12):
        n = rng.randint(1, 4)
        m = rng.randint(0, 5)
        k = rng.randint(0, 5)
        vectors = [''.join(rng.choice('01') for _ in range(n)) for _ in range(m)]
        queries = [''.join(rng.choice('01') for _ in range(n)) for _ in range(k)]
        cases.append((vectors, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20
        vectors = [''.join(rng.choice('01') for _ in range(n)) for _ in range(6000)]
        queries = [''.join(rng.choice('01') for _ in range(n)) for _ in range(6000)]
        cases.append((vectors, queries))
    return cases
