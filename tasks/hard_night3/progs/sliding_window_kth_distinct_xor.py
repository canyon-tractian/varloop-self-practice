SPEC = '''
sliding_window_kth_distinct_xor(nums, w, k, target)

Given a list nums of nonnegative integers, a window size w, an integer k, and a target integer, consider every contiguous window nums[i:i+w].

For each window:
- Let D be the set of distinct values in the window.
- Define the xor rank of a value v as v XOR target.
- Sort D by xor rank ascending. Since v XOR target is injective in v, ranks do not tie.
- Let kth be the value whose xor rank is kth smallest, or None if D has fewer than k values.
- Let window_xor be the xor of all values in the window.
- Return a tuple (kth, window_xor == target).

Return a list of such tuples, one per window, in increasing left-edge order. If len(nums) < w, return [].

Input limits:
- 0 <= len(nums) <= 200000
- 1 <= w <= len(nums), or w may exceed len(nums) and then return []
- 1 <= k <= 1000
- 0 <= nums[i] <= 2**31 - 1
- 0 <= target <= 2**31 - 1

The solution must handle the largest sizes in about one second.

Worked example:
nums = [1, 2, 3, 4], w = 2, k = 2, target = 1
Windows: [1,2], [2,3], [3,4]
[1,2]: distinct values {1,2}; xor ranks {0,3}; 2nd value is 2; xor is 3; target is 1 -> (2, False)
[2,3]: distinct values {2,3}; xor ranks {3,2}; sorted by rank gives values 3 then 2; 2nd value is 2; xor is 1; target is 1 -> (2, True)
[3,4]: distinct values {3,4}; xor ranks {2,5}; 2nd value is 4; xor is 7; target is 1 -> (4, False)
Return [(2, False), (2, True), (4, False)]
'''

ENTRY = "sliding_window_kth_distinct_xor"

def brute(nums, w, k, target):
    if w < 1 or k < 1:
        return []
    if len(nums) < w:
        return []
    out = []
    for i in range(0, len(nums) - w + 1):
        window = nums[i:i + w]
        distinct = set(window)
        ranked = [(v ^ target, v) for v in distinct]
        ranked.sort(key=lambda item: item[0])
        if k <= len(ranked):
            kth = ranked[k - 1][1]
        else:
            kth = None
        window_xor = 0
        for v in window:
            window_xor ^= v
        out.append((kth, window_xor == target))
    return out

def gen_small(rng):
    cases = [
        ([], 1, 1, 0),
        ([5], 1, 1, 3),
        ([5], 2, 1, 3),
        ([5], 1, 5, 0),
        ([1, 1, 2], 2, 1, 0),
        ([1, 1, 2], 2, 2, 0),
        ([1, 2, 3, 4], 2, 2, 1),
        ([0, 0, 0], 2, 1, 0),
        ([2**31 - 1, 2**31 - 1, 0], 2, 2, 2**31 - 1),
        ([0, 2**31 - 1], 2, 1, 2**31 - 1),
        ([5, 5, 5, 5], 3, 1, 7),
        ([1, 2, 3, 4, 5], 3, 4, 2),
        ([9, 8, 7, 6, 5, 4], 4, 3, 5),
        ([3, 3, 3, 1], 2, 2, 1),
        ([10, 20, 30, 40, 50], 5, 2, 15),
        ([1, 2, 3, 4, 5, 6, 7, 8], 3, 3, 8),
        ([2, 4, 6, 8, 10], 2, 2, 3),
        ([1, 1, 1, 2, 2, 2], 4, 2, 1),
        ([15, 14, 13, 12], 2, 1, 15),
        ([7, 7, 8, 9], 3, 2, 7),
        ([100, 200, 300, 400], 2, 2, 100),
        ([1, 2, 3, 4, 5, 6], 4, 2, 0),
        ([8, 4, 2, 1], 4, 4, 15),
        ([1, 2, 4, 8, 16], 5, 5, 31),
        ([5, 5, 6, 6, 7, 7], 3, 2, 5),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        nums = [rng.randint(0, 7) for _ in range(n)]
        w = rng.randint(1, n + 1)
        k = rng.randint(1, 4)
        target = rng.randint(0, 15)
        cases.append((nums, w, k, target))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        nums = [rng.randint(0, 2**31 - 1) for _ in range(200000)]
        cases.append((nums, 5000, 10, rng.randint(0, 2**31 - 1)))
    return cases
