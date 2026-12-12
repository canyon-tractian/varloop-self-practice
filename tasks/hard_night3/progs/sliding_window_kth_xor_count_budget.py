SPEC = '''sliding_window_kth_xor_count_budget(nums, k, target_xors, budget)
Return a list of integers, one for each consecutive window of length k in nums, in left-to-right order. If len(nums) < k, return [].

For each window, consider every unordered pair of distinct elements within the window. Let x be the xor of the pair. Let c_x be the number of pairs in the window whose xor is x. For each distinct target xor t in target_xors, count min(c_t, budget + 1) pairs; duplicate hashes beyond budget + 1 are discarded. The window value is the sum over distinct target xors of those counts. target_xors may contain duplicates and is treated as a set. budget is a nonnegative integer.

Input limits: 0 <= len(nums) <= 8000, 2 <= k <= 120, 0 <= len(target_xors) <= 20, 0 <= budget <= 3, and values are nonnegative integers below 2^31. Brute force is not acceptable at the largest sizes.

Worked example: nums=[1,2,3], k=2, target_xors=[3,1], budget=0. The windows are [1,2] and [2,3]. The pair xors are 3 and 1 respectively. Each target occurs once, so the window counts are 1 and 1; return [1,1].'''

ENTRY = "sliding_window_kth_xor_count_budget"

def brute(nums, k, target_xors, budget):
    if k < 2:
        return []
    if len(nums) < k:
        return []
    targets = set(target_xors)
    result = []
    for start in range(0, len(nums) - k + 1):
        window = nums[start:start + k]
        counts = {}
        for i in range(k):
            for j in range(i + 1, k):
                x = window[i] ^ window[j]
                counts[x] = counts.get(x, 0) + 1
        total = 0
        for t in targets:
            total += min(counts.get(t, 0), budget + 1)
        result.append(total)
    return result

def gen_small(rng):
    tuples = [
        ([], 2, [], 0),
        ([7], 2, [1], 0),
        ([1, 2], 2, [3], 0),
        ([1, 2], 2, [3], 10),
        ([1, 2], 2, [4], 0),
        ([1, 2, 3], 2, [3, 1], 0),
        ([1, 1], 2, [0], 0),
        ([1, 1, 1], 2, [0], 0),
        ([1, 1, 1], 3, [0], 0),
        ([1, 1, 1], 3, [0], 2),
        ([1, 2, 3, 4], 2, [3, 1, 7], 0),
        ([5, 5, 5, 5], 4, [0], 1),
        ([1, 2, 3, 4, 5], 3, [3, 1, 7, 6], 0),
        ([9, 9, 9, 9, 9], 5, [0], 4),
        ([1, 2, 3, 4, 5, 6], 4, [3, 1, 7, 6, 5], 1),
        ([2, 3, 5, 7], 2, [1, 6, 5, 4], 0),
        ([0, 0, 0], 3, [0], 0),
        ([3, 3, 3], 3, [0], 0),
        ([1, 2], 2, [3, 3], 0),
        ([1, 2, 3], 3, [3, 1, 2], 0),
    ]
    for _ in range(12):
        n = rng.randint(2, 6)
        k = rng.randint(2, min(4, n))
        vals = [rng.randint(0, 15) for _ in range(n)]
        targets = [rng.randint(0, 15) for _ in range(rng.randint(0, 4))]
        budget = rng.randint(0, 2)
        tuples.append((vals, k, targets, budget))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 8000
        k = 120
        vals = [rng.randint(0, (1 << 31) - 1) for _ in range(n)]
        targets = list({rng.randint(0, (1 << 31) - 1) for _ in range(20)})
        budget = rng.randint(0, 3)
        tuples.append((vals, k, targets, budget))
    return tuples
