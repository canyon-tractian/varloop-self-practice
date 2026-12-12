import itertools

SPEC = '''
bitonic_sort_partition_count(p)

Given a permutation p of the integers 1..n (n >= 0), count the number of ways to partition p into one or more contiguous nonempty blocks such that every block is bitonic.

A block is bitonic if there is an index m inside the block such that the prefix from the block's first element through m is strictly increasing and the suffix from m through the block's last element is strictly decreasing. Empty prefixes or suffixes are allowed, so strictly increasing and strictly decreasing blocks are bitonic.

Partitions are ordered left to right; different block boundaries give different partitions. The empty permutation has exactly one partition (the empty partition). Return the count as a Python integer.

Input size limits: 0 <= n <= 5000. The solution must handle the largest inputs in about one second.

Worked example: bitonic_sort_partition_count([1,3,2,4]) == 6.
'''

ENTRY = "bitonic_sort_partition_count"

def brute(p):
    n = len(p)

    def bitonic(block):
        if len(block) <= 2:
            return True
        m = max(range(len(block)), key=lambda i: block[i])
        for i in range(1, m + 1):
            if not block[i - 1] < block[i]:
                return False
        for i in range(m + 1, len(block)):
            if not block[i - 1] > block[i]:
                return False
        return True

    def rec(start):
        if start == n:
            return 1
        total = 0
        for end in range(start + 1, n + 1):
            if bitonic(p[start:end]):
                total += rec(end)
        return total

    return rec(0)

def gen_small(rng):
    items = []
    for n in range(0, 5):
        for perm in itertools.permutations(range(1, n + 1)):
            items.append((list(perm),))
    for _ in range(12):
        n = rng.randint(2, 6)
        perm = list(range(1, n + 1))
        rng.shuffle(perm)
        items.append((perm,))
    return items

def gen_large(rng):
    n = 5000
    items = []
    for _ in range(3):
        perm = list(range(1, n + 1))
        rng.shuffle(perm)
        items.append((perm,))
    return items
