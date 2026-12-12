import itertools

SPEC = '''
shortest_bandwidth_packing_query(intervals, B)

You are given a list of intervals and an integer bandwidth B. Each interval is a
two-element list [start, end] with integers 0 <= start <= end <= 10^9. The integer
B satisfies 0 <= B <= 10^9. The number of intervals n satisfies 0 <= n <= 200000.

Pack the intervals into the minimum possible number of layers. Two intervals may
appear in the same layer if and only if they are separated by at least B, meaning
for intervals i and j:

    end_i + B <= start_j   or   end_j + B <= start_i

Return the minimum number of layers needed. Layers are unordered.

Input size limits: n can be as large as 200000, coordinates and B can be as
large as 10^9, and the solution must handle the largest inputs in about one
second.

Worked example:
    shortest_bandwidth_packing_query([[0, 10], [5, 15], [20, 30]], 5)
    returns 2
    because intervals 0 and 1 conflict, while interval 0 is compatible with
    interval 2 (10 + 5 = 15 <= 20) and interval 1 is compatible with interval 2
    (15 + 5 = 20 <= 20). One valid packing is layer 1 = {0, 2}, layer 2 = {1}.
'''

ENTRY = "shortest_bandwidth_packing_query"


def brute(intervals, B):
    n = len(intervals)
    if n == 0:
        return 0
    for k in range(1, n + 1):
        for assignment in itertools.product(range(k), repeat=n):
            ok = True
            for i in range(n):
                li, ri = intervals[i]
                for j in range(i + 1, n):
                    if assignment[i] != assignment[j]:
                        continue
                    lj, rj = intervals[j]
                    if not ((ri + B <= lj) or (rj + B <= li)):
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                return k
    return n


def gen_small(rng):
    cases = [
        ([], 0),
        ([[0, 0]], 0),
        ([[0, 10]], 7),
        ([[0, 10], [5, 15]], 0),
        ([[0, 10], [10, 20]], 0),
        ([[0, 10], [15, 20]], 5),
        ([[0, 10], [14, 20]], 5),
        ([[0, 10], [5, 15], [20, 30]], 5),
        ([[0, 10], [20, 30], [40, 50]], 5),
        ([[0, 10], [10, 20], [20, 30]], 0),
        ([[0, 10], [5, 15], [10, 20]], 0),
        ([[0, 10], [5, 15], [10, 20]], 1),
        ([[0, 10], [11, 20], [21, 30]], 1),
        ([[0, 10], [11, 20], [22, 30]], 2),
        ([[0, 10], [12, 20], [24, 30]], 2),
        ([[0, 10], [11, 20], [23, 30]], 3),
        ([[0, 10], [11, 20], [24, 30]], 4),
        ([[0, 10], [11, 20], [25, 30]], 5),
        ([[0, 10], [11, 20], [26, 30]], 6),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        intervals = []
        for _ in range(n):
            start = rng.randint(0, 8)
            end = start + rng.randint(0, 4)
            intervals.append([start, end])
        B = rng.choice([0, 1, 2, 3, 5, 10])
        cases.append((intervals, B))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        intervals = []
        for _ in range(n):
            start = rng.randint(0, 10**9 - 1000)
            end = start + rng.randint(0, 1000)
            intervals.append([start, end])
        B = rng.choice([0, 1, 100, 10**9])
        cases.append((intervals, B))
    return cases
