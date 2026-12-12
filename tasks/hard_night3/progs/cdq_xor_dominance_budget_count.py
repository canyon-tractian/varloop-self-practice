import random

SPEC = '''
cdq_xor_dominance_budget_count(a, queries)

You are given an array a of n integers and q offline count queries.
Each query is a tuple (l, r, budget), where 0 <= l <= r < n and budget is an integer.
For each query, count unordered pairs (i, j) with l <= i < j <= r such that
(a[i] ^ a[j]) < budget.

Return a list of q integers, one count per query, in the same order as queries.

Input limits:
- 0 <= n <= 20000
- 0 <= q <= 20000
- 0 <= a[i] < 2^20
- 0 <= budget <= 2^20
- Queries are inclusive on both ends.

The solution must handle the largest sizes in about a second.

Worked example:
a = [1, 2, 3]
queries = [(0, 2, 2), (0, 2, 3)]
Pairs and XORs: (0,1): 3, (0,2): 2, (1,2): 1.
For budget 2, only (1,2) qualifies, so the answer is 1.
For budget 3, (0,2) and (1,2) qualify, so the answer is 2.
Return [1, 2].
'''

ENTRY = "cdq_xor_dominance_budget_count"

def brute(a, queries):
    answers = []
    n = len(a)
    for l, r, budget in queries:
        cnt = 0
        for i in range(l, r + 1):
            for j in range(i + 1, r + 1):
                if (a[i] ^ a[j]) < budget:
                    cnt += 1
        answers.append(cnt)
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([0], [(0, 0, 1)]),
        ([7], [(0, 0, 0)]),
        ([7], [(0, 0, 8)]),
        ([1, 1], [(0, 1, 1)]),
        ([1, 1], [(0, 1, 0)]),
        ([1, 2], [(0, 1, 3)]),
        ([1, 2], [(0, 1, 4)]),
        ([1, 2], [(0, 1, 2)]),
        ([5, 5, 5], [(0, 2, 1)]),
        ([5, 5, 5], [(0, 2, 0)]),
        ([3, 6, 5], [(0, 2, 4)]),
        ([3, 6, 5], [(0, 2, 3)]),
        ([8, 9], [(0, 1, 1)]),
        ([8, 9], [(0, 1, 2)]),
        ([0, 1, 2, 3], [(0, 3, 2)]),
        ([0, 1, 2, 3], [(1, 2, 2)]),
        ([0, 1, 2, 3], [(0, 1, 4)]),
        ([10, 20, 30], [(0, 2, 100)]),
        ([10, 20, 30], [(0, 2, 1)]),
        ([4, 4, 8], [(0, 2, 5)]),
        ([4, 4, 8], [(0, 2, 13)]),
        ([2, 3, 1], [(0, 2, 2)]),
        ([2, 3, 1], [(0, 2, 3)]),
        ([15, 16], [(0, 1, 31)]),
        ([15, 16], [(0, 1, 32)]),
        ([7, 8, 9, 10], [(0, 3, 16)]),
    ]
    for _ in range(10):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            budget = rng.randint(0, 20)
            queries.append((l, r, budget))
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        q = 20000
        a = [rng.randrange(1 << 20) for _ in range(n)]
        queries = []
        for _ in range(q):
            l = rng.randrange(n)
            r = rng.randrange(l, n)
            budget = rng.randrange(1 << 20)
            queries.append((l, r, budget))
        cases.append((a, queries))
    return cases
