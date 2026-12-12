SPEC = '''
sliding_window_rank_selection_batch(a, w, queries)

Given an array a of n integers, a window size w, and a list of operations, maintain order-statistics information over every sliding window of a and answer batch kth-rank queries after color swaps.

Signature:
    sliding_window_rank_selection_batch(a, w, queries)

Input:
    a: list of n integers, where 0 <= n <= 100000. Values are in [-10^9, 10^9].
    w: integer window size. If n > 0, then 1 <= w <= min(1000, n). If n == 0, queries must be empty.
    queries: list of m operations, where 0 <= m <= 100000. Each operation is a tuple:
        ('swap', i, j): swap the values at positions i and j, 0-based.
        ('query', s, k): find the kth smallest value in the window a[s:s+w], 1-based.
            Here 0 <= s <= n - w and 1 <= k <= w.

Rules:
    - Swaps are applied immediately and affect all later queries.
    - The kth smallest value counts duplicates with multiplicity.
    - Return a list of integers, one answer per query operation, in the order the queries appear.
    - If n == 0, return [].

Input size limits:
    n <= 100000, w <= 1000, m <= 100000. The solution must handle the largest sizes in about a second.

Worked example:
    a = [5, 1, 4, 2, 3]
    w = 3
    queries = [('query', 0, 2), ('swap', 0, 4), ('query', 0, 2), ('query', 2, 1)]
    Returns [4, 3, 2].
    Explanation: before the swap, window [5, 1, 4] has kth-smallest values sorted [1, 4, 5], so k=2 gives 4. After swapping positions 0 and 4, a = [3, 1, 4, 2, 5]; window [3, 1, 4] gives k=2 as 3, and window [4, 2, 5] gives k=1 as 2.
'''

ENTRY = "sliding_window_rank_selection_batch"

def brute(a, w, queries):
    arr = list(a)
    answers = []
    for op in queries:
        if op[0] == 'swap':
            _, i, j = op
            arr[i], arr[j] = arr[j], arr[i]
        elif op[0] == 'query':
            _, s, k = op
            window = arr[s:s + w]
            answers.append(sorted(window)[k - 1])
        else:
            raise ValueError("unknown operation")
    return answers

def gen_small(rng):
    cases = [
        ([], 1, []),
        ([5], 1, [('query', 0, 1)]),
        ([5], 1, [('query', 0, 1), ('swap', 0, 0), ('query', 0, 1)]),
        ([3, 1, 2], 2, [('query', 0, 1), ('query', 0, 2), ('query', 1, 1), ('query', 1, 2)]),
        ([2, 2, 2], 2, [('query', 0, 1), ('query', 0, 2), ('query', 1, 1), ('query', 1, 2)]),
        ([-10**9, 10**9], 2, [('query', 0, 1), ('query', 0, 2)]),
        ([1, 2, 3, 4], 2, [('query', 0, 2), ('swap', 0, 2), ('query', 0, 2)]),
        ([1, 2, 3, 4, 5], 3, [('query', 0, 2), ('swap', 0, 4), ('query', 0, 2), ('query', 2, 2)]),
        ([7, 7, 7, 7], 4, [('query', 0, 1), ('query', 0, 2), ('query', 0, 3), ('query', 0, 4)]),
        ([9, 8, 7, 6, 5, 4], 3, [('swap', 0, 5), ('query', 0, 1), ('query', 3, 3)]),
        ([4, 1, 4, 1, 4], 2, [('query', 0, 1), ('query', 0, 2), ('query', 2, 1), ('query', 2, 2)]),
        ([1, 2, 3], 3, [('query', 0, 1), ('query', 0, 2), ('query', 0, 3)]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 6)
        w = rng.randint(1, n)
        a = [rng.randint(-3, 3) for _ in range(n)]
        q = []
        for _ in range(rng.randint(1, 5)):
            if n > 1 and rng.random() < 0.4:
                i, j = rng.sample(range(n), 2)
                q.append(('swap', i, j))
            else:
                s = rng.randint(0, n - w)
                k = rng.randint(1, w)
                q.append(('query', s, k))
        cases.append((a, w, q))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        w = 1000
        a = [rng.randint(-10**9, 10**9) for _ in range(n)]
        q = []
        for _ in range(100000):
            if rng.random() < 0.35:
                i = rng.randrange(n)
                j = rng.randrange(n)
                q.append(('swap', i, j))
            else:
                s = rng.randint(0, n - w)
                k = rng.randint(1, w)
                q.append(('query', s, k))
        cases.append((a, w, q))
    return cases
