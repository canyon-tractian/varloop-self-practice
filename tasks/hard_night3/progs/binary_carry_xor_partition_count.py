import random

SPEC = '''
binary_carry_xor_partition_count(masks, k)

masks is a list of n nonnegative integers, the binary masks to partition. The masks are distinct by position, even if their values are equal. k is a nonnegative integer.

A partition is a partition of the n masks into one or more nonempty groups. The xor label of a group is the bitwise xor of the masks in that group. The carry count of a nonnegative integer x is the number of consecutive 1 bits in the least-significant end of x, equivalently the number of carries generated when adding 1 to x.

Return the number of partitions of masks into nonempty groups such that every group's xor label has carry count at most k.

Input limits: 0 <= n <= 17; 0 <= masks[i] < 2^20; 0 <= k <= 20. For n = 17, brute force is far too slow; a correct solution must finish all three large cases in about one second.

Worked example: binary_carry_xor_partition_count([1, 2], 2) returns 2. The partition {{1}, {2}} has xor labels 1 and 2, with carry counts 1 and 0. The partition {{1, 2}} has xor label 3, whose binary form is 11 and whose carry count is 2. Both partitions satisfy the bound, so the answer is 2.
'''

ENTRY = "binary_carry_xor_partition_count"

def brute(masks, k):
    masks = list(masks)
    n = len(masks)

    def carry_count(x):
        c = 0
        while (x >> c) & 1:
            c += 1
        return c

    groups = []
    count = 0

    def rec(i):
        nonlocal count
        if i == n:
            for g in groups:
                x = 0
                for idx in g:
                    x ^= masks[idx]
                if carry_count(x) > k:
                    return
            count += 1
            return
        for gi in range(len(groups)):
            groups[gi].append(i)
            rec(i + 1)
            groups[gi].pop()
        groups.append([i])
        rec(i + 1)
        groups.pop()

    rec(0)
    return count

def gen_small(rng):
    cases = [
        ([], 0), ([], 5), ([0], 0), ([0], 3), ([1], 0), ([1], 1), ([1], 2),
        ([3], 1), ([3], 2), ([7], 2), ([7], 3), ([8], 0), ([9], 1), ([5], 0),
        ([5], 1), ([6], 1), ([6], 2), ([12], 2), ([12], 1), ([0, 0], 0),
        ([1, 1], 0), ([1, 1], 1), ([1, 2], 1), ([1, 2, 3], 1), ([1, 2, 4], 0),
        ([3, 5], 1), ([7, 8], 2), ([15, 16], 4), ([0, 1, 2, 4], 2), ([1, 1, 2], 1),
        ([2, 4, 8], 0), ([3, 3, 3], 2),
    ]
    for _ in range(12):
        n = rng.randint(0, 4)
        cases.append(([rng.randint(0, 15) for _ in range(n)], rng.randint(0, 4)))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        masks = [rng.getrandbits(20) for _ in range(17)]
        cases.append((masks, rng.choice([1, 2, 3])))
    return cases
