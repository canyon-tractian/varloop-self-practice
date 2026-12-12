import random

SPEC = '''
binary_trie_nearest_prefix_batch(prefixes, queries)

prefixes is a list of unique binary strings of equal length n.
queries is a list of binary strings of the same length n.
Hamming distance between two strings is the number of positions where they differ.

For each query, return [nearest_prefix, distance], where nearest_prefix is chosen from prefixes to minimize Hamming distance.
If several prefixes have the same minimal distance, choose the lexicographically smaller prefix.
If prefixes is empty, return [None, None] for each query. If queries is empty, return [].

Input size limits: 1 <= n <= 16, 1 <= len(prefixes) <= 20000, 0 <= len(queries) <= 20000.
All strings in prefixes and queries have length n. prefixes contains unique strings; queries may contain duplicates.
The solution must handle the largest sizes in about a second.

Worked example:
prefixes = ['0000', '1111']
queries = ['0001', '1110']
return [['0000', 1], ['1111', 1]]
'''

ENTRY = "binary_trie_nearest_prefix_batch"

def brute(prefixes, queries):
    out = []
    for q in queries:
        best = None
        best_d = None
        for p in prefixes:
            d = sum(1 for a, b in zip(p, q) if a != b)
            if best_d is None or d < best_d or (d == best_d and p < best):
                best_d = d
                best = p
        if best is None:
            out.append([None, None])
        else:
            out.append([best, best_d])
    return out

def gen_small(rng):
    tuples = [
        (['0'], ['0']),
        (['0'], ['1']),
        (['0', '1'], ['0', '1']),
        (['00', '11'], ['00', '11', '01']),
        (['01', '10'], ['00']),
        (['00', '11'], ['01']),
        (['000', '111'], []),
        ([], ['0', '1']),
        (['0101', '1010', '0011'], ['0101', '1111']),
        (['0000', '1111'], ['0001', '1110']),
        (['0011', '1100'], ['0101']),
        (['0000', '1111', '0011'], ['0001', '1100']),
    ]
    while len(tuples) < 30:
        n = rng.randint(1, 4)
        m = rng.randint(1, 4)
        q = rng.randint(0, 4)
        prefixes = list({''.join(rng.choice('01') for _ in range(n)) for _ in range(m)})
        queries = [''.join(rng.choice('01') for _ in range(n)) for _ in range(q)]
        tuples.append((prefixes, queries))
    return tuples

def gen_large(rng):
    n = 16
    m = 20000
    q = 20000
    tuples = []
    for _ in range(3):
        prefixes = [format(i, '016b') for i in rng.sample(range(1 << n), m)]
        queries = [format(rng.randrange(1 << n), '016b') for _ in range(q)]
        tuples.append((prefixes, queries))
    return tuples
