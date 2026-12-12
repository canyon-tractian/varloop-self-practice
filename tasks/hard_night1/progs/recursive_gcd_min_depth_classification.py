SPEC = '''
recursive_gcd_min_depth_classification(values)

values is a list of integers, where 0 <= len(values) <= 200000 and every value is between 1 and 10**9 inclusive.

A reduction tree is a binary tree whose leaves are the values in the given order. An internal node combines the value L of its left child and the value R of its right child into L // R, but only when R divides L; otherwise the node is invalid. The root value must equal 1.

Depth is measured from the root: the root has depth 0 and a leaf's depth is the number of edges from the root to that leaf. For each original leaf, find the minimum depth achievable by any valid reduction tree.

Return a list of integers of the same length as values, in original leaf order. If no valid reduction tree exists, return [-1] * len(values). For an empty list return []. For a one-element list, return [0] if the value is 1, otherwise [-1].

Input size limits: the largest inputs have about 200000 leaves. A correct solution must handle those in about a second.

Worked example:
values = [1, 1, 1]
output = [1, 2, 1]
'''

ENTRY = "recursive_gcd_min_depth_classification"

def brute(values):
    n = len(values)
    if n == 0:
        return []

    def rec(lo, hi):
        if lo == hi:
            return [(values[lo], (0,))]
        results = []
        for mid in range(lo, hi - 1):
            left = rec(lo, mid + 1)
            right = rec(mid + 1, hi)
            for lv, ld in left:
                for rv, rd in right:
                    if rv != 0 and lv % rv == 0:
                        node = lv // rv
                        depths = tuple(d + 1 for d in ld) + tuple(d + 1 for d in rd)
                        results.append((node, depths))
        return results

    trees = rec(0, n)
    valid = [(v, d) for v, d in trees if v == 1]
    if not valid:
        return [-1] * n
    best = [10 ** 9] * n
    for _, depths in valid:
        for i, d in enumerate(depths):
            if d < best[i]:
                best[i] = d
    return best

def gen_small(rng):
    cases = [
        [],
        [1],
        [2],
        [1, 1],
        [2, 2],
        [3, 3],
        [4, 2],
        [2, 4],
        [6, 3],
        [3, 6],
        [5, 5, 5],
        [1, 1, 1],
        [1, 1, 1, 1],
        [2, 2, 2, 2],
        [7, 7, 7, 7, 7],
        [1, 2, 1],
        [2, 1, 2],
        [4, 4, 2, 2],
        [9, 3, 3],
        [8, 8, 8, 8],
        [1, 1, 2, 2],
        [3, 3, 3, 3, 3, 3],
        [10 ** 6, 10 ** 6],
        [10 ** 6 + 1, 10 ** 6 + 1],
        [1, 1, 1, 1, 1, 1],
    ]
    while len(cases) < 30:
        size = rng.randint(0, 6)
        cases.append([rng.choice([1, 2, 3, 4, 5]) for _ in range(size)])
    return [(case,) for case in cases]

def gen_large(rng):
    return [
        ([1] * 200000,),
        ([2] * 200000,),
        ([10 ** 9] * 200000,),
    ]
