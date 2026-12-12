SPEC = '''edge_cover_conflict_graph_weight(intervals, conflicts, parity)

You are given closed intervals on the integer line. Each interval is a tuple (l, r, color, weight), meaning the closed interval [l, r], with integer coordinates l <= r, integer color in [0, len(parity) - 1], and nonnegative integer weight.

The function must return the minimum total weight of a subset S of the given intervals such that:
1. Conflict-colored colors: a color is conflict-colored if it appears in at least one conflict pair.
2. Conflicting endpoints: every endpoint l or r of every interval whose color is conflict-colored must be covered by at least one selected interval.
3. Forbidden conflicts: if (a, b) is a conflict pair, S may not contain intervals of both color a and color b.
4. Parity: for every color c, the number of selected intervals of color c has parity parity[c], where parity[c] is 0 for even and 1 for odd.

Return the minimum possible sum of weights of selected intervals. If no subset satisfies all rules, return -1.

Input size limits: len(intervals) <= 240; len(parity) <= 6; coordinates are integers in [-1000000000, 1000000000]; weights are integers in [0, 1000000000]; len(conflicts) <= 15; every conflict pair contains two distinct valid colors; every parity entry is 0 or 1. The largest inputs must be handled in about one second.

Worked example:
intervals = [(0, 5, 0, 2), (5, 10, 0, 3), (0, 10, 1, 4)]
conflicts = [(0, 1)]
parity = [0, 0]
The conflict-colored colors are 0 and 1, so conflicting endpoints are {0, 5, 10}. The selected color set cannot contain both 0 and 1. Using only color 0, selecting both color-0 intervals covers {0, 5, 10}, uses 2 color-0 intervals (even, as required), uses 0 color-1 intervals (even, as required), and has weight 2 + 3 = 5. Return 5.
'''

ENTRY = "edge_cover_conflict_graph_weight"

def brute(intervals, conflicts, parity):
    k = len(parity)
    conflict_colors = set()
    for a, b in conflicts:
        conflict_colors.add(a)
        conflict_colors.add(b)

    required = set()
    for l, r, color, weight in intervals:
        if color in conflict_colors:
            required.add(l)
            required.add(r)

    n = len(intervals)
    best = None
    for mask in range(0, 1 << n):
        used_colors = set()
        counts = [0] * k
        covered = set()
        total = 0
        for i in range(n):
            if (mask >> i) & 1:
                l, r, color, weight = intervals[i]
                used_colors.add(color)
                counts[color] += 1
                covered.add(l)
                covered.add(r)
                total += weight

        bad_conflict = False
        for a, b in conflicts:
            if a in used_colors and b in used_colors:
                bad_conflict = True
                break
        if bad_conflict:
            continue

        parity_ok = True
        for c in range(k):
            if counts[c] % 2 != parity[c]:
                parity_ok = False
                break
        if not parity_ok:
            continue

        if not required.issubset(covered):
            continue

        if best is None or total < best:
            best = total

    if best is None:
        return -1
    return best

def gen_small(rng):
    cases = [
        ([], [], []),
        ([(7, 7, 0, 0)], [], [0]),
        ([(0, 5, 0, 2), (5, 10, 0, 3), (0, 10, 1, 4)], [(0, 1)], [0, 0]),
        ([(0, 5, 0, 2), (5, 10, 0, 3), (0, 10, 1, 4)], [(0, 1)], [1, 0]),
        ([(0, 10, 0, 1), (0, 10, 0, 1)], [], [1]),
        ([(0, 10, 0, 1), (0, 10, 0, 1)], [], [0]),
        ([(-5, -5, 0, 9), (-5, 0, 1, 4)], [(0, 1)], [1, 1]),
        ([(0, 10, 0, 5), (0, 10, 1, 5)], [(0, 1)], [1, 0]),
        ([(0, 10, 0, 5), (0, 10, 1, 5)], [(0, 1)], [0, 1]),
        ([(0, 10, 0, 5), (0, 10, 1, 5)], [(0, 1)], [1, 1]),
        ([(0, 5, 0, 1), (5, 10, 0, 1), (0, 10, 0, 2)], [], [0]),
        ([(0, 5, 0, 1), (5, 10, 0, 1), (0, 10, 0, 2)], [], [1]),
        ([(0, 10, 0, 10), (0, 10, 0, 10), (0, 10, 0, 10)], [], [1]),
        ([(0, 10, 0, 0), (0, 10, 1, 0)], [(0, 1)], [0, 0]),
        ([(0, 10, 0, 0), (0, 10, 0, 0)], [], [0]),
        ([(-100, -50, 2, 7), (-50, 0, 2, 3), (-100, 0, 1, 6)], [(1, 2)], [0, 1, 1]),
    ]

    for _ in range(30):
        k = rng.randint(0, 3)
        if k == 0:
            n = 0
        else:
            n = rng.randint(0, 5)
        intervals = []
        for _ in range(n):
            l = rng.randint(-5, 5)
            r = l + rng.randint(0, 5)
            color = rng.randint(0, k - 1)
            weight = rng.randint(0, 10)
            intervals.append((l, r, color, weight))

        conflicts = []
        for a in range(k):
            for b in range(a + 1, k):
                if rng.random() < 0.25:
                    conflicts.append((a, b))

        parity = [rng.randint(0, 1) for _ in range(k)]
        cases.append((intervals, conflicts, parity))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        k = 6
        n = 240
        intervals = []
        for _ in range(n):
            l = rng.randint(-1000000000, 1000000000 - 1000000)
            r = l + rng.randint(0, 1000000)
            color = rng.randint(0, k - 1)
            weight = rng.randint(0, 1000000000)
            intervals.append((l, r, color, weight))

        possible = [(a, b) for a in range(k) for b in range(a + 1, k)]
        conflicts = rng.sample(possible, 8)
        parity = [rng.randint(0, 1) for _ in range(k)]
        cases.append((intervals, conflicts, parity))

    return cases
