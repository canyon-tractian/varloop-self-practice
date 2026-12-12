SPEC = '''
convex_hull_xor_nearest_batch(candidates, queries)

candidates and queries are lists of binary strings over {'0', '1'}. Every string has the same length n. The xor distance between two strings is the number of positions where their bits differ.

For each query, find a candidate with minimal xor distance. If several candidates attain that minimum, choose the candidate with the smallest index in candidates. Return a list of candidate indices, one per query, in query order. If candidates is empty, return []. If queries is empty, return [].

Input limits: 1 <= n <= 64; 0 <= len(candidates) <= 4000; 0 <= len(queries) <= 4000. The largest allowed case is n = 64, len(candidates) = 4000, len(queries) = 4000, and a correct solution must handle it in about one second.

Worked example:
candidates = ['000', '111', '010']
queries = ['001', '110']
Return [0, 1].
Reason: '001' is distance 1 from '000' and distance 2 from the others, so choose index 0. '110' is distance 1 from both '111' and '010'; the tie is broken by the lower candidate index, so choose index 1.
'''

ENTRY = "convex_hull_xor_nearest_batch"

def brute(candidates, queries):
    if not candidates:
        return []
    if not queries:
        return []
    n = len(candidates[0])
    out = []
    for q in queries:
        best_dist = None
        best_idx = None
        for i, c in enumerate(candidates):
            d = 0
            for j in range(n):
                if c[j] != q[j]:
                    d += 1
            if best_dist is None or d < best_dist:
                best_dist = d
                best_idx = i
        out.append(best_idx)
    return out

def gen_small(rng):
    tuples = [
        ([], ['0']),
        (['0'], []),
        ([], []),
        (['0'], ['0']),
        (['0', '1'], ['0']),
        (['0', '1'], ['1']),
        (['00', '11'], ['01']),
        (['00', '11', '01'], ['10']),
        (['000', '000'], ['111']),
        (['111', '111'], ['000']),
        (['101'], ['010']),
        (['010', '101', '110'], ['001']),
        (['001', '010', '100'], ['111']),
        (['011', '100'], ['111', '000']),
        (['001'], ['001', '010', '100', '111']),
    ]
    for _ in range(15):
        n = rng.randint(1, 3)
        c = rng.randint(1, 4)
        q = rng.randint(1, 4)
        candidates = [''.join(rng.choice('01') for _ in range(n)) for _ in range(c)]
        queries = [''.join(rng.choice('01') for _ in range(n)) for _ in range(q)]
        tuples.append((candidates, queries))
    return tuples

def gen_large(rng):
    n = 64
    c = 4000
    q = 4000
    tuples = []
    for _ in range(3):
        candidates = [''.join(rng.choice('01') for _ in range(n)) for _ in range(c)]
        queries = [''.join(rng.choice('01') for _ in range(n)) for _ in range(q)]
        tuples.append((candidates, queries))
    return tuples
