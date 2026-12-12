SPEC = '''
online_set_union_offline_union_count(n, updates, queries)

You are given a fixed universe of n elements numbered 0 through n-1. The global set S starts empty.

updates is a list of (op, l, r) tuples applied in the given order. op is either 'set' or 'clear'. 'set' makes every element in [l, r) present in S; 'clear' makes every element in [l, r) absent from S.

queries is a list of queries. Each query is a list of intervals [l, r). For that query, count how many elements belong to the union of the intervals and are present in S after all updates have been applied.

Return a list of integers, one per query, giving those counts.

Rules:
- 0 <= n <= 200000.
- len(updates) <= 100000.
- len(queries) <= 100000.
- Each interval satisfies 0 <= l < r <= n.
- Each query has at most 5 intervals.
- The total number of intervals across all queries is at most 300000.
- op is 'set' or 'clear'.
- The solution must handle the largest allowed sizes in about a second.

Worked example:
n = 5
updates = [('set', 0, 3), ('clear', 1, 4)]
queries = [[[0, 5]], [[0, 2], [2, 5]], [[1, 4]], []]

After the updates, S = {0}.
The query answers are:
- union [0, 5): 1 present element
- union [0, 2) ∪ [2, 5) = [0, 5): 1 present element
- union [1, 4): 0 present elements
- empty union: 0

Return [1, 1, 0, 0].
'''

ENTRY = "online_set_union_offline_union_count"

def brute(n, updates, queries):
    present = [False] * n
    for op, l, r in updates:
        if op == 'set':
            for i in range(l, r):
                present[i] = True
        elif op == 'clear':
            for i in range(l, r):
                present[i] = False
        else:
            raise ValueError('bad op')

    answers = []
    for intervals in queries:
        count = 0
        for x in range(n):
            if not present[x]:
                continue
            for l, r in intervals:
                if l <= x < r:
                    count += 1
                    break
        answers.append(count)
    return answers

def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [], [[]]),
        (1, [('set', 0, 1)], [[]]),
        (1, [('set', 0, 1)], [[[0, 1]]]),
        (1, [('clear', 0, 1)], [[[0, 1]]]),
        (2, [('set', 0, 2)], [[[0, 2]]]),
        (5, [('set', 0, 5)], [[[0, 3], [2, 5]]]),
        (5, [('set', 0, 5)], [[[0, 3], [0, 3]]]),
        (5, [('set', 0, 5)], [[[0, 2], [2, 5]]]),
        (5, [('set', 0, 5)], [[[1, 4], [0, 2]]]),
        (5, [('set', 0, 5)], [[[0, 1], [3, 5]]]),
        (5, [('clear', 0, 5)], [[[0, 5]]]),
        (5, [('set', 1, 4)], [[[0, 5]]]),
        (5, [('set', 1, 4), ('clear', 2, 3)], [[[0, 5]]]),
        (3, [('set', 0, 3)], [[[0, 3]], [[0, 1]], [[2, 3]]]),
        (4, [('set', 0, 4)], [[[0, 4]], [[0, 4]]]),
        (6, [('set', 2, 4)], [[[0, 6]]]),
        (6, [('set', 2, 4), ('set', 0, 6)], [[[0, 6]]]),
        (6, [('set', 0, 6), ('clear', 2, 4)], [[[0, 6]]]),
        (7, [('set', 0, 7)], [[[3, 5]]]),
    ]

    for _ in range(15):
        n = rng.randint(0, 6)
        updates = []
        for _ in range(rng.randint(0, 3)):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l + 1, n)
            op = rng.choice(['set', 'clear'])
            updates.append((op, l, r))

        queries = []
        for _ in range(rng.randint(0, 3)):
            intervals = []
            for _ in range(rng.randint(0, 3)):
                if n == 0:
                    break
                l = rng.randint(0, n - 1)
                r = rng.randint(l + 1, n)
                intervals.append((l, r))
            queries.append(intervals)

        cases.append((n, updates, queries))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        updates = []
        for _ in range(100000):
            l = rng.randint(0, n - 1)
            r = min(n, l + rng.randint(1, 50))
            op = rng.choice(['set', 'clear'])
            updates.append((op, l, r))

        queries = []
        for _ in range(100000):
            intervals = []
            for _ in range(2):
                l = rng.randint(0, n - 1)
                r = rng.randint(l + 1, n)
                intervals.append((l, r))
            queries.append(intervals)

        cases.append((n, updates, queries))

    return cases
