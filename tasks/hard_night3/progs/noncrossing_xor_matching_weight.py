SPEC = '''noncrossing_xor_matching_weight(labels)

Given a list `labels` of length `m`, representing `m` points on a circle in the given cyclic order, find a minimum-weight noncrossing perfect matching.

Weight of an edge between points `i` and `j` is `labels[i] XOR labels[j]`.

Two chords cross iff their four endpoints are distinct and, around the circle, the endpoints alternate. Equivalently, for chord `(i, j)`, the other chord's endpoints lie on different arcs between `i` and `j`. A matching is noncrossing if no two chords cross.

Return value:
- If `m` is odd, return `None`.
- If `m == 0`, return `0`.
- Otherwise return the minimum possible sum of edge weights over all noncrossing perfect matchings.

Input size limits:
- `m` is even, `0 <= m <= 500`.
- Each label is a nonnegative integer less than `2**31`.
- A correct solution must handle `m = 500` in about a second.

Worked example:
`noncrossing_xor_matching_weight([0, 1, 2, 3]) == 2`
The optimal matching pairs points `0` with `1` and points `2` with `3`; weights are `0 ^ 1 = 1` and `2 ^ 3 = 1`.
'''

ENTRY = "noncrossing_xor_matching_weight"

def brute(labels):
    n = len(labels)
    if n % 2 == 1:
        return None
    if n == 0:
        return 0

    w = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            wi = labels[i] ^ labels[j]
            w[i][j] = wi
            w[j][i] = wi

    def arc_between(i, j):
        step = (j - i) % n
        return {(i + t) % n for t in range(1, step)}

    def cross(i, j, k, l):
        if len({i, j, k, l}) != 4:
            return False
        s = arc_between(i, j)
        return (k in s) != (l in s)

    used = [False] * n
    pairs = []
    best = None

    def rec():
        nonlocal best
        i = -1
        for idx in range(n):
            if not used[idx]:
                i = idx
                break
        if i == -1:
            for a in range(len(pairs)):
                for b in range(a + 1, len(pairs)):
                    if cross(pairs[a][0], pairs[a][1], pairs[b][0], pairs[b][1]):
                        return
            total = sum(w[a][b] for a, b in pairs)
            if best is None or total < best:
                best = total
            return
        for j in range(i + 1, n):
            if used[j]:
                continue
            used[i] = True
            used[j] = True
            pairs.append((i, j))
            rec()
            pairs.pop()
            used[i] = False
            used[j] = False

    rec()
    return best

def gen_small(rng):
    cases = [
        [],
        [1],
        [0, 1],
        [0, 1, 2, 3],
        [0, 1, 2, 3, 4, 5],
        [0, 1, 2, 3, 4, 5, 6, 7],
        [7, 6, 5, 4, 3, 2, 1, 0],
        [0, 0, 1, 1, 2, 2, 3, 3],
        [2**31 - 1, 0, 2**31 - 1, 0],
        [5, 5, 5, 5],
        [3, 3, 4, 4, 5, 5],
        [0, 2, 4, 6, 8, 10],
        [1, 3, 5, 7, 9, 11],
        [0, 1, 3, 2, 5, 4],
        [9, 8, 7, 6, 5, 4, 3, 2, 1, 0],
        [0, 1, 2, 3, 4, 5, 6, 7, 8, 9],
        [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
    ]
    while len(cases) < 30:
        m = rng.choice([0, 2, 4, 6, 8, 10])
        cases.append([rng.randint(0, 15) for _ in range(m)])
    return [tuple(case) for case in cases]

def gen_large(rng):
    cases = []
    for _ in range(3):
        labels = [rng.randint(0, 2**31 - 1) for _ in range(500)]
        cases.append(tuple(labels))
    return cases
