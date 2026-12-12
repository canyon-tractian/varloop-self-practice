SPEC = '''
threaded_suffix_xor_rank_batch(nodes, queries)

nodes is a list of unique binary strings over {'0', '1'}. Every string in nodes has the same length n.
queries is a list of (q, k) tuples, where q is a binary string of length n and k is an integer with 0 <= k <= n.

For a query (q, k), compute the xor distance between q and each node a as the number of positions where a and q differ.
Return the 1-based lexicographic rank of the lexicographically smallest node a in nodes whose xor distance to q is at most k.
Lexicographic order is the usual order with '0' < '1'. Rank is the position of a in sorted(nodes).
If no node is within distance k, return 0 for that query.

Return a list of integers, one per query, in the same order as queries.

Limits: 1 <= n <= 128, 1 <= len(nodes) <= 3000, 1 <= len(queries) <= 3000, 0 <= k <= n.
All strings have length n. nodes contains unique strings.

Worked example:
nodes = ['001', '010', '110']
queries = [('000', 1), ('111', 0), ('010', 0)]
sorted(nodes) = ['001', '010', '110'], so ranks are 001 -> 1, 010 -> 2, 110 -> 3.
For ('000', 1), the closest candidates are '001' and '010'; the lexicographically smallest is '001', rank 1.
For ('111', 0), no node has distance 0, so return 0.
For ('010', 0), the only candidate is '010', rank 2.
Return [1, 0, 2].
'''

ENTRY = "threaded_suffix_xor_rank_batch"

def brute(nodes, queries):
    nodes = list(nodes)
    ordered = sorted(nodes)
    rank = {s: i + 1 for i, s in enumerate(ordered)}
    out = []
    for q, k in queries:
        best = None
        for a in nodes:
            d = sum(1 for x, y in zip(a, q) if x != y)
            if d <= k and (best is None or a < best):
                best = a
        out.append(rank[best] if best is not None else 0)
    return out

def gen_small(rng):
    tuples = [
        ([], []),
        ([], [('0', 0)]),
        (['0'], [('0', 0)]),
        (['0'], [('1', 0)]),
        (['0', '1'], [('0', 1)]),
        (['0', '1'], [('1', 0)]),
        (['01', '10'], [('00', 1)]),
        (['01', '10'], [('11', 1)]),
        (['01', '10'], [('00', 0)]),
        (['00', '11'], [('01', 1)]),
        (['00', '11'], [('01', 0)]),
        (['000', '111'], [('000', 3)]),
        (['000', '111'], [('111', 3)]),
        (['000', '111'], [('010', 1)]),
        (['000', '111'], [('010', 0)]),
        (['001', '010', '110'], [('000', 1), ('111', 0), ('010', 0)]),
        (['001', '010', '110'], [('000', 2)]),
        (['001', '010', '110'], [('111', 2)]),
        (['001', '010', '110'], [('111', 1)]),
        (['001', '010', '110'], [('000', 0)]),
        (['001', '010', '110'], [('010', 1)]),
        (['001', '010', '110'], [('001', 1)]),
        (['001', '010', '110'], [('110', 1)]),
        (['001', '010', '110'], [('000', 3)]),
        (['001', '010', '110'], [('111', 3)]),
        (['001', '010', '110'], []),
        (['001', '010', '110'], [('000', 1), ('000', 1)]),
        (['001', '010', '110'], [('010', 2)]),
        (['001', '010', '110'], [('111', 2), ('000', 1)]),
        (['001', '010', '110'], [('111', 2), ('010', 0)]),
    ]
    for _ in range(5):
        n = rng.randint(1, 4)
        nodes = list({''.join(rng.choice('01') for _ in range(n)) for _ in range(rng.randint(1, 5))})
        if not nodes:
            nodes = ['0']
        queries = [
            (''.join(rng.choice('01') for _ in range(n)), rng.randint(0, n))
            for _ in range(rng.randint(1, 3))
        ]
        tuples.append((nodes, queries))
    return tuples

def gen_large(rng):
    n = 128
    m = 3000
    tuples = []
    for _ in range(3):
        nodes = set()
        while len(nodes) < m:
            nodes.add(''.join(rng.choice('01') for _ in range(n)))
        nodes = list(nodes)
        queries = []
        for _ in range(m):
            q = ''.join(rng.choice('01') for _ in range(n))
            k = rng.randint(0, n)
            queries.append((q, k))
        tuples.append((nodes, queries))
    return tuples
