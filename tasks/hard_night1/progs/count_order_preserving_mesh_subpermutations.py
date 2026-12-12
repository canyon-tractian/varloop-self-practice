SPEC = '''
count_order_preserving_mesh_subpermutations(perm, labels, forbidden)

perm is a list of length n containing the permutation of 1..n.
labels is a list of length n containing a permutation of 1..n. labels[v-1] is the label assigned to value v.
forbidden is a list of adjacent value pairs [v, v + 1] that may not both appear in the same selected subsequence.

A subsequence is a subset S of values 1..n, read in increasing value order. It is valid iff:
1. The positions of the selected values in perm are strictly increasing.
2. The labels of the selected values are strictly increasing. Equivalently, the selected labels are acyclic under the value-order label graph.
3. For every forbidden pair [v, v + 1], S does not contain both v and v + 1.

Return the number of valid subsets S, including the empty subset.

Limits: 0 <= n <= 4000. labels is a permutation of 1..n. forbidden contains only adjacent pairs. The solution must handle n = 3500 in about a second.

Worked example:
count_order_preserving_mesh_subpermutations([1, 2, 3], [1, 2, 3], [[1, 2]]) == 6
Valid subsets are: empty, {1}, {2}, {3}, {1, 3}, {2, 3}.
'''

ENTRY = "count_order_preserving_mesh_subpermutations"

def brute(perm, labels, forbidden):
    n = len(perm)
    pos = [0] * (n + 1)
    for i, v in enumerate(perm, start=1):
        pos[v] = i
    forb = set((p[0], p[1]) for p in forbidden)
    count = 1  # empty subset
    for mask in range(1, 1 << n):
        vals = [v + 1 for v in range(n) if (mask >> v) & 1]
        ok = True
        for i in range(len(vals) - 1):
            a, b = vals[i], vals[i + 1]
            if b - a == 1 and (a, b) in forb:
                ok = False
                break
            if pos[a] >= pos[b]:
                ok = False
                break
            if labels[a - 1] >= labels[b - 1]:
                ok = False
                break
        if ok:
            count += 1
    return count

def gen_small(rng):
    tuples = [
        ([], [], []),
        ([1], [1], []),
        ([1, 2], [1, 2], []),
        ([1, 2], [2, 1], []),
        ([2, 1], [1, 2], []),
        ([2, 1], [2, 1], []),
        ([1, 2], [1, 2], [[1, 2]]),
        ([1, 2, 3], [1, 2, 3], []),
        ([3, 2, 1], [1, 2, 3], []),
        ([1, 2, 3], [3, 2, 1], []),
        ([1, 2, 3], [1, 2, 3], [[1, 2], [2, 3]]),
        ([2, 3, 1], [1, 2, 3], []),
        ([2, 3, 1], [3, 2, 1], [[1, 2]]),
        ([3, 1, 2], [2, 3, 1], [[1, 2], [2, 3]]),
        ([1, 3, 2], [2, 1, 3], [[2, 3]]),
        ([2, 1, 3], [1, 3, 2], [[1, 2]]),
        ([1, 2, 3, 4], [1, 2, 3, 4], []),
        ([4, 3, 2, 1], [1, 2, 3, 4], []),
        ([1, 2, 3, 4], [4, 3, 2, 1], []),
        ([2, 4, 1, 3], [3, 1, 4, 2], [[1, 2], [3, 4]]),
        ([1, 2, 3, 4], [1, 2, 3, 4], [[1, 2], [2, 3], [3, 4]]),
        ([2, 3, 4, 1], [2, 3, 4, 1], [[3, 4]]),
        ([3, 2, 1, 4], [4, 3, 2, 1], [[1, 2], [2, 3]]),
        ([1, 4, 2, 3], [2, 4, 1, 3], [[1, 2], [2, 3], [3, 4]]),
        ([2, 1, 4, 3], [1, 2, 3, 4], [[1, 2], [3, 4]]),
    ]
    while len(tuples) < 25:
        n = rng.randint(0, 6)
        perm = list(range(1, n + 1))
        labels = list(range(1, n + 1))
        rng.shuffle(perm)
        rng.shuffle(labels)
        forb = []
        for v in range(1, n):
            if rng.random() < 0.25:
                forb.append([v, v + 1])
        tuples.append((perm, labels, forb))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 3500
        perm = list(range(1, n + 1))
        labels = list(range(1, n + 1))
        rng.shuffle(perm)
        rng.shuffle(labels)
        forb = []
        for v in range(1, n):
            if rng.random() < 0.15:
                forb.append([v, v + 1])
        tuples.append((perm, labels, forb))
    return tuples
