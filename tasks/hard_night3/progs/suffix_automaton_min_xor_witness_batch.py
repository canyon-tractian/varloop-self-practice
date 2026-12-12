import random

SPEC = '''
suffix_automaton_min_xor_witness_batch(s, queries)

s is a binary string over {'0', '1'}. For a substring t, value(t) = int(t, 2).
Each query is a tuple (l, r, k), with 0 <= l <= r <= len(s) and k >= 1.
Consider all substrings a, b of s[l:r] whose length is at least k.
A valid pair has value(a) != value(b). The XOR of the pair is value(a) XOR value(b).
Return one result per query, in query order. Each result is either None or a tuple (xor_value, a, b).
If no valid pair exists, return None.
Otherwise choose the pair with minimal xor_value. Among ties, choose the pair with lexicographically smaller a, then lexicographically smaller b, with a <= b lexicographically.
Input limits: len(s) <= 3000, len(queries) <= 200, 0 <= l <= r <= len(s), k >= 1.
The solution must handle the largest inputs in about one second.

Worked example:
s = '10', queries = [(0, 2, 1)]
substrings of length >= 1 are '1', '0', '10' with values 1, 0, 2.
The minimal XOR is 1, achieved by ('0', '1').
Return [(1, '0', '1')].
'''

ENTRY = "suffix_automaton_min_xor_witness_batch"


def brute(s, queries):
    results = []
    n = len(s)
    for l, r, k in queries:
        substrings = []
        for i in range(l, r):
            for j in range(i + k, r + 1):
                substrings.append(s[i:j])
        values = [int(t, 2) for t in substrings]
        best = None
        m = len(substrings)
        for i in range(m):
            a = substrings[i]
            va = values[i]
            for j in range(i + 1, m):
                b = substrings[j]
                vb = values[j]
                if va == vb:
                    continue
                if a > b:
                    continue
                key = (va ^ vb, a, b)
                if best is None or key < best:
                    best = key
        if best is None:
            results.append(None)
        else:
            results.append(best)
    return results


def gen_small(rng):
    return [
        ('', [(0, 0, 1)]),
        ('0', [(0, 1, 1)]),
        ('1', [(0, 1, 1)]),
        ('01', [(0, 2, 1)]),
        ('10', [(0, 2, 1)]),
        ('00', [(0, 2, 1)]),
        ('11', [(0, 2, 1)]),
        ('010', [(0, 3, 1)]),
        ('011', [(0, 3, 2)]),
        ('011', [(0, 3, 1)]),
        ('001', [(0, 3, 2)]),
        ('101', [(0, 3, 2)]),
        ('0011', [(0, 4, 2)]),
        ('0101', [(0, 4, 2)]),
        ('0001', [(0, 4, 3)]),
        ('1110', [(0, 4, 3)]),
        ('010', [(0, 2, 1)]),
        ('010', [(1, 3, 1)]),
        ('010', [(0, 3, 3)]),
        ('010', [(0, 3, 2)]),
        ('0011', [(0, 4, 1)]),
        ('1100', [(0, 4, 1)]),
        ('1010', [(0, 4, 2)]),
        ('0000', [(0, 4, 2)]),
        ('1111', [(0, 4, 2)]),
        ('0100', [(0, 4, 2)]),
        ('0010', [(0, 4, 2)]),
        ('0110', [(0, 4, 2)]),
        ('1001', [(0, 4, 2)]),
        ('1011', [(0, 4, 2)]),
    ]


def gen_large(rng):
    out = []
    for _ in range(3):
        n = 3000
        s = ''.join(rng.choice('01') for _ in range(n))
        queries = []
        for _ in range(200):
            l = rng.randrange(0, n + 1)
            r = rng.randrange(l, n + 1)
            queries.append((l, r, 1))
        out.append((s, queries))
    return out
