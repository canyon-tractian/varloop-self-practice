SPEC = '''persistent_fenwick_rank_batch_queries(arr, queries)

arr is a list of n integers. queries is a list of q query tuples (p, key, intervals).
For each query, consider the prefix A = arr[:p]. For an element x in A, define rank_key(x) as:
  - if x <= key: number of y in A with y <= x
  - else: number of y in A with y < x
The query asks how many array entries x in A have rank_key(x) inside at least one interval.
intervals is a list of k intervals, each interval being (lo, hi) with 0 <= lo <= hi <= p. Intervals are inclusive. If k == 0, the answer is 0. Duplicate elements are counted separately.
Return a list of q integers, one answer per query, in query order.

Limits: 0 <= n <= 120000, 0 <= q <= 6000, 0 <= k <= 4. p is between 1 and n when n > 0; if n == 0 then queries is empty. arr values and key are integers in [-1000000, 1000000]. Intervals are within [0, p]. The solution must handle the largest sizes in about a second.

Worked example:
arr = [5, 1, 5, 3]
queries = [(4, 3, [(0, 1), (3, 3)])]
rank_key values for the entries are [2, 1, 2, 2]. Only rank 1 falls inside [0, 1], so the return value is [1].
'''

ENTRY = "persistent_fenwick_rank_batch_queries"

def brute(arr, queries):
    answers = []
    for p, key, intervals in queries:
        prefix = arr[:p]
        ranks = []
        for x in prefix:
            if x <= key:
                r = sum(1 for y in prefix if y <= x)
            else:
                r = sum(1 for y in prefix if y < x)
            ranks.append(r)
        count = 0
        for r in ranks:
            for lo, hi in intervals:
                if lo <= r <= hi:
                    count += 1
                    break
        answers.append(count)
    return answers

def gen_small(rng):
    return [
        ([], []),
        ([7], [(1, 0, [(0, 1)])]),
        ([7], [(1, 7, [(0, 1)])]),
        ([5, 5], [(2, 10, [(0, 2)])]),
        ([5, 5], [(2, 4, [(0, 2)])]),
        ([1, 2, 3], [(3, 2, [(0, 2)])]),
        ([1, 2, 3], [(3, 2, [(2, 2)])]),
        ([4, 4, 4, 1], [(4, 2, [(0, 1), (2, 3)])]),
        ([4, 4, 4, 1], [(4, 2, [(2, 3)])]),
        ([9, 8, 7, 6, 5], [(5, 7, [(0, 4)])]),
        ([9, 8, 7, 6, 5], [(5, 7, [(3, 4)])]),
        ([2, 2, 2], [(3, 1, [(0, 3)])]),
        ([2, 2, 2], [(3, 2, [(0, 3)])]),
        ([2, 2, 2], [(3, 3, [(0, 3)])]),
        ([10, -5, 10, 0], [(4, 0, [(0, 4)])]),
        ([10, -5, 10, 0], [(4, 0, [(1, 1)])]),
        ([3, 3, 1, 1], [(4, 2, [(0, 4)])]),
        ([3, 3, 1, 1], [(4, 2, [(2, 2)])]),
        ([3, 3, 1, 1], [(4, 2, [(3, 4)])]),
        ([5, 1, 5, 3], [(4, 3, [(0, 1), (3, 3)])]),
        ([5, 1, 5, 3], [(4, 3, [(2, 2)])]),
        ([5, 1, 5, 3], [(4, 3, [(1, 1)])]),
        ([1, 1, 1, 2, 2], [(5, 1, [(0, 5)])]),
        ([1, 1, 1, 2, 2], [(5, 1, [(3, 3)])]),
        ([1, 1, 1, 2, 2], [(5, 1, [(4, 5)])]),
        ([-100, 100], [(2, 0, [(0, 2)])]),
        ([-100, 100], [(2, 0, [(1, 1)])]),
        ([-100, 100], [(2, 0, [(2, 2)])]),
        ([7], [(1, 100, [(0, 0)])]),
        ([7], [(1, -100, [(0, 0)])]),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120000
        arr = [rng.randint(-1000000, 1000000) for _ in range(n)]
        queries = []
        for _ in range(6000):
            p = rng.randint(1, n)
            key = rng.randint(-1000001, 1000001)
            k = rng.randint(1, 4)
            intervals = []
            for _ in range(k):
                lo = rng.randint(0, p)
                hi = rng.randint(lo, p)
                intervals.append((lo, hi))
            queries.append((p, key, intervals))
        cases.append((arr, queries))
    return cases
