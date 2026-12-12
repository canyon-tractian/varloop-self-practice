SPEC = '''
rolling_xor_lcp_window_recolor(n, values, queries)

You are given a circular array a of length n (1 <= n <= 200000), initialized from values (length n, each 0 <= values[i] <= 255). A window query ('cost' | 'xorrank' | 'lcp', l, r) denotes the clockwise window w = [a[l], a[l+1 mod n], ..., a[r]], with length len = ((r - l) mod n) + 1. The window is always nonempty.

Queries are tuples:
- ('recolor', i, v): set a[i] = v (0 <= i < n, 0 <= v <= 255). Output None.
- ('cost', l, r): output sum_{j=0}^{len-2} abs(w[j] - w[j+1]). For len == 1 output 0.
- ('xorrank', l, r): let x = w[0] ^ w[1] ^ ... ^ w[len-1]; output the number of elements in w that are strictly greater than x.
- ('lcp', l, r): output the largest integer k with 0 <= k < len such that w[t] == w[len-k+t] for all 0 <= t < k. For len <= 1 this is 0.

Return a list of length len(queries), one output per query in order.

Limits: 1 <= n <= 200000, 1 <= len(queries) <= 200000, values and recolor values are 0..255, and all indices l, r, i are valid. A correct solution must handle the largest inputs in about one second.

Worked example:
n = 4, values = [1, 2, 1, 2],
queries = [('cost', 0, 1), ('xorrank', 0, 1), ('lcp', 0, 1), ('recolor', 1, 9), ('cost', 0, 1), ('xorrank', 0, 1), ('lcp', 0, 1)]
Output: [1, 0, 0, None, 8, 1, 0]
'''

ENTRY = "rolling_xor_lcp_window_recolor"

def brute(n, values, queries):
    a = list(values)
    out = []
    for q in queries:
        if q[0] == 'recolor':
            _, i, v = q
            a[i] = v
            out.append(None)
            continue
        typ, l, r = q[0], q[1], q[2]
        w = []
        idx = l
        for _ in range(((r - l) % n) + 1):
            w.append(a[idx])
            idx = (idx + 1) % n
        if typ == 'cost':
            out.append(sum(abs(w[j] - w[j + 1]) for j in range(len(w) - 1)))
        elif typ == 'xorrank':
            x = 0
            for v in w:
                x ^= v
            out.append(sum(1 for v in w if v > x))
        elif typ == 'lcp':
            L = len(w)
            ans = 0
            for k in range(L - 1, -1, -1):
                if all(w[t] == w[L - k + t] for t in range(k)):
                    ans = k
                    break
            out.append(ans)
        else:
            raise ValueError('unknown query')
    return out

def gen_small(rng):
    cases = []
    cases.append((1, [7], [('cost', 0, 0), ('xorrank', 0, 0), ('lcp', 0, 0), ('recolor', 0, 9), ('cost', 0, 0), ('xorrank', 0, 0), ('lcp', 0, 0)]))
    cases.append((2, [5, 5], [('cost', 0, 1), ('xorrank', 0, 1), ('lcp', 0, 1), ('lcp', 1, 0)]))
    cases.append((2, [5, 6], [('cost', 0, 1), ('xorrank', 0, 1), ('lcp', 0, 1), ('cost', 1, 0), ('lcp', 1, 0)]))
    cases.append((3, [4, 4, 4], [('cost', 0, 2), ('xorrank', 0, 2), ('lcp', 0, 2), ('lcp', 2, 0)]))
    cases.append((4, [1, 2, 1, 2], [('cost', 0, 3), ('xorrank', 0, 3), ('lcp', 0, 3), ('lcp', 3, 0)]))
    cases.append((5, [9, 8, 7, 6, 5], [('cost', 0, 4), ('xorrank', 0, 4), ('lcp', 0, 4), ('lcp', 4, 0), ('recolor', 2, 9), ('lcp', 0, 4)]))
    cases.append((6, [0, 255, 0, 255, 0, 255], [('cost', 0, 5), ('xorrank', 0, 5), ('lcp', 0, 5), ('lcp', 5, 0)]))
    cases.append((7, [3, 3, 3, 3, 3, 3, 3], [('cost', 0, 6), ('xorrank', 0, 6), ('lcp', 0, 6), ('lcp', 6, 0)]))
    cases.append((8, [1, 2, 3, 4, 5, 6, 7, 8], [('cost', 2, 5), ('xorrank', 2, 5), ('lcp', 2, 5), ('cost', 7, 1), ('lcp', 7, 1)]))
    while len(cases) < 30:
        n = rng.randint(1, 6)
        values = [rng.randint(0, 3) for _ in range(n)]
        q = []
        for _ in range(rng.randint(1, 10)):
            op = rng.choice(['cost', 'xorrank', 'lcp', 'recolor'])
            if op == 'recolor':
                q.append(('recolor', rng.randrange(n), rng.randint(0, 3)))
            else:
                q.append((op, rng.randrange(n), rng.randrange(n)))
        cases.append((n, values, q))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        values = [rng.randint(0, 255) for _ in range(n)]
        queries = []
        for _ in range(200000):
            op = rng.choice(['cost', 'xorrank', 'lcp', 'recolor'])
            if op == 'recolor':
                queries.append(('recolor', rng.randrange(n), rng.randint(0, 255)))
            else:
                queries.append((op, rng.randrange(n), rng.randrange(n)))
        cases.append((n, values, queries))
    return cases
