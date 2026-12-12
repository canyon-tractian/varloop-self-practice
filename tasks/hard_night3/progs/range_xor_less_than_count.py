SPEC = '''
range_xor_less_than_count(nums, queries)

nums is a list of n nonnegative integers. queries is a list of (l, r, t), where l and r are inclusive 0-based indices with 0 <= l <= r < n, and t is a nonnegative integer.

For each query, count unordered pairs i < j such that l <= i < j <= r and (nums[i] ^ nums[j]) <= t. Return a list of integers, one count per query, in the same order as queries.

Input limits: n <= 12000, len(queries) <= 3000, and every nums[i] and t is a 24-bit nonnegative integer (0 <= x <= 16777215). The solution must handle the largest sizes in about a second.

Worked example:
nums = [1, 2, 3]
queries = [(0, 2, 2), (0, 2, 3)]
returns [2, 3]
because the pair xors are 1^2=3, 1^3=2, and 2^3=1.
'''

ENTRY = "range_xor_less_than_count"

def brute(nums, queries):
    answers = []
    n = len(nums)
    for query in queries:
        l, r, t = query
        count = 0
        for i in range(l, r + 1):
            for j in range(i + 1, r + 1):
                if (nums[i] ^ nums[j]) <= t:
                    count += 1
        answers.append(count)
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([0], [(0, 0, 0)]),
        ([0], [(0, 0, 10)]),
        ([7], [(0, 0, 6)]),
        ([1, 2], [(0, 1, 3)]),
        ([1, 2], [(0, 1, 2)]),
        ([3, 3], [(0, 1, 0)]),
        ([3, 3], [(0, 1, 1)]),
        ([7, 5, 3], [(0, 2, 2)]),
        ([7, 5, 3], [(0, 2, 4)]),
        ([8, 4, 2, 1], [(0, 3, 15)]),
        ([8, 4, 2, 1], [(0, 3, 7)]),
        ([0, 0, 0], [(0, 2, 0)]),
        ([10, 20, 30], [(0, 2, 10)]),
        ([15, 15, 15], [(0, 2, 0)]),
        ([255, 255, 255], [(0, 2, 0)]),
        ([1, 2, 3, 4], [(0, 3, 1)]),
        ([1, 2, 3, 4], [(1, 3, 3)]),
        ([5, 5, 6], [(0, 2, 1)]),
        ([9, 9, 1, 1], [(0, 3, 8)]),
    ]
    for _ in range(30):
        n = rng.randint(0, 6)
        nums = [rng.randint(0, 15) for _ in range(n)]
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            if n == 0:
                l = r = 0
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
            t = rng.randint(0, 15)
            queries.append((l, r, t))
        cases.append((nums, queries))
    return cases

def gen_large(rng):
    cases = []
    limit = 2 ** 24 - 1
    for _ in range(3):
        n = 12000
        nums = [rng.randint(0, limit) for _ in range(n)]
        queries = []
        for _ in range(3000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            t = rng.randint(0, limit)
            queries.append((l, r, t))
        cases.append((nums, queries))
    return cases
