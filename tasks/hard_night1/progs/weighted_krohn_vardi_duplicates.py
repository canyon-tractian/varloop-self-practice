SPEC = '''
weighted_krohn_vardi_duplicates(a):

Given a list a of n integers, return the length of the shortest nonempty contiguous subarray S of a that satisfies both conditions:

1. S contains a duplicate pair: two indices p < q inside S with a[p] == a[q].
2. S contains an adjacent unequal pair: two adjacent indices k, k + 1 inside S with a[k] != a[k + 1].

Subarrays are taken in the original left-to-right index order; elements are not rearranged. If no such subarray exists, return -1. If several subarrays satisfy the conditions, return the common length of the shortest ones; the returned value is only that length.

Input size limits: 0 <= n <= 5000, and every integer is between -1000000000 and 1000000000 inclusive. A correct solution must handle the largest sizes in about a second.

Worked example:
a = [1, 2, 3, 1, 4]
The shortest valid subarray is [1, 2, 3, 1], length 4: it contains the duplicate pair at positions 0 and 3, and adjacent unequal elements such as positions 0 and 1.
Return value: 4
'''

ENTRY = "weighted_krohn_vardi_duplicates"

def brute(a):
    n = len(a)
    best = None
    for i in range(n):
        for j in range(i + 1, n + 1):
            s = a[i:j]
            seen = set()
            has_duplicate = False
            for x in s:
                if x in seen:
                    has_duplicate = True
                    break
                seen.add(x)
            if not has_duplicate:
                continue
            has_adjacent_unequal = False
            for k in range(len(s) - 1):
                if s[k] != s[k + 1]:
                    has_adjacent_unequal = True
                    break
            if has_adjacent_unequal:
                length = len(s)
                if best is None or length < best:
                    best = length
                if best is not None and length >= best:
                    break
    if best is None:
        return -1
    return best

def gen_small(rng):
    arrays = [
        [],
        [0],
        [5, 5],
        [5, 6],
        [1, 2, 1],
        [2, 2, 3],
        [3, 2, 2],
        [1, 2, 3, 1],
        [9, 9, 9, 9],
        [4, 1, 4, 2, 2, 3],
        [7, 8, 7, 9, 8],
        [-1000000000, 1000000000, -1000000000],
        [1000000000, 1000000000, -1000000000],
        [5, 5, 5, 6],
        [6, 5, 5, 5],
        [1, 2, 3, 4, 1],
        [1, 2, 3, 4, 5, 1],
        [2, 1, 2, 3, 1, 4],
        [8, 8, 1, 2, 8],
        [3, 3, 4, 5, 3, 6],
        [10, 20, 30, 10, 40, 50, 10],
        [1, 1, 2, 2, 3, 3],
        [5, 1, 2, 3, 4, 5],
        [7, 7, 7, 8, 8, 9],
        [2, 2, 2, 2, 1],
        [1, 2, 2, 2, 2],
        [6, 6, 6, 6, 6, 7],
        [7, 6, 6, 6, 6, 6],
        [4, 5, 6, 7, 8, 9, 4],
        [9, 8, 7, 6, 5, 4, 3, 2, 1, 9],
    ]
    return [(arr,) for arr in arrays]

def gen_large(rng):
    n = 5000
    a1 = [rng.randint(1, 500) for _ in range(n)]
    a2 = [rng.randint(1, 1000) for _ in range(n)]
    a3 = [7] * n
    return [(a1,), (a2,), (a3,)]
