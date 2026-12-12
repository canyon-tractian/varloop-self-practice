SPEC = '''
sliding_window_pair_min_distance(a, w, m)

Input:
- a: a list of n integers.
- w: integer window size. If n < w, return [].
- m: integer nonnegative matching size.

For each contiguous window b = a[s:s+w], 0 <= s <= n-w, compute:
- freq(v): number of occurrences of value v in b.
- adj(v): number of indices i with 1 <= i <= w-1 such that b[i] == b[i+1] == v.

For two distinct values x and y, a frequency-constrained matching of size at least m exists iff min(freq(x), freq(y)) >= m.
The pair (x, y) is admissible iff:
- min(freq(x), freq(y)) >= m, and
- adj(x) != adj(y) or freq(x) != freq(y).

Return a list of length max(0, n - w + 1). For each window, return the minimum |x - y| over all admissible pairs (x, y); return -1 if no admissible pair exists.

Input limits: 0 <= n <= 150000, 1 <= w <= 120, 0 <= m <= w, and values are integers in [-10^9, 10^9]. The largest cases must be handled in about a second.

Worked example:
a = [1, 3, 3, 5], w = 4, m = 1.
Window b = (1, 3, 3, 5).
freq: 1 -> 1, 3 -> 2, 5 -> 1.
adj: adj(1) = 0, adj(3) = 1, adj(5) = 0.
Admissible pairs: (1, 3) with difference 2, and (3, 5) with difference 2.
Pair (1, 5) is not admissible because freq and adj are equal.
Return [2].
'''

ENTRY = "sliding_window_pair_min_distance"

def brute(a, w, m):
    n = len(a)
    if w < 1 or m < 0 or n < w:
        return []
    out = []
    for start in range(0, n - w + 1):
        b = a[start:start + w]
        freq = {}
        for v in b:
            freq[v] = freq.get(v, 0) + 1
        adj = {v: 0 for v in freq}
        for i in range(w - 1):
            if b[i] == b[i + 1]:
                adj[b[i]] += 1
        vals = list(freq.keys())
        best = None
        for i in range(len(vals)):
            x = vals[i]
            fx = freq[x]
            ax = adj[x]
            for j in range(i + 1, len(vals)):
                y = vals[j]
                fy = freq[y]
                ay = adj[y]
                if (fx if fx < fy else fy) < m:
                    continue
                if not (ax != ay or fx != fy):
                    continue
                d = x - y
                if d < 0:
                    d = -d
                if best is None or d < best:
                    best = d
        out.append(-1 if best is None else best)
    return out

def gen_small(rng):
    return [
        ([], 1, 0),
        ([], 2, 1),
        ([5], 1, 0),
        ([5], 1, 1),
        ([7], 1, 0),
        ([1, 2], 2, 0),
        ([1, 2], 2, 1),
        ([1, 2], 2, 2),
        ([1, 2, 3], 2, 1),
        ([1, 2, 2, 4], 4, 2),
        ([1, 3, 3, 5], 4, 1),
        ([1, 1, 2, 2], 4, 2),
        ([1, 1, 2, 3], 4, 1),
        ([10, 20, 20, 30], 4, 1),
        ([1, 2, 3, 4], 4, 0),
        ([1, 1, 2, 2, 3, 3], 6, 2),
        ([1, 1, 2, 2, 3, 3], 6, 1),
        ([1, 1, 2, 3, 3, 4], 6, 1),
        ([5, 5, 9, 9], 4, 2),
        ([5, 5, 9, 10], 4, 1),
        ([100, 200, 200, 300], 4, 1),
        ([1, 2, 2, 2, 3], 5, 2),
        ([1, 2, 2, 2, 3, 3], 6, 2),
        ([1, 2, 2, 3, 3, 4], 6, 2),
        ([1, 2, 2, 3, 3, 5], 6, 2),
        ([1, 2, 2, 3, 4, 4], 6, 2),
        ([1, 2, 3, 4, 5], 5, 1),
        ([1, 1, 2, 2, 2, 3], 6, 2),
        ([1, 1, 2, 2, 3, 3, 4, 4], 8, 2),
        ([10 ** 9, 10 ** 9 + 1, 10 ** 9 + 1], 3, 1),
        ([-10 ** 9, -10 ** 9 + 5, -10 ** 9 + 5], 3, 1),
        ([0, 0, 1, 1, 2, 2], 6, 2),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 150000
        w = 120
        m = 2
        a = [rng.randint(1, 120) for _ in range(n)]
        cases.append((a, w, m))
    return cases
