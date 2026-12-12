import random

SPEC = '''
online_union_count_under_rank_budget(n, ranks, operations, budget)

You are given n items labeled 0 through n-1. ranks is a list of n positive integers; ranks[i] is the rank of item i.

operations is a list of operations applied in order. Each operation is either:
  ('union', i, j): try to union items i and j. The union is performed only if ranks[i] + ranks[j] <= budget; otherwise it is ignored.
  ('query', i, r): ask how many items k in the same connected component as i have ranks[k] <= r.

Return a list of integers: the answer to every query operation, in the order the queries appear.

Input limits:
  0 <= n <= 60000
  0 <= len(operations) <= 90000
  ranks[i] is an integer in [1, 100]
  budget is an integer in [0, 150]
  query r is an integer in [0, 100]
  All indices i, j are valid item indices.

The solution must handle the largest sizes in about a second.

Worked example:
online_union_count_under_rank_budget(
    3,
    [2, 3, 4],
    [('union', 0, 1), ('query', 0, 3), ('query', 2, 4)],
    5
)
returns [2, 1]
because the union of items 0 and 1 is allowed (2 + 3 = 5 <= 5); the first query counts items 0 and 1 (ranks 2 and 3), and the second query counts only item 2.
'''

ENTRY = "online_union_count_under_rank_budget"


def brute(n, ranks, operations, budget):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(i, j):
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[ri] = rj

    answers = []
    for op in operations:
        if op[0] == 'union':
            i, j = op[1], op[2]
            if ranks[i] + ranks[j] <= budget:
                union(i, j)
        elif op[0] == 'query':
            i, r = op[1], op[2]
            ri = find(i)
            count = 0
            for k in range(n):
                if ranks[k] <= r and find(k) == ri:
                    count += 1
            answers.append(count)
    return answers


def gen_small(rng):
    tuples = [
        (0, [], [], 0),
        (1, [5], [], 10),
        (1, [5], [('query', 0, 5)], 10),
        (2, [3, 4], [('union', 0, 1), ('query', 0, 10)], 7),
        (2, [6, 6], [('union', 0, 1), ('query', 0, 10)], 7),
        (2, [1, 9], [('union', 0, 1), ('query', 0, 5)], 10),
        (2, [1, 9], [('union', 0, 1), ('query', 0, 9)], 10),
        (3, [5, 5, 5], [('union', 0, 1), ('union', 1, 2), ('query', 0, 5)], 10),
        (2, [0, 0], [('union', 0, 1), ('query', 0, 0)], 0),
        (2, [1, 1], [('union', 0, 1), ('query', 0, 10)], 0),
        (2, [1, 2], [('query', 0, 0)], 10),
        (3, [2, 2, 8], [('union', 0, 1), ('query', 0, 2), ('query', 1, 2), ('query', 2, 2)], 4),
        (3, [1, 10, 1], [('union', 0, 1), ('union', 0, 2), ('query', 0, 10)], 5),
        (3, [1, 2, 3], [('query', 0, 10), ('query', 1, 10), ('query', 2, 10)], 100),
        (4, [1, 1, 1, 1], [('union', 0, 1), ('union', 1, 2), ('union', 2, 3), ('query', 0, 1)], 2),
        (2, [7, 3], [('union', 0, 1), ('query', 0, 10)], 10),
        (2, [7, 3], [('union', 0, 1), ('query', 0, 10)], 9),
        (2, [5, 5], [('union', 0, 1), ('query', 0, 5)], 10),
        (2, [5, 5], [('union', 0, 1), ('query', 0, 4)], 10),
        (5, [1, 2, 3, 4, 5], [('union', 0, 1), ('union', 2, 3), ('query', 0, 3), ('query', 2, 3), ('query', 4, 5)], 7),
        (6, [4, 1, 4, 2, 3, 5], [('union', 0, 1), ('union', 2, 3), ('union', 4, 5), ('query', 0, 4), ('query', 2, 4), ('query', 4, 5)], 5),
    ]

    while len(tuples) < 28:
        n = rng.randint(0, 6)
        ranks = [rng.randint(1, 6) for _ in range(n)]
        m = rng.randint(0, 12)
        operations = []
        for _ in range(m):
            if n == 0:
                break
            if rng.random() < 0.55:
                i, j = rng.randint(0, n - 1), rng.randint(0, n - 1)
                operations.append(('union', i, j))
            else:
                i = rng.randint(0, n - 1)
                r = rng.randint(0, 6)
                operations.append(('query', i, r))
        budget = rng.randint(0, 12)
        tuples.append((n, ranks, operations, budget))

    return tuples


def gen_large(rng):
    result = []
    for _ in range(3):
        n = 60000
        ranks = [rng.randint(1, 100) for _ in range(n)]
        operations = []
        for i in range(90000):
            if i % 2 == 0:
                i1, i2 = rng.randint(0, n - 1), rng.randint(0, n - 1)
                operations.append(('union', i1, i2))
            else:
                i1 = rng.randint(0, n - 1)
                r = rng.randint(0, 100)
                operations.append(('query', i1, r))
        budget = 150
        result.append((n, ranks, operations, budget))
    return result
