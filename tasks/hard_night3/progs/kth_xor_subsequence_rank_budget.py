SPEC = '''
kth_xor_subsequence_rank_budget(nums, B, k)

nums is a list of distinct powers of two. B is a nonnegative integer. k is a positive integer.

Consider every subset of nums, including the empty subset. A subset is feasible when its sum is at most B. Compute the xor of the elements in the subset; the empty subset has xor 0. Collect the set of attainable xor values.

Lexicographic order on xor values is the order of their binary representations without leading zeros: compare by length first, then bit by bit. For nonnegative integers this is the same as increasing numeric order.

Return the kth attainable xor value in that order. k is always valid: 1 <= k <= number of attainable xor values.

Input limits: 0 <= len(nums) <= 40; B is a nonnegative integer; k is at most 2^40. The largest cases have len(nums) = 40 and k near 2^40, and must be solved in about a second.

Worked example:
nums = [1, 2, 4]
B = 6
k = 5

Feasible xor values are {0, 1, 2, 3, 4, 5, 6}. The 5th value is 4.
'''

ENTRY = "kth_xor_subsequence_rank_budget"

def brute(nums, B, k):
    n = len(nums)
    vals = set()
    for mask in range(1 << n):
        s = 0
        x = 0
        for i in range(n):
            if (mask >> i) & 1:
                s += nums[i]
                x ^= nums[i]
        if s <= B:
            vals.add(x)
    return sorted(vals)[k - 1]

def gen_small(rng):
    cases = [
        ([], 0, 1),
        ([1], 0, 1),
        ([8], 7, 1),
        ([8], 8, 2),
        ([1, 2], 3, 4),
        ([1, 2, 4, 8, 16], 31, 32),
        ([1, 2, 4, 8, 16], 0, 1),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 5)
        bits = sorted(rng.sample(range(0, 6), n))
        nums = [1 << b for b in bits]
        maxv = sum(nums)
        B = rng.randint(0, maxv)
        vals = set()
        for mask in range(1 << n):
            s = 0
            x = 0
            for i in range(n):
                if (mask >> i) & 1:
                    s += nums[i]
                    x ^= nums[i]
            if s <= B:
                vals.add(x)
        k = rng.randint(1, len(vals))
        cases.append((nums, B, k))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 40
        bits = sorted(rng.sample(range(0, 64), n))
        nums = [1 << b for b in bits]
        B = sum(nums)
        k = rng.randint(1, 1 << n)
        cases.append((nums, B, k))
    return cases
