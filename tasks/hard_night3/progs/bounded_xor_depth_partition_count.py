SPEC = '''
bounded_xor_depth_partition_count(a, max_depth)

Given a list `a` of n nonnegative integers and a nonnegative integer `max_depth`, count the partitions of `a` into contiguous nonempty segments such that:

1. For every segment, the xor of its elements has at most `max_depth` set bits.
2. The parity of segment lengths is balanced: the number of odd-length segments equals the number of even-length segments.

Return the number of such partitions as an integer.

Input limits: 0 <= n <= 300, 0 <= max_depth <= 3, and 0 <= a[i] < 2**32. The solution must handle the largest sizes in about a second.

Worked example:
bounded_xor_depth_partition_count([1, 1, 2], 1) == 1
The only valid partition is [1, 1][2]: the first segment has xor 0 and length 2, the second has xor 2 and length 1, so one odd-length and one even-length segment occur.
'''

ENTRY = "bounded_xor_depth_partition_count"

def brute(a, max_depth):
    n = len(a)
    count = 0

    def rec(i, d):
        nonlocal count
        if i == n:
            if d == 0:
                count += 1
            return
        x = 0
        for j in range(i, n):
            x ^= a[j]
            if bin(x).count("1") <= max_depth:
                length = j - i + 1
                delta = 1 if length % 2 == 1 else -1
                rec(j + 1, d + delta)

    rec(0, 0)
    return count

def gen_small(rng):
    return [
        ([], 0),
        ([], 2),
        ([0], 0),
        ([0], 1),
        ([1], 0),
        ([1], 1),
        ([1, 1], 0),
        ([1, 1], 1),
        ([1, 2], 1),
        ([1, 1, 2], 1),
        ([2, 2, 2], 0),
        ([3, 1, 2], 1),
        ([5, 5, 5, 5], 0),
        ([7, 7, 7], 2),
        ([1, 2, 3, 4], 1),
        ([8, 8, 8, 8, 8], 0),
        ([1, 1, 1, 1], 0),
        ([2, 2, 1, 1], 1),
        ([9, 9, 3], 1),
        ([4, 4, 4, 4, 4], 0),
        ([6, 3, 5], 2),
        ([1, 2, 4, 8], 1),
        ([10, 10, 10], 0),
        ([1, 1, 2, 2], 1),
        ([7, 1, 6], 2),
        ([0, 0, 0], 0),
        ([15, 15, 15, 15], 3),
    ]

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 300
        a = [rng.randint(0, 2**32 - 1) for _ in range(n)]
        b = rng.choice([1, 2, 3])
        out.append((a, b))
    return out
