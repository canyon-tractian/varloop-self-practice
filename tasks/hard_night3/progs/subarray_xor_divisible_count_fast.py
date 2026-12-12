SPEC = '''
Task: subarray_xor_divisible_count_fast(A, q)

Given a list A of n nonnegative integers and a positive integer q that is a power of two, count the number of nonempty subarrays of A whose bitwise XOR is divisible by q.

Return a single integer: the number of subarrays [l, r], 0-based inclusive, such that (A[l] XOR A[l+1] XOR ... XOR A[r]) % q == 0.

Rules:
- A is a list of n integers.
- 0 <= n <= 200000.
- 0 <= A[i] <= 4294967295.
- q is a power of two, 1 <= q <= 1048576.
- The solution must handle the largest sizes in about one second.
- Arguments and return values are plain Python literals.

Worked example:
subarray_xor_divisible_count_fast([1, 2, 3], 2) == 2
Reason: the subarrays [2] and [1, 2, 3] have XOR 2 and 0, both divisible by 2.
'''

ENTRY = "subarray_xor_divisible_count_fast"

def brute(A, q):
    count = 0
    n = len(A)
    for l in range(n):
        x = 0
        for r in range(l, n):
            x ^= A[r]
            if x % q == 0:
                count += 1
    return count

def gen_small(rng):
    cases = [
        ([], 1),
        ([0], 1),
        ([5], 2),
        ([0, 0, 0], 4),
        ([1, 2, 3], 2),
        ([7, 7, 7], 8),
        ([0, 1, 2, 3, 4, 5], 2),
        ([15, 15, 15, 15], 16),
        ([8, 8, 8], 16),
        ([3, 5, 7, 9], 4),
        ([0, 0, 1, 1, 2, 2], 2),
        ([9, 9, 9, 9, 9], 4),
        ([1, 1, 1, 1], 2),
        ([6, 3, 5, 10], 2),
        ([2, 6, 10, 14], 4),
        ([4, 12, 8], 4),
        ([1, 3, 5, 7, 9, 11], 2),
        ([0, 8, 16, 24], 8),
        ([2**31 - 1, 2**31 - 1], 2),
        ([2**32 - 1, 0], 2),
        ([0, 0, 0, 0, 0, 0, 0], 1),
        ([1, 1, 2, 2, 4, 4], 2),
        ([3, 6, 12, 24], 4),
        ([5, 10, 20, 40], 8),
        ([7, 14, 28, 56], 16),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 7)
        A = [rng.randint(0, 15) for _ in range(n)]
        q = 1 << rng.randint(0, 3)
        cases.append((A, q))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        A = [rng.randint(0, 2**32 - 1) for _ in range(n)]
        q = 1 << rng.randint(0, 10)
        cases.append((A, q))
    return cases
