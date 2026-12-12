SPEC = '''
geometric_arc_cover_min_weight_with_xor_labels(starts, ends, weights, labels, target)

You are given n weighted arcs on a circle of circumference 1, represented by coordinates in [0, 1). Arc i covers the clockwise half-open interval from starts[i] to ends[i]: if starts[i] < ends[i], it covers [starts[i], ends[i]); if starts[i] > ends[i], it wraps around and covers [starts[i], 1) union [0, ends[i]); if starts[i] == ends[i], it covers no points.

Choose a subset of arcs such that:
1. Every point of the circle is covered at least once.
2. The xor of the labels of the chosen arcs equals target.

Return the minimum total weight of chosen arcs, or None if no subset satisfies both conditions.

Input limits: 0 <= n <= 2000; starts and ends are floats in [0, 1); weights are nonnegative integers at most 1000; labels and target are nonnegative integers at most 2**20 - 1. A correct solution must handle n = 2000 in about one second.

Worked example:
starts = [0.0, 0.4, 0.8]
ends   = [0.6, 0.9, 0.2]
weights = [3, 2, 2]
labels  = [1, 2, 3]
target  = 0
The only covering subset is all three arcs, with xor 1 ^ 2 ^ 3 = 0 and weight 3 + 2 + 2 = 7. Return 7.
'''

ENTRY = "geometric_arc_cover_min_weight_with_xor_labels"


def brute(starts, ends, weights, labels, target):
    n = len(starts)
    pts = sorted(set(starts) | set(ends))

    def covers_point(s, e, q):
        if s == e:
            return False
        if s < e:
            return s <= q < e
        return q >= s or q < e

    def covers_all(mask):
        if not pts:
            return False
        checks = list(pts)
        m = len(pts)
        for i in range(m):
            a = pts[i]
            b = pts[(i + 1) % m]
            if i < m - 1:
                q = (a + b) / 2.0
            else:
                q = (a + (b + 1.0)) / 2.0 % 1.0
            checks.append(q)
        for q in checks:
            found = False
            for i in range(n):
                if ((mask >> i) & 1) and covers_point(starts[i], ends[i], q):
                    found = True
                    break
            if not found:
                return False
        return True

    best = None
    for mask in range(1, 1 << n):
        xor = 0
        weight = 0
        for i in range(n):
            if (mask >> i) & 1:
                xor ^= labels[i]
                weight += weights[i]
        if xor != target:
            continue
        if covers_all(mask):
            if best is None or weight < best:
                best = weight
    return best


def gen_small(rng):
    tuples = [
        ([], [], [], [], 0),
        ([], [], [], [], 5),
        ([0.0], [0.5], [3], [9], 9),
        ([0.25], [0.25], [1], [4], 4),
        ([0.0, 0.5], [0.5, 0.0], [1, 2], [1, 2], 3),
        ([0.0, 0.5], [0.5, 0.0], [1, 2], [1, 2], 4),
        ([0.0, 0.4, 0.8], [0.6, 0.9, 0.2], [3, 2, 2], [1, 2, 3], 0),
        ([0.0, 0.5, 0.0, 0.5], [0.5, 0.0, 0.5, 0.0], [1, 1, 1, 1], [1, 2, 2, 1], 0),
        ([0.0, 0.5], [0.5, 0.0], [0, 0], [15, 15], 0),
    ]
    while len(tuples) < 25:
        n = rng.randint(0, 5)
        starts = [rng.choice([0.0, 0.25, 0.5, 0.75]) for _ in range(n)]
        ends = [rng.choice([0.0, 0.25, 0.5, 0.75]) for _ in range(n)]
        weights = [rng.randint(0, 5) for _ in range(n)]
        labels = [rng.randint(0, 7) for _ in range(n)]
        target = rng.randint(0, 7)
        tuples.append((starts, ends, weights, labels, target))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 2000
        starts = [rng.random() for _ in range(n)]
        ends = [rng.random() for _ in range(n)]
        weights = [rng.randint(1, 1000) for _ in range(n)]
        labels = [rng.randint(0, 2 ** 20 - 1) for _ in range(n)]
        starts[0] = 0.0
        ends[0] = 0.5
        weights[0] = 10
        labels[0] = rng.randint(0, 2 ** 20 - 1)
        starts[1] = 0.5
        ends[1] = 0.0
        weights[1] = 20
        labels[1] = rng.randint(0, 2 ** 20 - 1)
        target = labels[0] ^ labels[1]
        tuples.append((starts, ends, weights, labels, target))
    return tuples
