SPEC = '''
minimum_nonoverlap_partition_equal_sums(a)

Given a list of integers a, partition it into consecutive blocks whose sizes are 2 or 3. Blocks are non-overlapping by index and together cover every index exactly once. Every block must have the same sum. Return the minimum possible number of blocks. Return -1 if no such partition exists. For an empty list return 0.

Input limits: 0 <= len(a) <= 2000; each integer is between -10**9 and 10**9 inclusive. A correct solution must handle the largest inputs in about one second.

Worked example: a = [2, 2, 2, 2, 2, 2]. The partition into [2, 2, 2] and [2, 2, 2] gives two blocks, each with sum 6. Return 2.
'''

ENTRY = "minimum_nonoverlap_partition_equal_sums"

def brute(a):
    n = len(a)
    if n == 0:
        return 0
    best = [None]

    def rec(i, count, target):
        if i == n:
            if best[0] is None or count < best[0]:
                best[0] = count
            return
        for size in (2, 3):
            if i + size > n:
                continue
            s = sum(a[i:i + size])
            if target is None or s == target:
                rec(i + size, count + 1, s if target is None else target)

    rec(0, 0, None)
    return -1 if best[0] is None else best[0]

def gen_small(rng):
    return [
        ([],),
        ([0],),
        ([5],),
        ([1, 2],),
        ([1, 2, 3],),
        ([1, 2, 3, 4],),
        ([1, 2, 3, 4, 5],),
        ([1, 2, 3, 4, 5, 6],),
        ([1, 2, 3, 4, 5, 6, 7],),
        ([1, 2, 3, 4, 5, 6, 7, 8],),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9],),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10],),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],),
        ([0, 0],),
        ([0, 0, 0],),
        ([-5, -5],),
        ([-5, -5, -5],),
        ([10**9, -10**9, 0],),
        ([10**9, 10**9, -10**9, -10**9],),
        ([5, 5, 5, 5],),
        ([2, 2, 2, 2, 2, 2],),
        ([1, 2, 3, 4, 5, 6],),
        ([1, 1, 2, 2, 3, 3],),
        ([7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7],),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12],),
        ([3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8],),
        ([100, 200, 300, 400, 500, 600, 700, 800],),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],),
        ([9, 8, 7, 6, 5, 4, 3, 2, 1],),
    ]

def gen_large(rng):
    return [
        ([10] * 1998 + [15, 15],),
        ([7] * 2000,),
        ([0] * 2000,),
    ]
