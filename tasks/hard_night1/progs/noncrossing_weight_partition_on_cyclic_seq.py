import itertools

SPEC = '''
noncrossing_weight_partition_on_cyclic_seq(weights, labels, r, b)

Items 0, 1, ..., n-1 are arranged on a circle in cyclic order. Each item i has a positive integer weight weights[i] and an integer label labels[i].

A block is a nonempty consecutive arc of items along the circle that does not contain all n items. An arc may wrap around the circle. A selection is a set of pairwise disjoint blocks: no item may belong to two selected blocks. Noncrossing is equivalent to disjointness for arcs on a circle.

For a block B, define xor(B) as the xor of labels[i] over i in B, and weight(B) as the sum of weights[i] over i in B.

A selection is valid when:
1. it contains at least 2 and at most b blocks;
2. there exist two selected blocks A and C such that xor(xor(A), xor(C)) == r.

Return the minimum sum of weight(B) over all valid selections. Return -1 when no valid selection exists.

Input limits: 0 <= n <= 120, 0 <= b <= 3, 0 <= r <= 15, 0 <= labels[i] <= 15, and 1 <= weights[i] <= 1000. A solution must handle n = 120, b = 3 in about one second.

Worked example:
weights = [10, 20, 30, 40]
labels = [1, 2, 3, 4]
r = 1
b = 2
The two singleton blocks [1] and [2] are disjoint, have xor values 2 and 3, and 2 xor 3 == 1. Their total weight is 20 + 30 = 50, which is minimal. Return 50.
'''

ENTRY = "noncrossing_weight_partition_on_cyclic_seq"


def brute(weights, labels, r, b):
    n = len(weights)
    if n < 2 or b < 2:
        return -1

    arcs = []
    for start in range(n):
        for length in range(1, n):
            items = tuple((start + k) % n for k in range(length))
            arcs.append(items)

    info = []
    for items in arcs:
        x = 0
        w = 0
        for i in items:
            x ^= labels[i]
            w += weights[i]
        info.append((items, x, w))

    best = None
    max_size = min(b, len(info))
    for size in range(2, max_size + 1):
        for idxs in itertools.combinations(range(len(info)), size):
            used = set()
            ok = True
            for idx in idxs:
                items = info[idx][0]
                for i in items:
                    if i in used:
                        ok = False
                        break
                if not ok:
                    break
                used.update(items)
            if not ok:
                continue

            found = False
            for a in range(size):
                for c in range(a + 1, size):
                    if info[idxs[a]][1] ^ info[idxs[c]][1] == r:
                        found = True
                        break
                if found:
                    break
            if not found:
                continue

            total = sum(info[idx][2] for idx in idxs)
            if best is None or total < best:
                best = total

    return -1 if best is None else best


def gen_small(rng):
    cases = [
        ([], [], 0, 0),
        ([7], [5], 3, 2),
        ([1, 2], [1, 1], 0, 2),
        ([5, 5], [3, 3], 3, 2),
        ([1, 2, 3], [1, 2, 3], 0, 2),
        ([1, 2, 3, 4], [1, 2, 3, 4], 1, 2),
        ([10, 20, 30, 40], [1, 2, 3, 4], 1, 2),
        ([1, 1, 1, 1], [0, 0, 0, 0], 0, 2),
        ([100, 1, 1], [7, 7, 7], 7, 2),
        ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5], 5, 3),
        ([1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6], 6, 3),
        ([1, 2, 3, 4, 5, 6, 7], [1, 2, 3, 4, 5, 6, 7], 0, 3),
        ([1, 2, 3, 4, 5, 6, 7, 8], [1, 2, 3, 4, 5, 6, 7, 8], 1, 3),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9], [1, 2, 3, 4, 5, 6, 7, 8, 9], 2, 3),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 3, 3),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        weights = [rng.randint(1, 20) for _ in range(n)]
        labels = [rng.randint(0, 7) for _ in range(n)]
        r = rng.randint(0, 7)
        b = rng.randint(0, 3)
        cases.append((weights, labels, r, b))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120
        weights = [rng.randint(1, 1000) for _ in range(n)]
        labels = [rng.randint(0, 15) for _ in range(n)]
        r = rng.randint(0, 15)
        b = 3
        cases.append((weights, labels, r, b))
    return cases
