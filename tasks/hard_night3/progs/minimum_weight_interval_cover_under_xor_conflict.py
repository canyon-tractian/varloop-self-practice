SPEC = '''
minimum_weight_interval_cover_under_xor_conflict(intervals, candidates, conflicts)

intervals: list of tuples (l, r, w, b), where 0 <= l <= r <= 10^9, 1 <= w <= 10^9, and b in {0, 1}.
candidates: list of tuples (l, r, req), where 0 <= l <= r <= 10^9 and req in {0, 1}.
conflicts: list of unordered pairs of interval indices that may not both be chosen.

Return a tuple (total_weight, chosen_indices), or None if no choice works.
chosen_indices is the sorted list of indices into intervals.
The chosen intervals must not include both members of any conflict pair.
For each candidate (cl, cr, req), let stabbed be the chosen intervals i such that
max(intervals[i].l, cl) <= min(intervals[i].r, cr).
The xor/parity of intervals[i].b over stabbed must equal req.
Minimize the sum of chosen weights. Among minimum-weight choices, return the
lexicographically smallest sorted chosen_indices list.

Input limits: len(intervals) and len(candidates) are at most 2000; conflicts are at most 60000 pairs;
coordinates are at most 10^9; weights are at most 10^9.
Guarantee: intervals and candidates are laminar (any two intervals are disjoint or nested), and conflicts
are exactly all intersecting pairs among intervals. The solution must handle the largest sizes in about a second.

Worked example:
intervals = [(0, 10, 5, 1), (2, 8, 3, 1), (20, 30, 7, 0)]
candidates = [(0, 10, 1), (2, 8, 1)]
conflicts = [(0, 1)]
returns (3, [1])
'''

ENTRY = "minimum_weight_interval_cover_under_xor_conflict"

def brute(intervals, candidates, conflicts):
    n = len(intervals)
    conflict_set = set()
    for pair in conflicts:
        a, b = pair
        conflict_set.add((a, b) if a <= b else (b, a))

    best = None
    for mask in range(0, 1 << n):
        chosen = [i for i in range(n) if (mask >> i) & 1]
        ok = True
        for i in range(len(chosen)):
            for j in range(i + 1, len(chosen)):
                if (chosen[i], chosen[j]) in conflict_set:
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue

        total = 0
        for i in chosen:
            total += intervals[i][2]

        ok = True
        for cand in candidates:
            cl, cr, req = cand
            parity = 0
            for i in chosen:
                l, r, w, b = intervals[i]
                if max(l, cl) <= min(r, cr):
                    parity ^= b
            if parity != req:
                ok = False
                break
        if not ok:
            continue

        key = (total, chosen)
        if best is None or key < best:
            best = key
    return best

def gen_small(rng):
    tuples = [
        ([], [], []),
        ([(0, 5, 10, 1)], [], []),
        ([(0, 5, 10, 1)], [(0, 5, 1)], []),
        ([(0, 5, 10, 1)], [(0, 5, 0)], []),
        ([(0, 5, 10, 1), (0, 5, 20, 1)], [(0, 5, 1)], [(0, 1)]),
        ([(0, 10, 5, 1), (2, 8, 3, 1), (20, 30, 7, 0)], [(0, 10, 1), (2, 8, 1)], [(0, 1)]),
        ([(0, 10, 5, 0)], [(0, 10, 1)], []),
        ([(0, 10, 5, 1)], [(0, 10, 0)], []),
    ]

    def make_laminar(count, width, rng):
        intervals = [(0, width, 0)]
        while len(intervals) < count:
            idx = rng.randrange(len(intervals))
            l, r, _ = intervals[idx]
            if r - l < 2:
                continue
            mid = (l + r) // 2 + rng.randint(-1, 1)
            mid = min(max(mid, l + 1), r - 1)
            intervals[idx] = (l, mid, 0)
            intervals.append((mid, r, 0))
        return intervals

    for _ in range(30):
        width = 6
        n = rng.randint(1, 6)
        m = rng.randint(0, 6)
        raw_intervals = make_laminar(n, width, rng)
        intervals = [(l, r, rng.randint(1, 20), rng.randint(0, 1)) for l, r, _ in raw_intervals]
        raw_candidates = make_laminar(m, width, rng) if m else []
        candidates = [(l, r, rng.randint(0, 1)) for l, r, _ in raw_candidates]
        conflicts = []
        for i in range(len(intervals)):
            for j in range(i + 1, len(intervals)):
                li, ri, _, _ = intervals[i]
                lj, rj, _, _ = intervals[j]
                if (li <= lj and rj <= ri) or (lj <= li and ri <= rj):
                    conflicts.append((i, j))
        tuples.append((intervals, candidates, conflicts))
    return tuples

def gen_large(rng):
    out = []
    for _ in range(3):
        width = 2000
        n = 2000
        m = 2000

        intervals = [(0, width, 0)]
        while len(intervals) < n:
            idx = rng.randrange(len(intervals))
            l, r, _ = intervals[idx]
            if r - l < 2:
                continue
            mid = (l + r) // 2 + rng.randint(-1, 1)
            mid = min(max(mid, l + 1), r - 1)
            intervals[idx] = (l, mid, 0)
            intervals.append((mid, r, 0))
        intervals = [(l, r, rng.randint(1, 10**9), rng.randint(0, 1)) for l, r, _ in intervals]

        candidates = [(0, width, 0)]
        while len(candidates) < m:
            idx = rng.randrange(len(candidates))
            l, r, _ = candidates[idx]
            if r - l < 2:
                continue
            mid = (l + r) // 2 + rng.randint(-1, 1)
            mid = min(max(mid, l + 1), r - 1)
            candidates[idx] = (l, mid, 0)
            candidates.append((mid, r, 0))
        candidates = [(l, r, rng.randint(0, 1)) for l, r, _ in candidates]

        conflicts = []
        for i in range(n):
            li, ri, _, _ = intervals[i]
            for j in range(i + 1, n):
                lj, rj, _, _ = intervals[j]
                if (li <= lj and rj <= ri) or (lj <= li and ri <= rj):
                    conflicts.append((i, j))
        out.append((intervals, candidates, conflicts))
    return out
