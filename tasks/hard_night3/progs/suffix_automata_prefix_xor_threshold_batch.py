SPEC = '''
suffix_automata_prefix_xor_threshold_batch(S, queries)

S is a string of hexadecimal digits ('0'-'9', 'a'-'f'), length n up to 200000.
queries is a list of m tuples (P, k), where P is a nonempty string of hexadecimal
digits, length up to 64, and k is an integer from 0 to 15. m is up to 2000.

For each query, find the smallest prefix length L (1 <= L <= n) such that:
  1. P occurs as a substring of S[:L], and
  2. the XOR of the first L hexadecimal digits of S, interpreted as integers, equals k.
Return a list of m integers in the same order as queries: the smallest such L,
or -1 if no such L exists.

Input size limits: n <= 200000, m <= 2000, |P| <= 64, k in [0, 15].
The solution must handle the largest inputs in about one second.

Worked example:
S = "ab"
queries = [("ab", 1), ("a", 10)]
The prefix XORs are pref[0]=0, pref[1]=10, pref[2]=10^11=1.
For ("ab", 1), the first L with P occurring and pref[L]=1 is L=2.
For ("a", 10), the first such L is L=1.
Return [2, 1].
'''

ENTRY = "suffix_automata_prefix_xor_threshold_batch"

def brute(S, queries):
    vals = [int(ch, 16) for ch in S]
    pref = [0] * (len(vals) + 1)
    acc = 0
    for i, v in enumerate(vals, start=1):
        acc ^= v
        pref[i] = acc
    out = []
    for P, k in queries:
        found = -1
        for L in range(len(P), len(S) + 1):
            if P in S[:L] and pref[L] == k:
                found = L
                break
        out.append(found)
    return out

def gen_small(rng):
    tuples = [
        ("", [("a", 0)]),
        ("a", [("a", 10)]),
        ("a", [("a", 0)]),
        ("f", [("f", 15)]),
        ("ff", [("f", 0)]),
        ("ab", [("ab", 1), ("a", 10)]),
        ("ab", [("ba", 0)]),
        ("abc", [("abcd", 0)]),
        ("0123456789abcdef", [("0123456789abcdef", 0)]),
        ("0123456789abcdef", [("0123456789abcdef", 1)]),
        ("aaaa", [("aa", 0), ("aaaa", 0)]),
        ("1234", [("1234", 15), ("1234", 0)]),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 8)
        S = "".join(rng.choice("0123456789abcdef") for _ in range(n))
        queries = []
        for _ in range(rng.randint(1, 3)):
            plen = rng.randint(1, 3)
            P = "".join(rng.choice("0123456789abcdef") for _ in range(plen))
            k = rng.randint(0, 15)
            queries.append((P, k))
        tuples.append((S, queries))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 200000
        S = "".join(rng.choice("0123456789abcdef") for _ in range(n))
        queries = []
        for _ in range(1500):
            plen = rng.randint(6, 10)
            if rng.random() < 0.85:
                start = rng.randint(0, n - plen)
                P = S[start:start + plen]
            else:
                P = "".join(rng.choice("0123456789abcdef") for _ in range(plen))
            k = rng.randint(0, 15)
            queries.append((P, k))
        tuples.append((S, queries))
    return tuples
