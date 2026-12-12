SPEC = '''
subarray_xor_depth_limit_window(arr, B)

Given a list arr of nonnegative integers and an integer B, return the largest
number of pairwise disjoint nonempty subarrays of arr such that each chosen
subarray's xor fits within B bits.

Definitions:
- bit_length(0) = 0; for v > 0, bit_length(v) = floor(log2(v)) + 1.
- A subarray is a contiguous nonempty slice arr[i:j], 0 <= i < j <= len(arr).
- Its xor is the bitwise xor of arr[i], ..., arr[j-1].
- A subarray fits within B bits iff bit_length(xor) <= B.
- Disjoint means no two chosen subarrays share an index. Chosen subarrays need
  not cover arr; elements may be skipped.
- Return an integer: the maximum possible number of chosen subarrays.

Constraints:
- 0 <= len(arr) <= 4000.
- 0 <= arr[i] < 2^31.
- 0 <= B <= 31.
- The solution must handle the largest sizes in about a second.

Worked example:
- arr = [5, 6, 3, 9], B = 2.
- Return 2.
- One optimal choice is subarray [5, 6], whose xor is 3 and bit length 2, and
  subarray [3], whose xor is 3 and bit length 2.
'''

ENTRY = "subarray_xor_depth_limit_window"


def brute(arr, B):
    n = len(arr)
    pref = [0] * (n + 1)
    for i, x in enumerate(arr):
        pref[i + 1] = pref[i] ^ x

    def feasible(i, j):
        return (pref[j] ^ pref[i]).bit_length() <= B

    def rec(i):
        if i >= n:
            return 0
        best = rec(i + 1)
        for j in range(i + 1, n + 1):
            if feasible(i, j):
                value = 1 + rec(j)
                if value > best:
                    best = value
        return best

    return rec(0)


def gen_small(rng):
    cases = [
        ([], 0),
        ([], 31),
        ([0], 0),
        ([0], 1),
        ([1], 1),
        ([2], 1),
        ([3], 2),
        ([4], 2),
        ([7], 3),
        ([8], 3),
        ([15], 4),
        ([16], 4),
        ([5, 6], 2),
        ([5, 6, 3, 9], 2),
        ([1, 1], 1),
        ([1, 2], 1),
        ([3, 3], 2),
        ([0, 0, 0], 0),
        ([1, 2, 3], 2),
        ([2, 2, 2], 2),
        ([4, 4], 3),
        ([8, 8], 4),
        ([7, 8], 3),
        ([9, 1], 4),
        ([5, 5, 5], 3),
        ([6, 7, 1], 3),
        ([1, 1, 1], 1),
        ([2, 2, 2, 2], 2),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        arr = [rng.randint(0, 15) for _ in range(n)]
        B = rng.randint(0, 4)
        cases.append((arr, B))
    return cases


def gen_large(rng):
    cases = []
    for B in (0, 12, 31):
        arr = [rng.randint(0, (1 << 31) - 1) for _ in range(4000)]
        cases.append((arr, B))
    return cases
