SPEC = '''
minimum_weight_separator_for_bounded_run_length_v2(labels, weights, B)

You are given a path graph with vertices 0, 1, ..., n-1 in order. Each vertex i has a label labels[i] and a nonnegative integer weight weights[i].

You may cut any edge between consecutive vertices. Cutting the edge before vertex i (between i-1 and i) costs weights[i]. Vertex 0 cannot be cut before. After cutting, the path is partitioned into segments.

A run is a maximal consecutive sequence of vertices inside a segment with the same label. The run length of a segment is the length of its longest run.

Return the minimum total cost of a set of cut edges such that every resulting segment has run length at most B.

Rules:
- n = len(labels) = len(weights).
- 1 <= B <= n, or n = 0.
- weights[i] are integers from 0 to 1000.
- labels are nonempty strings.
- The answer is always an integer.
- Input size limits: n up to 5000. A correct solution must handle the largest inputs in about one second.

Worked example:
minimum_weight_separator_for_bounded_run_length_v2(['a', 'a', 'a', 'b', 'a', 'a'], [10, 5, 7, 3, 9, 4], 2) == 7

Reason: the first run of three 'a's must be split by cutting before vertex 2, costing weights[2] = 7. The other runs already have length at most 2.
'''

ENTRY = "minimum_weight_separator_for_bounded_run_length_v2"

def brute(labels, weights, B):
    n = len(labels)
    best = None
    for mask in range(0, 1 << (n - 1)):
        cost = 0
        for i in range(1, n):
            if (mask >> (i - 1)) & 1:
                cost += weights[i]
        start = 0
        ok = True
        for i in range(1, n + 1):
            if i == n or ((mask >> (i - 1)) & 1):
                seg = labels[start:i]
                cur = 1
                mx = 1
                for j in range(1, len(seg)):
                    if seg[j] == seg[j - 1]:
                        cur += 1
                        if cur > mx:
                            mx = cur
                    else:
                        cur = 1
                if mx > B:
                    ok = False
                    break
                start = i
        if ok and (best is None or cost < best):
            best = cost
    return best

def gen_small(rng):
    return [
        ([], [], 1),
        (['a'], [5], 1),
        (['a', 'a'], [1, 2], 1),
        (['a', 'a'], [1, 2], 2),
        (['a', 'a', 'a'], [1, 2, 3], 2),
        (['a', 'a', 'a'], [1, 2, 3], 1),
        (['a', 'b', 'a'], [1, 2, 3], 1),
        (['a', 'a', 'b', 'a', 'a'], [1, 2, 3, 4, 5], 2),
        (['a', 'a', 'b', 'a', 'a', 'a'], [1, 2, 3, 4, 5, 6], 2),
        (['a', 'a', 'a', 'a'], [1, 2, 3, 4], 2),
        (['a', 'a', 'a', 'a'], [1, 2, 3, 4], 3),
        (['a', 'a', 'a', 'a'], [1, 2, 3, 4], 4),
        (['a', 'a', 'a', 'a'], [1, 2, 3, 4], 5),
        (['a', 'a', 'a', 'a', 'a'], [1, 2, 3, 4, 5, 6], 2),
        (['a', 'a', 'a', 'a', 'a'], [1, 2, 3, 4, 5, 6], 3),
        (['a', 'a', 'a', 'a', 'a'], [1, 2, 3, 4, 5, 6], 4),
        (['a', 'b', 'b', 'b', 'b'], [1, 2, 3, 4, 5], 2),
        (['a', 'b', 'b', 'b', 'b'], [1, 2, 3, 4, 5], 3),
        (['a', 'b', 'b', 'b', 'b'], [1, 2, 3, 4, 5], 4),
        (['a', 'a', 'b', 'b', 'a', 'a'], [1, 2, 3, 4, 5, 6], 2),
        (['a', 'a', 'b', 'b', 'a', 'a', 'a'], [1, 2, 3, 4, 5, 6, 7], 2),
        (['a', 'a', 'a', 'b', 'b', 'b', 'b'], [1, 2, 3, 4, 5, 6, 7], 2),
        (['a', 'a', 'a', 'b', 'b', 'b', 'b'], [1, 2, 3, 4, 5, 6, 7], 3),
        (['a', 'a', 'a', 'b', 'b', 'b', 'b'], [1, 2, 3, 4, 5, 6, 7], 4),
        (['a', 'a', 'a', 'a', 'b', 'a', 'a', 'a', 'a'], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 2),
    ]

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 5000
        labels = [rng.choice(['a', 'b', 'c', 'd']) for _ in range(n)]
        weights = [rng.randint(0, 1000) for _ in range(n)]
        B = rng.choice([2, 3, 5])
        out.append((labels, weights, B))
    return out
