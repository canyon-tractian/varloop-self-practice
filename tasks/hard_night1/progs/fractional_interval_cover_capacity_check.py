SPEC = '''
fractional_interval_cover_capacity_check(intervals, demands)

intervals is a list of [left, right, capacity] triples. Each interval has integer left < right and integer capacity >= 1.
demands is a list of [left, right] pairs. Each demanded interval has integer left < right.

A point p is a bottleneck when p lies in at least one interval. The intervals containing p have a union of points. A demanded interval is covered by p when it is contained in that union. The capacity of p is the sum of the capacities of the intervals containing p.

Return True exactly when there exists a point p such that:
1. p lies in at least one interval;
2. every demanded interval is contained in the union of the intervals containing p;
3. the sum of the capacities of the intervals containing p is at least len(demands).

Otherwise return False. If demands is empty, return True. If intervals is empty and demands is nonempty, return False.

Input limits: 0 <= len(intervals) <= 2000 and 0 <= len(demands) <= 2000. Coordinates are integers from 0 to 10^9. Capacities are integers from 1 to 10^9. The solution must handle the largest sizes in about a second.

Worked example:
intervals = [[0, 10, 2], [5, 15, 2]]
demands = [[0, 1], [11, 12]]
Return True, because p = 7 lies in both intervals, their union is [0, 15], both demanded intervals are contained in it, and the capacity is 2 + 2 = 4 >= 2.
'''

ENTRY = "fractional_interval_cover_capacity_check"

def brute(intervals, demands):
    if not demands:
        return True
    if not intervals:
        return False

    endpoints = []
    for l, r, c in intervals:
        endpoints.append(l)
        endpoints.append(r)
    for a, b in demands:
        endpoints.append(a)
        endpoints.append(b)

    pts = sorted(set(endpoints))
    candidates = list(pts)
    for i in range(len(pts) - 1):
        candidates.append((pts[i] + pts[i + 1]) / 2)

    for p in candidates:
        chosen = [iv for iv in intervals if iv[0] <= p <= iv[1]]
        if not chosen:
            continue
        if sum(iv[2] for iv in chosen) < len(demands):
            continue

        merged = []
        for l, r, c in sorted((iv[0], iv[1]) for iv in chosen):
            if not merged or l > merged[-1][1]:
                merged.append([l, r])
            elif r > merged[-1][1]:
                merged[-1][1] = r

        ok = True
        for a, b in demands:
            if not any(l <= a and r >= b for l, r in merged):
                ok = False
                break
        if ok:
            return True
    return False

def gen_small(rng):
    return [
        ([], []),
        ([], [[0, 1]]),
        ([[0, 10, 5]], []),
        ([[0, 10, 1]], [[2, 3]]),
        ([[0, 10, 1]], [[2, 3], [4, 5]]),
        ([[0, 10, 2]], [[2, 3], [4, 5]]),
        ([[0, 5, 1], [5, 10, 1]], [[2, 8]]),
        ([[0, 5, 1], [6, 10, 1]], [[2, 8]]),
        ([[0, 10, 3]], [[0, 10]]),
        ([[0, 10, 3]], [[0, 10], [1, 9], [2, 8]]),
        ([[0, 10, 2]], [[0, 10], [1, 9], [2, 8]]),
        ([[0, 10, 1], [0, 10, 1]], [[1, 9]]),
        ([[0, 10, 1], [5, 15, 1]], [[6, 7]]),
        ([[0, 10, 1], [5, 15, 1]], [[11, 12]]),
        ([[0, 10, 1], [5, 15, 1]], [[11, 12], [0, 1]]),
        ([[0, 10, 1], [5, 15, 1]], [[11, 12], [0, 1], [6, 7]]),
        ([[0, 10, 2], [5, 15, 2]], [[11, 12], [0, 1], [6, 7]]),
        ([[0, 100, 1]], [[50, 60]]),
        ([[0, 100, 1]], [[0, 100], [1, 99]]),
        ([[0, 100, 2]], [[0, 100], [1, 99]]),
        ([[0, 10, 1], [10, 20, 1], [20, 30, 1]], [[5, 25]]),
        ([[0, 10, 1], [10, 20, 1], [20, 30, 1]], [[15, 25]]),
        ([[0, 10, 1], [10, 20, 1], [20, 30, 1]], [[15, 25], [5, 25]]),
        ([[0, 10, 5], [0, 10, 5]], [[1, 9], [2, 8], [3, 7], [4, 6]]),
        ([[0, 10, 1], [0, 10, 1], [0, 10, 1]], [[1, 9], [2, 8], [3, 7]]),
        ([[0, 10, 1], [0, 10, 1], [0, 10, 1]], [[1, 9], [2, 8], [3, 7], [4, 6]]),
        ([[0, 10, 1], [0, 10, 1], [0, 10, 1]], [[1, 9], [2, 8], [3, 7], [4, 6], [5, 6]]),
        ([[0, 10, 5], [0, 10, 5]], [[1, 9], [2, 8], [3, 7], [4, 6], [5, 6]]),
        ([[0, 10, 1], [0, 10, 1], [0, 10, 1]], [[1, 9], [2, 8], [3, 7], [4, 6], [5, 6], [6, 7]]),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        intervals = []
        for _ in range(1500):
            l = rng.randrange(0, 100000)
            r = l + rng.randrange(1, 3000)
            cap = rng.randint(1, 100)
            intervals.append([l, r, cap])
        demands = []
        for _ in range(1500):
            a = rng.randrange(0, 100000)
            b = a + rng.randrange(1, 2000)
            demands.append([a, b])
        cases.append((intervals, demands))
    return cases
