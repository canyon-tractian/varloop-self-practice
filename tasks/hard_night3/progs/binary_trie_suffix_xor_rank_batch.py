SPEC = '''binary_trie_suffix_xor_rank_batch(a, queries)

You are given an array a of n nonnegative integers. Define prefix XORs p_i = a_0 xor a_1 xor ... xor a_i for i = 0, ..., n-1.
A query is a tuple (l, x), where 0 <= l < n and x is an integer. It asks for the rank of x among the prefix XORs in the suffix range i >= l: the number of indices i with l <= i <= n-1 such that p_i < x.
Return a list of integers, one per query, in the same order as queries.

Rules:
- a_i are integers with 0 <= a_i < 2^20.
- x is an integer with -1 <= x <= 2^20.
- l is an integer with 0 <= l < n.
- If a is empty, return [].
- The rank is the count of prefix XORs strictly less than x, not a 1-based sorted position.

Input size limits:
- 0 <= n <= 30000.
- 0 <= len(queries) <= 30000.
- The solution must handle the largest sizes in about a second.

Worked example:
a = [1, 2, 3]
queries = [(0, 2), (1, 2), (2, 2), (0, 4)]
Prefix XORs are p = [1, 3, 0].
For (0, 2): p_0 = 1 and p_2 = 0 are less than 2, so the answer is 2.
For (1, 2): only p_2 = 0 is less than 2, so the answer is 1.
For (2, 2): p_2 = 0 is less than 2, so the answer is 1.
For (0, 4): all three prefix XORs are less than 4, so the answer is 3.
Return [2, 1, 1, 3].
'''

ENTRY = "binary_trie_suffix_xor_rank_batch"

def brute(a, queries):
    p = []
    cur = 0
    for v in a:
        cur ^= v
        p.append(cur)
    ans = []
    for q in queries:
        l, x = q
        cnt = 0
        for i in range(l, len(p)):
            if p[i] < x:
                cnt += 1
        ans.append(cnt)
    return ans

def gen_small(rng):
    cases = []
    cases.append(([], []))
    cases.append(([5], [(0, 5)]))
    cases.append(([5], [(0, 4)]))
    cases.append(([5], [(0, 6)]))
    cases.append(([0, 0, 0], [(0, 1), (1, 1), (2, 1)]))
    cases.append(([7, 7, 7], [(0, 8), (0, 7), (0, 6)]))
    cases.append(([1, 2, 3], [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4)]))
    cases.append(([3, 1, 2], [(0, 2), (1, 2), (2, 2), (0, 1), (1, 1), (2, 1)]))
    cases.append(([15, 8, 4, 2, 1], [(0, 16), (0, 15), (0, 8), (0, 1), (0, 0)]))
    cases.append(([9, 9, 9, 9], [(0, 10), (0, 9), (0, 8), (3, 10), (3, 9)]))
    cases.append(([0, 1, 0, 1], [(0, 2), (1, 2), (2, 2), (3, 2), (0, 1), (1, 1)]))
    cases.append(([2 ** 20 - 1], [(0, 2 ** 20), (0, 2 ** 20 - 1), (0, 2 ** 20 - 2)]))
    cases.append(([0] * 5, [(i, 1) for i in range(5)]))
    cases.append(([5] * 5, [(i, 5) for i in range(5)]))
    cases.append(([5] * 5, [(i, 6) for i in range(5)]))
    cases.append(([10, 20, 30, 40], [(0, 15), (1, 15), (2, 15), (3, 15), (0, 25), (1, 25)]))
    cases.append(([1, 2, 4, 8, 16], [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3)]))
    cases.append(([6, 3, 5, 9], [(0, 7), (1, 7), (2, 7), (3, 7), (0, 6), (1, 6)]))
    for _ in range(10):
        n = rng.randint(1, 6)
        a = [rng.randint(0, 7) for _ in range(n)]
        q = rng.randint(1, 6)
        queries = [(rng.randint(0, n - 1), rng.randint(-1, 8)) for _ in range(q)]
        cases.append((a, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 30000
        q = 30000
        a = [rng.randint(0, 2 ** 20 - 1) for _ in range(n)]
        queries = [(rng.randint(0, n - 1), rng.randint(-1, 2 ** 20)) for _ in range(q)]
        cases.append((a, queries))
    return cases
