SPEC = '''
weighted_interval_dp_with_segment_selection(n, intervals)

You are given a line of positions 1..n and a list of intervals. Each interval is [l, r, w, v], meaning it covers the inclusive positions l through r, has weight w and value v.

Return a tuple (max_weight, max_value): the maximum total weight achievable by a valid chosen set of intervals, and, among all valid chosen sets achieving that maximum weight, the maximum total value.

Rules:
- 1 <= n <= 2000.
- 0 <= len(intervals) <= 1500.
- Each interval satisfies 1 <= l <= r <= n, and 0 <= w, v <= 10^9.
- Two intervals are disjoint iff r_i < l_j or r_j < l_i.
- Interval i contains interval j iff l_i <= l_j and r_j <= r_i.
- A chosen set S is valid iff either:
  1. all intervals in S are pairwise disjoint, or
  2. there is one chosen interval c such that every other chosen interval is contained in c and the other chosen intervals are pairwise disjoint.
- The empty set is valid with weight 0 and value 0.
- Maximize the sum of weights. If several valid sets have the same maximum weight, maximize the sum of values.

Input size limits: n <= 2000, len(intervals) <= 1500, w and v <= 10^9. The solution must handle the largest sizes in about one second.

Worked example:
weighted_interval_dp_with_segment_selection(5, [[1, 5, 100, 1000], [1, 2, 10, 20], [3, 4, 30, 40], [5, 5, 50, 60]])
returns (190, 1120), by choosing the interval [1, 5] as the covering interval and the disjoint intervals [1, 2], [3, 4], and [5, 5] inside it.
'''

ENTRY = "weighted_interval_dp_with_segment_selection"

def brute(n, intervals):
    m = len(intervals)
    best_w = 0
    best_v = 0
    for mask in range(1, 1 << m):
        chosen = [i for i in range(m) if (mask >> i) & 1]

        disjoint = True
        for a in range(len(chosen)):
            for b in range(a + 1, len(chosen)):
                i = chosen[a]
                j = chosen[b]
                li, ri = intervals[i][0], intervals[i][1]
                lj, rj = intervals[j][0], intervals[j][1]
                if not (ri < lj or rj < li):
                    disjoint = False
                    break
            if not disjoint:
                break

        valid = disjoint
        if not valid:
            for c in chosen:
                lc, rc = intervals[c][0], intervals[c][1]
                others = [i for i in chosen if i != c]
                contained = True
                for i in others:
                    li, ri = intervals[i][0], intervals[i][1]
                    if not (lc <= li and ri <= rc):
                        contained = False
                        break
                if not contained:
                    continue
                others_disjoint = True
                for a in range(len(others)):
                    for b in range(a + 1, len(others)):
                        i = others[a]
                        j = others[b]
                        li, ri = intervals[i][0], intervals[i][1]
                        lj, rj = intervals[j][0], intervals[j][1]
                        if not (ri < lj or rj < li):
                            others_disjoint = False
                            break
                    if not others_disjoint:
                        break
                if others_disjoint:
                    valid = True
                    break

        if valid:
            w = 0
            v = 0
            for i in chosen:
                w += intervals[i][2]
                v += intervals[i][3]
            if w > best_w or (w == best_w and v > best_v):
                best_w = w
                best_v = v
    return (best_w, best_v)

def gen_small(rng):
    cases = [
        (1, []),
        (1, [[1, 1, 5, 7]]),
        (2, [[1, 1, 3, 1], [2, 2, 4, 2]]),
        (3, [[1, 3, 10, 100], [1, 1, 5, 50], [3, 3, 6, 60]]),
        (3, [[1, 2, 5, 10], [2, 3, 5, 20]]),
        (4, [[1, 4, 100, 1000], [1, 2, 10, 100], [3, 4, 20, 200]]),
        (4, [[1, 4, 100, 1000], [1, 2, 10, 100], [2, 3, 20, 200], [3, 4, 30, 300]]),
        (5, [[1, 5, 100, 100], [1, 2, 10, 10], [3, 4, 20, 20], [5, 5, 30, 30]]),
        (5, [[1, 5, 100, 100], [1, 2, 10, 10], [2, 3, 20, 20]]),
        (3, [[1, 2, 7, 9], [1, 2, 7, 8]]),
        (3, [[1, 2, 7, 9], [1, 2, 7, 10]]),
        (4, [[1, 2, 5, 100], [2, 3, 5, 50], [3, 4, 5, 25]]),
        (4, [[1, 2, 5, 100], [3, 4, 5, 50], [1, 4, 100, 1000]]),
        (6, [[1, 6, 1000, 1000], [1, 2, 100, 10], [3, 4, 200, 20], [5, 6, 300, 30]]),
        (6, [[1, 6, 1000, 1000], [1, 2, 100, 10], [2, 3, 200, 20], [4, 6, 300, 30]]),
        (2, [[1, 2, 1, 1], [1, 2, 2, 2], [1, 2, 3, 3]]),
        (5, [[1, 5, 50, 500], [1, 5, 40, 400], [2, 4, 30, 300]]),
        (5, [[1, 2, 10, 10], [2, 3, 10, 10], [3, 4, 10, 10], [4, 5, 10, 10]]),
        (5, [[1, 2, 10, 10], [3, 4, 10, 10], [5, 5, 10, 10]]),
        (5, [[1, 5, 10, 10], [1, 5, 20, 20], [1, 5, 30, 30]]),
        (5, [[1, 5, 10, 10], [2, 4, 100, 1000], [3, 3, 1000, 1]]),
        (5, [[1, 5, 10, 10], [2, 4, 100, 1000], [3, 3, 1000, 1], [4, 4, 1000, 1]]),
        (4, [[1, 4, 0, 0], [1, 2, 0, 5], [3, 4, 0, 7]]),
        (4, [[1, 4, 10, 10], [1, 4, 10, 20], [1, 4, 10, 30]]),
        (3, [[1, 3, 1, 1], [1, 3, 1, 2], [1, 3, 1, 3]]),
        (2, [[1, 2, 0, 100], [1, 2, 0, 200]]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 4)
        m = rng.randint(0, 4)
        intervals = []
        for _ in range(m):
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            w = rng.randint(0, 20)
            v = rng.randint(0, 20)
            intervals.append([l, r, w, v])
        cases.append((n, intervals))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        m = 1500
        intervals = []
        for _ in range(m):
            l = rng.randint(1, n)
            r = rng.randint(l, n)
            w = rng.randint(0, 10 ** 9)
            v = rng.randint(0, 10 ** 9)
            intervals.append([l, r, w, v])
        cases.append((n, intervals))
    return cases
