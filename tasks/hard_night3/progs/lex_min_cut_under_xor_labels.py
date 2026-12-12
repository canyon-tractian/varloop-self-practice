SPEC = '''
lex_min_cut_under_xor_labels(n, edges, labels)

You are given a path graph on vertices 0, 1, ..., n-1. The edges are exactly
(0, 1), (1, 2), ..., (n-2, n-1), and labels is a list of the same length with
labels[i] in {0, 1}.

A cut is represented by a tuple (side_a, side_b), where:
- side_a is a sorted list of vertex indices containing vertex 0;
- side_b is the sorted list of the remaining vertices;
- both side_a and side_b are nonempty.

The xor label of a cut is the bitwise XOR of the labels of edges whose endpoints
lie in different sides.

Return the lexicographically smallest minimum-cut tuple:
    (xor_label, side_a, side_b)
where tuples are compared lexicographically: first by xor_label, then by side_a,
then by side_b.

Input size limits: 2 <= n <= 5000, len(edges) = n - 1, and labels[i] in {0, 1}.
A solution must handle the largest inputs in about one second.

Worked example:
    lex_min_cut_under_xor_labels(
        4,
        [(0, 1), (1, 2), (2, 3)],
        [1, 0, 1]
    )
returns
    (0, [0, 1], [2, 3])
'''

ENTRY = "lex_min_cut_under_xor_labels"


def brute(n, edges, labels):
    full = (1 << (n - 1)) - 1
    best = None
    for mask in range(0, 1 << (n - 1)):
        if mask == full:
            continue
        side_a = [0] + [i + 1 for i in range(n - 1) if ((mask >> i) & 1)]
        side_a_set = set(side_a)
        side_b = [i for i in range(n) if i not in side_a_set]
        xor_label = 0
        for (u, v), lab in zip(edges, labels):
            if (u in side_a_set) != (v in side_a_set):
                xor_label ^= lab
        candidate = (xor_label, side_a, side_b)
        if best is None or candidate < best:
            best = candidate
    return best


def gen_small(rng):
    cases = [
        (2, [(0, 1)], [0]),
        (2, [(0, 1)], [1]),
        (3, [(0, 1), (1, 2)], [0, 0]),
        (3, [(0, 1), (1, 2)], [1, 1]),
        (3, [(0, 1), (1, 2)], [1, 0]),
        (3, [(0, 1), (1, 2)], [0, 1]),
        (4, [(0, 1), (1, 2), (2, 3)], [1, 0, 1]),
        (4, [(0, 1), (1, 2), (2, 3)], [1, 1, 1]),
        (4, [(0, 1), (1, 2), (2, 3)], [1, 1, 0]),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)], [1, 1, 1, 1]),
        (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)], [1, 1, 1, 1, 1]),
        (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)], [0, 0, 0, 0, 0]),
        (7, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6)], [1, 0, 1, 0, 1, 0]),
        (8, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7)], [1, 1, 0, 0, 1, 1, 0]),
    ]
    while len(cases) < 30:
        n = rng.randint(2, 7)
        all_edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        m = rng.randint(0, min(len(all_edges), 5))
        edges = rng.sample(all_edges, m)
        labels = [rng.randint(0, 1) for _ in edges]
        cases.append((n, edges, labels))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 5000
        edges = [(i, i + 1) for i in range(n - 1)]
        labels = [rng.randint(0, 1) for _ in edges]
        cases.append((n, edges, labels))
    return cases
