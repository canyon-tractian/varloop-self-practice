SPEC = '''
kth_xor_subset_lex_rank(nums, k)

Task:
- nums is a list of n integers, where 0 <= n <= 30 and every nums[i] is either 0 or 1.
- Consider every subset of nums. Represent a subset by its bitmask mask over indices 0..n-1: bit i is 1 exactly when nums[i] is included.
- The xor value of a subset is the bitwise xor of the included nums[i] values. Since nums[i] is 0 or 1, this is just the parity of the number of included 1-valued elements.
- The numeric rank of a subset is mask as an integer.
- Order all subsets lexicographically by (xor value, numeric rank), ascending.
- Return the kth subset in that order as a list of nums values in increasing index order.
- k is an integer with 1 <= k <= 2^n. For n = 0, the only valid k is 1 and the answer is [].
- Input size limits: n may be as large as 30, so there may be 2^30 subsets. A correct solution must handle the largest allowed inputs in about one second.

Worked example:
nums = [1, 0, 1], k = 3
Subsets ordered by (xor, mask) begin:
mask 0: xor 0, subset []
mask 2: xor 0, subset [0]
mask 5: xor 0, subset [1, 1]
mask 7: xor 0, subset [1, 0, 1]
mask 1: xor 1, subset [1]
...
The 3rd subset is mask 5, so the return value is [1, 1].
'''

ENTRY = "kth_xor_subset_lex_rank"

def brute(nums, k):
    n = len(nums)
    total = 1 << n
    if not (1 <= k <= total):
        raise ValueError("k out of range")
    subsets = []
    for mask in range(total):
        xor_value = 0
        values = []
        for i in range(n):
            if (mask >> i) & 1:
                xor_value ^= nums[i]
                values.append(nums[i])
        subsets.append((xor_value, mask, values))
    subsets.sort(key=lambda item: (item[0], item[1]))
    return subsets[k - 1][2]

def gen_small(rng):
    cases = [
        ([], 1),
        ([0], 1),
        ([0], 2),
        ([1], 1),
        ([1], 2),
        ([0, 0], 1),
        ([0, 0], 2),
        ([0, 0], 3),
        ([0, 0], 4),
        ([1, 1], 1),
        ([1, 1], 2),
        ([1, 1], 3),
        ([1, 1], 4),
        ([1, 0, 1], 3),
        ([1, 0, 1], 5),
        ([0, 1, 0, 1], 4),
        ([1, 1, 1, 1], 8),
        ([1, 0, 1, 0, 1], 7),
        ([0, 0, 0, 0, 0], 16),
        ([1, 1, 0, 1, 0], 11),
        ([1, 0, 0, 1, 0, 1], 20),
        ([0, 1, 1, 0, 1, 1], 33),
        ([1, 1, 1, 0, 0, 1], 40),
        ([0, 0, 1, 1, 1, 0], 45),
        ([1, 0, 1, 1, 0, 1], 50),
    ]
    for _ in range(10):
        n = rng.randint(0, 5)
        nums = [rng.randint(0, 1) for _ in range(n)]
        k = rng.randint(1, (1 << n))
        cases.append((nums, k))
    return cases

def gen_large(rng):
    sizes = [30, 30, 30]
    ks = [1, (1 << 29), (1 << 30)]
    cases = []
    for n, k in zip(sizes, ks):
        nums = [rng.randint(0, 1) for _ in range(n)]
        cases.append((nums, k))
    return cases
