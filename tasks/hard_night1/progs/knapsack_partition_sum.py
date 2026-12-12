SPEC = '''
knapsack_partition_sum(nums): Given a list nums of positive integers (the list itself may be empty), return True if the integers can be partitioned into two subsets whose sums are equal, and False otherwise. Each element is an integer from 1 to 50 inclusive, and len(nums) <= 800, so the total sum is at most 40000. The solution must handle the largest allowed inputs in about a second.
Example: knapsack_partition_sum([1, 5, 11, 5]) returns True, because the total is 22 and one subset, [1, 5, 5], sums to 11.
'''
ENTRY = "knapsack_partition_sum"

def brute(nums):
    n = len(nums)
    total = sum(nums)
    if total % 2:
        return False
    target = total // 2
    for mask in range(0, 1 << n):
        s = 0
        for i in range(n):
            if (mask >> i) & 1:
                s += nums[i]
                if s > target:
                    break
        if s == target:
            return True
    return False

def gen_small(rng):
    return [
        ([],),
        ([1],),
        ([7],),
        ([1, 1],),
        ([2, 2, 2, 2],),
        ([1, 2],),
        ([1, 2, 3],),
        ([1, 2, 4, 8],),
        ([1, 2, 3, 4],),
        ([1, 2, 3, 4, 5, 6, 7, 8],),
        ([3, 3, 3, 3],),
        ([1, 1, 2],),
        ([5, 5, 10],),
        ([1, 2, 4, 5],),
        ([1, 2, 4, 6],),
        ([1, 2, 4, 7],),
        ([2, 4, 6, 8],),
        ([1, 3, 5, 7],),
        ([1, 4, 5, 8],),
        ([2, 3, 5, 6],),
        ([1, 2, 3, 5, 6],),
        ([1, 2, 3, 4, 5, 6, 7, 9],),
        ([1, 2, 3, 4, 5, 6, 7, 10],),
        ([1, 2, 3, 4, 5, 6, 7, 11],),
        ([100, 1, 99],),
        ([100, 1, 98],),
        ([1000, 999, 1],),
        ([1000, 998, 1],),
        ([50, 50, 50, 50],),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10],),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 11],),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 12],),
        ([1, 2, 3, 4, 5, 6, 7, 8, 10, 11],),
        ([1, 2, 3, 4, 5, 6, 7, 9, 10, 11],),
    ]

def gen_large(rng):
    def make(n):
        return [rng.randint(1, 50) for _ in range(n)]
    return [
        ([50] * 800,),
        (make(800),),
        (make(800),),
    ]
