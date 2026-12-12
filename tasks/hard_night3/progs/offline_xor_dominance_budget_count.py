SPEC = '''offline_xor_dominance_budget_count(values, ranks, queries)

Given n items with values[i] and ranks[i], answer m offline queries.
Each query is a tuple (pos, x, r, b). Consider only items j with 0 <= j < pos.
Item j dominates the query iff (values[j] ^ x) <= b and ranks[j] >= r.
Return a list of m integers: the number of earlier items dominating each query, in query order.

Constraints:
- 0 <= n, m <= 20000.
- 0 <= values[i], x, b <= 4095.
- 1 <= ranks[i], r <= 4096.
- 0 <= pos <= n.
- The solution must handle the largest sizes in about a second.

Worked example:
values = [1, 2, 3]
ranks = [5, 1, 9]
queries = [(3, 1, 2, 1), (2, 0, 1, 0), (0, 0, 1, 0)]
returns [1, 0, 0]
'''

ENTRY = "offline_xor_dominance_budget_count"

def brute(values, ranks, queries):
    ans = []
    for query in queries:
        pos, x, r, b = query
        count = 0
        for j in range(pos):
            if (values[j] ^ x) <= b and ranks[j] >= r:
                count += 1
        ans.append(count)
    return ans

def gen_small(rng):
    cases = [
        ([], [], []),
        ([], [], [(0, 0, 1, 0)]),
        ([0], [1], [(1, 0, 1, 0)]),
        ([0], [1], [(1, 1, 1, 0)]),
        ([5], [3], [(1, 5, 3, 0)]),
        ([5], [3], [(1, 5, 4, 0)]),
        ([5], [3], [(1, 5, 3, 1)]),
        ([1, 2, 3], [5, 1, 9], [(3, 1, 2, 1), (2, 0, 1, 0), (0, 0, 1, 0)]),
        ([1, 2, 3], [5, 1, 9], [(3, 3, 1, 0)]),
        ([0, 0, 0], [2, 2, 2], [(3, 0, 2, 0)]),
        ([7, 7], [1, 9], [(2, 7, 9, 0)]),
        ([7, 7], [9, 1], [(2, 7, 9, 0)]),
        ([3, 6], [4, 4], [(2, 5, 4, 1)]),
        ([15], [1], [(1, 15, 1, 15)]),
        ([15], [1], [(1, 0, 1, 14)]),
    ]
    for _ in range(15):
        n = rng.randint(0, 6)
        values = [rng.randint(0, 7) for _ in range(n)]
        ranks = [rng.randint(1, 4) for _ in range(n)]
        m = rng.randint(0, 6)
        queries = []
        for _ in range(m):
            pos = rng.randint(0, n)
            x = rng.randint(0, 7)
            r = rng.randint(1, 4)
            b = rng.randint(0, 7)
            queries.append((pos, x, r, b))
        cases.append((values, ranks, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        values = [rng.randint(0, 4095) for _ in range(n)]
        ranks = [rng.randint(1, 4096) for _ in range(n)]
        m = 20000
        queries = []
        for _ in range(m):
            pos = rng.randint(1, n)
            x = rng.randint(0, 4095)
            r = rng.randint(1, 4096)
            b = rng.randint(0, 4095)
            queries.append((pos, x, r, b))
        cases.append((values, ranks, queries))
    return cases
