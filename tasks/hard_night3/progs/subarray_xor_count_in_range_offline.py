SPEC = '''
subarray_xor_count_in_range_offline(arr, lo, hi)

Given an integer array `arr` and inclusive integers `lo` and `hi` with `lo <= hi`, count the number of non-empty contiguous subarrays whose bitwise XOR lies in the inclusive range `[lo, hi]`.

Return a single integer: the count of subarrays `arr[i:j+1]` (`0 <= i <= j < len(arr)`) such that `lo <= xor(arr[i:j+1]) <= hi`.

Rules:
- `arr` may be empty; return `0`.
- Elements of `arr` are integers in `[0, 2^20 - 1]`.
- `lo` and `hi` are integers in `[0, 2^20]`, with `lo <= hi`.
- The solution must handle `len(arr)` up to `100000` in about one second.
- Arguments and return values are plain Python literals.

Worked example:
`subarray_xor_count_in_range_offline([4, 2, 6], 2, 6)` returns `5`.
The qualifying subarrays are `[4]`, `[2]`, `[6]`, `[4, 2]`, and `[2, 6]`; `[4, 2, 6]` has XOR `0`, which is outside the range.
'''

ENTRY = "subarray_xor_count_in_range_offline"

def brute(arr, lo, hi):
    count = 0
    n = len(arr)
    for i in range(n):
        cur = 0
        for j in range(i, n):
            cur ^= arr[j]
            if lo <= cur <= hi:
                count += 1
    return count

def gen_small(rng):
    tuples = [
        ([], 0, 10),
        ([5], 5, 5),
        ([5], 6, 10),
        ([0], 0, 0),
        ([7], 0, 100),
        ([1, 2, 3], 0, 7),
        ([1, 2, 3], 4, 7),
        ([4, 2, 6], 2, 6),
        ([8, 9, 1], 0, 15),
        ([10, 20, 30], 5, 25),
        ([255], 0, 255),
        ([255], 256, 300),
        ([15, 10, 5], 0, 15),
        ([3, 6, 5, 1], 2, 6),
        ([0, 0, 0], 0, 0),
        ([1, 1, 1], 1, 1),
        ([2, 2, 2], 0, 3),
        ([9, 9, 9], 8, 10),
        ([7, 8, 9], 7, 9),
        ([13, 11, 7], 8, 13),
        ([2, 3, 1, 4], 1, 4),
        ([5, 5, 5, 5], 4, 6),
        ([6, 3, 5], 0, 1),
        ([14, 7, 9], 7, 14),
        ([1, 2, 4, 8], 3, 9),
    ]
    for _ in range(10):
        n = rng.randint(0, 6)
        arr = [rng.randint(0, 15) for _ in range(n)]
        lo = rng.randint(0, 15)
        hi = rng.randint(lo, 15)
        tuples.append((arr, lo, hi))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 100000
        arr = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        lo = rng.randint(0, 1 << 20)
        hi = rng.randint(lo, 1 << 20)
        tuples.append((arr, lo, hi))
    return tuples
