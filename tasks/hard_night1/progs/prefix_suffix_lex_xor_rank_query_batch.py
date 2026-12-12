SPEC = '''
prefix_suffix_lex_xor_rank_query_batch(A, queries)

You are given a list A of n nonnegative integers and a list queries of triples (l, r, x).
Positions are 0-based and inclusive.

Define the prefix xor at position i as P[i] = A[0] XOR A[1] XOR ... XOR A[i].
For an integer v, let key(v) be the binary representation of v without leading zeros; key(0) is "0".
Lexicographic order on keys compares characters left to right; if one key is a prefix of another, the shorter key is smaller.

For each query (l, r, x):
1. Consider positions p in [l, r] whose prefix xor P[p] is <= x as integer.
2. Among those candidate positions, find the minimal key k = min key(P[p]).
3. Let S be the set of candidate positions whose key equals k.
4. Let remaining be all positions in [l, r] not in S.
5. Let hash be XOR of A[p] over all p in remaining. If S is empty, remaining is all positions in [l, r].
6. Append (len(S), hash) to the output.

Return a list of (count, hash) tuples, one per query, in query order.

Input limits: 0 <= n <= 200000; 0 <= len(queries) <= 50000; 0 <= A[i] <= 1000000000; 0 <= x <= 1000000000; for every query, 0 <= l <= r < n. The solution must handle the largest sizes in about one second.

Worked example:
A = [3, 1, 2]
queries = [(0, 2, 2), (0, 2, 3), (0, 1, 3)]
P = [3, 2, 0]
keys = ["11", "10", "0"]
Output = [(1, 2), (1, 2), (1, 3)]
'''

ENTRY = "prefix_suffix_lex_xor_rank_query_batch"

def brute(A, queries):
    P = []
    acc = 0
    for a in A:
        acc ^= a
        P.append(acc)
    keys = [format(v, "b") for v in P]
    out = []
    for l, r, x in queries:
        best_key = None
        for p in range(l, r + 1):
            if P[p] <= x:
                k = keys[p]
                if best_key is None or k < best_key:
                    best_key = k
        if best_key is None:
            s = set()
        else:
            s = {p for p in range(l, r + 1) if P[p] <= x and keys[p] == best_key}
        h = 0
        for p in range(l, r + 1):
            if p not in s:
                h ^= A[p]
        out.append((len(s), h))
    return out

def gen_small(rng):
    cases = [
        ([], []),
        ([5], [(0, 0, 5)]),
        ([5], [(0, 0, 4)]),
        ([1, 1], [(0, 1, 1)]),
        ([2, 3], [(0, 1, 3)]),
        ([1, 1, 1, 1], [(0, 3, 1)]),
        ([0, 5], [(0, 1, 0)]),
        ([7, 8], [(0, 1, 100)]),
        ([9, 9, 9, 9, 9], [(0, 4, 9)]),
        ([4, 4, 4], [(0, 2, 3)]),
        ([6, 2, 7], [(1, 2, 6)]),
        ([0, 0, 0], [(0, 2, 0)]),
    ]
    for _ in range(30):
        n = rng.randint(0, 6)
        A = [rng.randint(0, 7) for _ in range(n)]
        q = rng.randint(0, 5)
        queries = []
        for _ in range(q):
            if n == 0:
                continue
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            x = rng.randint(0, 7)
            queries.append((l, r, x))
        cases.append((A, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        A = [rng.randint(0, 1000000000) for _ in range(n)]
        q = 50000
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            x = rng.randint(0, 1000000000)
            queries.append((l, r, x))
        cases.append((A, queries))
    return cases
