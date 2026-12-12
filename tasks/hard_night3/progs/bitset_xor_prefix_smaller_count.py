SPEC = '''
bitset_xor_prefix_smaller_count(a, k)

Given a list a of n nonnegative integers and an integer k, compute prefix XORs p[0] = 0 and p[t] = a[0] ^ a[1] ^ ... ^ a[t-1] for 1 <= t <= n. Count pairs (i, j) with 0 <= i < j <= n such that the number of set bits in p[i] ^ p[j] is at most k. Return that count as an integer.

Input limits: 0 <= n <= 10000, 0 <= k <= 2, and each a[i] is a nonnegative integer less than 2^64. The solution must handle n = 10000, k = 2 in about a second.

Worked example: a = [1, 2, 3], k = 1. Then p = [0, 1, 3, 0]. The qualifying pairs are (0, 1), (0, 3), (1, 2), and (1, 3), so the return value is 4.
'''

ENTRY = "bitset_xor_prefix_smaller_count"

def brute(a, k):
    p = [0]
    acc = 0
    for x in a:
        acc ^= x
        p.append(acc)
    count = 0
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            if bin(p[i] ^ p[j]).count("1") <= k:
                count += 1
    return count

def gen_small(rng):
    tuples = [
        ([], 0),
        ([], 2),
        ([5], 0),
        ([5], 2),
        ([0], 0),
        ([0], 2),
        ([7], 1),
        ([1, 2], 0),
        ([1, 2], 1),
        ([1, 2], 2),
        ([1, 2, 3], 1),
        ([1, 2, 3], 2),
        ([0, 0, 0], 0),
        ([5, 5, 5], 2),
        ([15, 15, 15], 2),
        ([8, 4, 2, 1], 2),
        ([255, 255, 255], 2),
        ([0, 1, 0, 1], 1),
        ([3, 3, 3, 3], 0),
        ([9, 9, 9], 2),
    ]
    while len(tuples) < 25:
        n = rng.randint(0, 5)
        a = [rng.randint(0, 15) for _ in range(n)]
        k = rng.randint(0, 2)
        tuples.append((a, k))
    return tuples

def gen_large(rng):
    return [
        ([0] * 10000, 2),
        ([1] * 10000, 2),
        ([rng.getrandbits(64) for _ in range(10000)], 2),
    ]
