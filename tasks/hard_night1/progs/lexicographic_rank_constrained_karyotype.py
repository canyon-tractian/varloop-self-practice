import itertools

SPEC = '''
lexicographic_rank_constrained_karyotype(bucket_sizes, precedence, target)

You are given n items labeled 0 through n-1. The list bucket_sizes partitions the labels into buckets in order: bucket j contains labels [start_j, end_j), where start_j is the sum of bucket_sizes[:j] and end_j = start_j + bucket_sizes[j]. The same sizes partition the positions of a karyotype in order: bucket j occupies positions [start_j, end_j).

A karyotype is a list of n labels. It is valid iff:
1. The labels occupying bucket j's position block are exactly the labels in bucket j, for every bucket j.
2. For every precedence pair [a, b] in precedence, the position of a in the karyotype is before the position of b.

Lexicographic order compares lists of integers element by element. Return the 0-based lexicographic rank of target among all valid karyotypes. Return -1 if target is not a valid karyotype, or if no valid karyotype exists.

Input limits: n = sum(bucket_sizes) <= 200; each bucket size is between 1 and 8; there are at most 200 buckets; precedence has at most 200 pairs; labels are 0..n-1; target has length n. A solution must handle the largest sizes in about a second.

Worked example: bucket_sizes=[2, 2], precedence=[[0, 1]], target=[0, 1, 3, 2]. Bucket 0 labels {0, 1} must be internally ordered as [0, 1] by precedence. Bucket 1 labels {2, 3} may be [2, 3] or [3, 2]. The valid karyotypes are [0, 1, 2, 3] and [0, 1, 3, 2], so the target has rank 1.
'''

ENTRY = "lexicographic_rank_constrained_karyotype"

def brute(bucket_sizes, precedence, target):
    n = sum(bucket_sizes)
    start_label = []
    acc = 0
    for s in bucket_sizes:
        start_label.append(acc)
        acc += s
    start_pos = list(start_label)

    labels = list(range(n))
    valid = []
    for p in itertools.permutations(labels):
        ok = True
        for j, s in enumerate(bucket_sizes):
            block = p[start_pos[j]:start_pos[j] + s]
            if set(block) != set(range(start_label[j], start_label[j] + s)):
                ok = False
                break
        if not ok:
            continue
        pos = [0] * n
        for i, x in enumerate(p):
            pos[x] = i
        for pair in precedence:
            a, b = pair[0], pair[1]
            if not (pos[a] < pos[b]):
                ok = False
                break
        if ok:
            valid.append(p)

    valid.sort()
    try:
        return valid.index(tuple(target))
    except ValueError:
        return -1

def gen_small(rng):
    return [
        ([], [], []),
        ([1], [], [0]),
        ([1], [], [1]),
        ([2], [], [0, 1]),
        ([2], [], [1, 0]),
        ([2], [[1, 0]], [1, 0]),
        ([2], [[1, 0]], [0, 1]),
        ([2], [[0, 1]], [1, 0]),
        ([2, 2], [], [0, 1, 2, 3]),
        ([2, 2], [], [0, 1, 3, 2]),
        ([2, 2], [], [1, 0, 2, 3]),
        ([2, 2], [], [1, 0, 3, 2]),
        ([2, 2], [[0, 1]], [0, 1, 3, 2]),
        ([2, 2], [[0, 1]], [1, 0, 2, 3]),
        ([2, 2], [[2, 3]], [0, 1, 3, 2]),
        ([2, 2], [[2, 3]], [0, 1, 2, 3]),
        ([3], [], [0, 1, 2]),
        ([3], [], [2, 1, 0]),
        ([3], [[0, 2]], [1, 0, 2]),
        ([3], [[0, 2]], [2, 0, 1]),
        ([1, 1, 1], [], [0, 1, 2]),
        ([1, 1, 1], [], [0, 2, 1]),
        ([2, 1], [], [0, 1, 2]),
        ([2, 1], [], [1, 0, 2]),
        ([2, 1], [[0, 2]], [0, 1, 2]),
        ([2, 1], [[2, 0]], [0, 1, 2]),
    ]

def gen_large(rng):
    force_2 = [[2 * j, 2 * j + 1] for j in range(100)]
    force_4 = [[4 * j + i, 4 * j + i + 1] for j in range(50) for i in range(3)]
    force_8 = [[8 * j + i, 8 * j + i + 1] for j in range(25) for i in range(7)]
    return [
        ([2] * 100, force_2, list(range(200))),
        ([4] * 50, force_4, list(range(200))),
        ([8] * 25, force_8, list(range(200))),
    ]
