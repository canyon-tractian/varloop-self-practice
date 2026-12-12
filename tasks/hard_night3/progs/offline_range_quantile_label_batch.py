SPEC = '''
offline_range_quantile_label_batch(values, labels, queries)

Given:
- values: a list of n integers.
- labels: a list of n strings, same length as values.
- queries: a list of q tuples (l, r, k), where 0 <= l <= r < n, k is 1-based, and 1 <= k <= r - l + 1.

For each query, consider the subarray values[l:r+1] with labels[l:r+1]. Sort those elements by the key (values[i], labels[i]) in ascending order, where integers compare numerically and strings compare lexicographically by Python string order. Return the label of the kth element in that sorted order. If several elements have the same key, they return the same label.

Return a list of q strings, one answer per query, in query order.

Limits:
- 0 <= n <= 20000.
- 0 <= q <= 20000.
- labels have length at most 8 and contain printable ASCII characters.
- values are integers in [-1000000000, 1000000000].
- Every query is valid.
- A correct solution must handle the largest sizes in about one second.

Worked example:
values = [3, 1, 2, 1]
labels = ['c', 'a', 'b', 'd']
queries = [(0, 3, 1), (0, 3, 2), (0, 3, 3), (0, 3, 4), (1, 2, 1)]

The full range sorted by (value, label) is:
(1, 'a'), (1, 'd'), (2, 'b'), (3, 'c')

So the answers are ['a', 'd', 'b', 'c', 'a'].
'''

ENTRY = "offline_range_quantile_label_batch"

def brute(values, labels, queries):
    answers = []
    for l, r, k in queries:
        items = list(zip(values[l:r + 1], labels[l:r + 1]))
        items.sort(key=lambda item: (item[0], item[1]))
        answers.append(items[k - 1][1])
    return answers

def gen_small(rng):
    cases = [
        ([], [], []),
        ([5], ['x'], [(0, 0, 1)]),
        ([3, 1, 2], ['c', 'a', 'b'], [(0, 2, 1), (0, 2, 2), (0, 2, 3)]),
        ([2, 2], ['b', 'a'], [(0, 1, 1), (0, 1, 2)]),
        ([2, 2], ['a', 'a'], [(0, 1, 1), (0, 1, 2)]),
        ([1, 1, 1], ['c', 'a', 'b'], [(0, 2, 1), (0, 2, 2), (0, 2, 3)]),
        ([-5, 0, 10], ['neg', 'zero', 'pos'], [(0, 2, 1), (0, 2, 2), (0, 2, 3)]),
        ([7, 7, 7, 7], ['d', 'c', 'b', 'a'], [(0, 3, 1), (0, 3, 2), (0, 3, 3), (0, 3, 4)]),
        ([9], ['only'], [(0, 0, 1)]),
        ([4, 4, 1], ['b', 'a', 'z'], [(0, 2, 1), (0, 2, 2), (0, 2, 3)]),
        ([0, 0, 0], ['m', 'n', 'o'], [(0, 2, 2)]),
        ([10, 10, 10], ['b', 'a', 'c'], [(0, 2, 1), (0, 2, 2), (0, 2, 3)]),
        ([1, 2, 3, 4, 5], ['e', 'd', 'c', 'b', 'a'], [(1, 3, 1), (1, 3, 2), (1, 3, 3)]),
        ([5, 5, 5, 5, 5], ['a', 'b', 'c', 'd', 'e'], [(0, 4, 3)]),
        ([3, 1, 3, 1], ['x', 'y', 'z', 'w'], [(0, 3, 1), (0, 3, 2), (0, 3, 3), (0, 3, 4)]),
        ([2, 2, 2], ['q', 'q', 'q'], [(0, 2, 2)]),
        ([8, 8], ['same', 'same'], [(0, 1, 1), (0, 1, 2)]),
        ([1, 1], ['b', 'a'], [(0, 1, 1), (0, 1, 2)]),
        ([6, 6, 6, 6], ['b', 'a', 'd', 'c'], [(0, 3, 2)]),
        ([0], ['only'], [(0, 0, 1)]),
        ([100, 100], ['z', 'y'], [(0, 1, 1), (0, 1, 2)]),
        ([-1, -1], ['b', 'a'], [(0, 1, 1), (0, 1, 2)]),
        ([5, 5, 5], ['c', 'a', 'b'], [(0, 2, 3)]),
        ([2, 1, 2], ['b', 'a', 'c'], [(0, 2, 1), (0, 2, 2), (0, 2, 3)]),
        ([3, 3, 1, 1], ['b', 'a', 'd', 'c'], [(0, 3, 1), (0, 3, 2), (0, 3, 3), (0, 3, 4)]),
        ([7, 7, 7], ['a', 'b', 'a'], [(0, 2, 1), (0, 2, 2), (0, 2, 3)]),
    ]
    while len(cases) < 28:
        n = rng.randint(1, 7)
        values = [rng.choice([-2, -1, 0, 1, 2, 5]) for _ in range(n)]
        labels = [rng.choice(['a', 'b', 'c', 'aa', 'ab']) for _ in range(n)]
        q = rng.randint(1, 4)
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            k = rng.randint(1, r - l + 1)
            queries.append((l, r, k))
        cases.append((values, labels, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        values = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        labels = [''.join(rng.choice('abc') for _ in range(rng.randint(1, 3))) for _ in range(n)]
        q = 20000
        queries = []
        for _ in range(q):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            k = rng.randint(1, r - l + 1)
            queries.append((l, r, k))
        cases.append((values, labels, queries))
    return cases
