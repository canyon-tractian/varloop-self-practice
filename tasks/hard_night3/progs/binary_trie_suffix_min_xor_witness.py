import random

SPEC = '''
binary_trie_suffix_min_xor_witness(dictionary, queries)

dictionary is a list of binary strings. All strings have the same length n, where 1 <= n <= 64.
queries is a list of tuples (q, k, lo, hi):
  q is a binary string of length n,
  k is an integer budget, 0 <= k <= 2**n,
  lo and hi are inclusive integer indices into dictionary, 0 <= lo <= hi < len(dictionary).

For each query, consider dictionary[lo:hi+1]. Compute the integer value of the bitwise xor between q and each candidate string. A candidate is valid when that xor value is strictly below k. Return the lexicographically smallest valid candidate string. If no candidate is valid, return None.

Return a list with one result per query, in the same order as queries.

Input limits: len(dictionary) up to 200000, len(queries) up to 200, n up to 64. A solution must handle the largest sizes in about a second.

Worked example:
dictionary = ['001', '010', '011']
queries = [('000', 2, 0, 2), ('111', 1, 0, 2)]
Results:
  for ('000', 2, 0, 2): xor values are 1, 2, 3; only '001' has xor < 2, so return '001'.
  for ('111', 1, 0, 2): xor values are 7, 5, 4; none is < 1, so return None.
Return ['001', None].
'''

ENTRY = "binary_trie_suffix_min_xor_witness"

def brute(dictionary, queries):
    results = []
    for q, k, lo, hi in queries:
        best = None
        q_int = int(q, 2)
        for i in range(lo, hi + 1):
            s = dictionary[i]
            x = q_int ^ int(s, 2)
            if x < k:
                if best is None or s < best:
                    best = s
        results.append(best)
    return results

def gen_small(rng):
    tuples = [
        ([], []),
        (['0'], [('0', 1, 0, 0)]),
        (['0', '1'], [('0', 1, 0, 1)]),
        (['1', '0'], [('0', 1, 0, 1)]),
        (['01', '10'], [('00', 2, 0, 1)]),
        (['00', '00'], [('00', 1, 0, 1)]),
        (['0', '1'], [('0', 0, 0, 1)]),
        (['10', '01'], [('00', 100, 0, 1)]),
        (['00', '11'], [('00', 100, 1, 1)]),
        (['00', '01'], [('00', 100, 0, 0)]),
        (['101'], [('101', 1, 0, 0)]),
        (['1'], [('0', 1, 0, 0)]),
        (['1'], [('0', 2, 0, 0)]),
        (['000', '001', '010'], [('000', 2, 0, 2)]),
        (['010'], [('000', 2, 0, 0)]),
        (['010'], [('000', 3, 0, 0)]),
        (['11'], [('00', 1, 0, 0)]),
        (['111', '110', '101'], [('000', 8, 0, 2)]),
        (['000', '100', '010', '001'], [('111', 7, 0, 3)]),
        (['abc'], []),
    ]
    # Fix the last tuple to be valid binary.
    tuples[-1] = (['000'], [])
    for _ in range(15):
        n = rng.choice([1, 2, 3])
        m = rng.randint(0, 5)
        dictionary = [''.join(rng.choice('01') for _ in range(n)) for _ in range(m)]
        queries = []
        for _ in range(rng.randint(0, 3)):
            q = ''.join(rng.choice('01') for _ in range(n))
            k = rng.randint(0, (1 << n) + 1)
            if m == 0:
                lo = hi = 0
            else:
                lo = rng.randint(0, m - 1)
                hi = rng.randint(lo, m - 1)
            queries.append((q, k, lo, hi))
        tuples.append((dictionary, queries))
    return tuples

def gen_large(rng):
    n = 64
    m = 200000
    qcount = 200
    result = []
    for _ in range(3):
        dictionary = [''.join(rng.choice('01') for _ in range(n)) for _ in range(m)]
        queries = []
        for _ in range(qcount):
            q = ''.join(rng.choice('01') for _ in range(n))
            k = rng.getrandbits(n)
            lo = rng.randint(0, m - 1)
            hi = rng.randint(lo, m - 1)
            queries.append((q, k, lo, hi))
        result.append((dictionary, queries))
    return result
