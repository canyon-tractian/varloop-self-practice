SPEC = '''
bounded_xor_partition_count_for_windows(a, windows, limit)

Given a stream a of n nonnegative integers, a list windows of inclusive 0-based index pairs (l, r), and a nonnegative integer limit, count the number of partitions of a into contiguous nonempty segments that satisfy both rules:

1. For every window (l, r), no segment boundary lies strictly inside the window. Equivalently, every window is contained in a single segment.
2. For every segment [s, t], the bitwise XOR of a[s:t+1] is at most limit.

Return the exact count as a Python integer. For n = 0, the empty partition count is 1. A segment XOR equal to limit is valid.

Input limits: 0 <= n <= 300, 0 <= len(windows) <= 120, 0 <= l <= r < n, 0 <= a[i] < 2**32, 0 <= limit < 2**32. Counts may exceed 64 bits. A good solution must handle the largest inputs in about a second.

Worked example: a = [1, 2, 3, 4], windows = [(0, 2)], limit = 10. The cuts after indices 0 and 1 are forbidden. The valid partitions are [1, 2, 3][4] and [1, 2, 3, 4], so the return value is 2.
'''

ENTRY = "bounded_xor_partition_count_for_windows"

def brute(a, windows, limit):
    n = len(a)
    forbidden = [False] * (n - 1) if n > 1 else []
    for l, r in windows:
        for i in range(l, r):
            if 0 <= i < n - 1:
                forbidden[i] = True

    pref = [0] * (n + 1)
    for i, x in enumerate(a):
        pref[i + 1] = pref[i] ^ x

    def seg_xor(s, t):
        return pref[t + 1] ^ pref[s]

    def seg_ok(s, t):
        if seg_xor(s, t) > limit:
            return False
        for i in range(s, t):
            if forbidden[i]:
                return False
        return True

    count = 0

    def rec(start):
        nonlocal count
        if start == n:
            count += 1
            return
        for end in range(start, n):
            if seg_ok(start, end):
                rec(end + 1)

    rec(0)
    return count

def gen_small(rng):
    tuples = [
        ([], [], 0),
        ([7], [], 7),
        ([7], [], 6),
        ([7], [(0, 0)], 7),
        ([7], [(0, 0)], 6),
        ([1, 2], [], 3),
        ([1, 2], [], 2),
        ([5, 5], [], 0),
        ([5, 5], [], 5),
        ([1, 2, 3], [], 0),
        ([1, 2, 3], [(0, 2)], 0),
        ([1, 2, 3], [(0, 1)], 0),
        ([1, 2, 3], [(1, 2)], 0),
        ([4, 4, 4], [(0, 2)], 0),
        ([4, 4, 4], [(0, 2)], 4),
        ([2, 3, 1], [(0, 1), (1, 2)], 3),
        ([8, 9, 10], [(0, 2)], 1),
        ([0, 0, 0], [], 0),
        ([3, 6, 5], [(0, 2)], 14),
        ([9, 9, 9], [(0, 1)], 9),
        ([2, 4, 6], [(0, 1)], 6),
        ([1, 2, 3, 4, 5], [(0, 4)], 15),
        ([7, 8, 9, 10], [(1, 2)], 0),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 5)
        a = [rng.randint(0, 7) for _ in range(n)]
        m = rng.randint(0, min(3, n)) if n > 0 else 0
        windows = []
        for _ in range(m):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            windows.append((l, r))
        limit = rng.randint(0, 7)
        tuples.append((a, windows, limit))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 300
        a = [rng.randint(0, 2 ** 32 - 1) for _ in range(n)]
        windows = []
        for _ in range(80):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            windows.append((l, r))
        limit = rng.randint(0, 2 ** 32 - 1)
        tuples.append((a, windows, limit))
    return tuples
