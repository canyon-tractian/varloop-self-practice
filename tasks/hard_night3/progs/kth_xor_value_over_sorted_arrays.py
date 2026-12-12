SPEC = '''
kth_xor_value_over_sorted_arrays(A, B, k)

Given two sorted integer arrays A and B and an integer k, find the kth smallest XOR value among all pair XORs a XOR b, where a is taken from A and b is taken from B.

Rules:
- k is 1-based.
- Return the kth smallest XOR value, counting duplicates from multiple pairs.
- If either array is empty, return None.
- Input size limits: 0 <= len(A), len(B) <= 20000; 0 <= a, b < 2**31; 1 <= k <= len(A) * len(B).
- The solution must handle the largest sizes in about a second.

Example:
A = [1, 2]
B = [3, 1]
k = 2
Pair XORs: 1^3=2, 1^1=0, 2^3=1, 2^1=3
Sorted pair XORs: [0, 1, 2, 3]
Return: 1
'''

ENTRY = "kth_xor_value_over_sorted_arrays"

def brute(A, B, k):
    if not A or not B:
        return None
    vals = [a ^ b for a in A for b in B]
    vals.sort()
    if not isinstance(k, int) or k < 1 or k > len(vals):
        return None
    return vals[k - 1]

def gen_small(rng):
    tuples = [
        ([], [], 1),
        ([], [1], 1),
        ([1], [], 1),
        ([0], [0], 1),
        ([2**31 - 1], [2**31 - 1], 1),
        ([5], [3], 1),
        ([1, 2], [3, 1], 2),
        ([2, 2, 2], [1, 1], 3),
        ([4, 8], [4, 8], 2),
        ([15], [1, 2, 4, 8], 4),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 4)
        m = rng.randint(0, 4)
        A = sorted(rng.randint(0, 15) for _ in range(n))
        B = sorted(rng.randint(0, 15) for _ in range(m))
        if n == 0 or m == 0:
            k = 1
        else:
            k = rng.randint(1, n * m)
        tuples.append((A, B, k))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 20000
        m = 20000
        A = sorted(rng.sample(range(0, 2**31), n))
        B = sorted(rng.sample(range(0, 2**31), m))
        k = rng.randint(1, n * m)
        tuples.append((A, B, k))
    return tuples
