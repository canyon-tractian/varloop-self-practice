import random
import itertools

SPEC = '''
weighted_interval_stabbing_bouquet_min_cover_v2(intervals, point_weights, max_points, parity_limit)

Choose a set S of integer test points from the keys of point_weights.

Inputs:
- intervals: list of inclusive integer intervals [left, right], 0 <= left <= right <= 10**6.
- point_weights: dict mapping integer point -> positive integer weight.
- max_points: nonnegative integer, maximum size of S.
- parity_limit: integer >= 1, maximum allowed count of chosen points in any interval.

For an interval I = [left, right], let count_I(S) be the number of chosen points p with left <= p <= right.
Feasibility requires, for every interval I:
- count_I(S) >= 2
- count_I(S) <= parity_limit
- count_I(S) % 2 == ((right - left) % 2)

Also |S| <= max_points.

Objective: minimize sum(point_weights[p] for p in S). Among all feasible sets with minimal total weight, return the lexicographically smallest sorted list of chosen points. If no feasible set exists, return [].

Return value: a sorted list of integer points.

Limits: intervals up to 120, point_weights up to 160 keys, max_points up to 8, parity_limit up to 8. The solution must handle the largest sizes in about one second.

Worked example:
intervals = [[0, 10], [2, 8]]
point_weights = {0: 5, 2: 1, 3: 2, 4: 1, 5: 3, 6: 1, 7: 2, 8: 1, 10: 4}
max_points = 3
parity_limit = 2

Both intervals have even length, so each must contain an even number of chosen points, at least 2 and at most 2: exactly 2. Since [2, 8] is contained in [0, 10], the two chosen points must both lie in [2, 8]. The cheapest two points in [2, 8] have weight 1 at points 2 and 4, so the answer is [2, 4].
'''

ENTRY = "weighted_interval_stabbing_bouquet_min_cover_v2"


def brute(intervals, point_weights, max_points, parity_limit):
    pts = sorted(point_weights)
    best = None
    upper = min(max_points, len(pts))
    for size in range(0, upper + 1):
        for combo in itertools.combinations(pts, size):
            ok = True
            for iv in intervals:
                left, right = iv
                cnt = sum(1 for p in combo if left <= p <= right)
                if cnt < 2 or cnt > parity_limit:
                    ok = False
                    break
                if cnt % 2 != ((right - left) % 2):
                    ok = False
                    break
            if not ok:
                continue
            weight = sum(point_weights[p] for p in combo)
            key = (weight, combo)
            if best is None or key < best:
                best = key
    if best is None:
        return []
    return list(best[1])


def gen_small(rng):
    cases = [
        ([], {}, 0, 2),
        ([], {0: 1}, 1, 2),
        ([[0, 0]], {0: 5}, 1, 2),
        ([[0, 0]], {0: 5, 1: 1}, 2, 2),
        ([[0, 1]], {0: 1, 1: 1}, 2, 2),
        ([[0, 2]], {0: 1, 1: 1, 2: 1}, 2, 2),
        ([[0, 2]], {0: 1, 1: 2, 2: 1}, 2, 2),
        ([[0, 2]], {0: 1, 1: 1, 2: 1}, 1, 2),
        ([[0, 2]], {0: 1, 1: 1, 2: 1}, 2, 1),
        ([[0, 2], [1, 1]], {0: 1, 1: 1, 2: 1}, 2, 2),
        ([[0, 3]], {0: 1, 1: 1, 2: 1, 3: 1}, 2, 2),
        ([[0, 3]], {0: 1, 1: 1, 2: 1, 3: 1}, 3, 3),
        ([[0, 3]], {0: 1, 1: 1, 2: 1, 3: 1}, 4, 3),
        ([[0, 3]], {0: 1, 1: 1, 2: 1, 3: 1}, 2, 3),
        ([[0, 4]], {0: 1, 1: 1, 2: 1, 3: 1, 4: 1}, 2, 2),
        ([[0, 4]], {0: 1, 1: 1, 2: 1, 3: 1, 4: 1}, 2, 4),
        ([[0, 4]], {0: 1, 1: 1, 2: 1, 3: 1, 4: 1}, 4, 4),
        ([[0, 4]], {0: 5, 1: 1, 2: 1, 3: 1, 4: 1}, 4, 4),
        ([[0, 4]], {0: 1, 1: 1, 2: 1, 3: 1, 4: 1}, 3, 4),
        ([[0, 4]], {0: 1, 1: 1, 2: 1, 3: 1, 4: 1}, 2, 4),
        ([[0, 4]], {0: 1, 1: 1, 2: 1, 3: 1, 4: 1}, 2, 3),
        ([[0, 4]], {0: 1, 1: 1, 2: 1, 3: 1, 4: 1}, 2, 2),
        ([[0, 5]], {0: 2, 1: 1, 2: 1, 3: 1, 4: 1, 5: 2}, 3, 3),
        ([[0, 5]], {0: 1, 1: 2, 2: 1, 3: 2, 4: 1, 5: 2}, 2, 2),
        ([[0, 6]], {0: 1, 1: 1, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1}, 2, 2),
    ]
    for _ in range(15):
        n_points = rng.randint(0, 7)
        pts = rng.sample(range(0, 7), n_points)
        point_weights = {p: rng.randint(1, 5) for p in pts}
        intervals = []
        for _ in range(rng.randint(0, 3)):
            left = rng.randint(0, 6)
            right = rng.randint(left, 6)
            intervals.append([left, right])
        max_points = rng.randint(0, 3)
        parity_limit = rng.choice([1, 2, 3])
        cases.append((intervals, point_weights, max_points, parity_limit))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        point_weights = {p: rng.randint(1, 100) for p in range(160)}
        intervals = [[0, 159] for _ in range(120)]
        cases.append((intervals, point_weights, 8, 8))
    return cases
