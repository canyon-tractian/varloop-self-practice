SPEC = '''
kth_merge_without_heap(lists, q)

Return the q-th smallest element of the multiset formed by concatenating the lists in `lists`, using 1-based indexing.

Rules:
- `lists` is a list of lists of integers.
- Each inner list is sorted in nondecreasing order.
- Inner lists may be empty.
- Duplicate values may appear within and across lists.
- `q` is an integer.
- If `q` is not an integer, or `q < 1`, or `q > sum(len(x) for x in lists)`, return `None`.
- Otherwise return the q-th smallest integer value.
- The solution must use rank queries rather than constructing the merged sequence.
- Input limits: 1 <= len(lists) <= 2000; 0 <= len(list_i) <= 10000; total number of elements <= 20,000,000; values are integers in [-10^9, 10^9].
- The solution must handle the largest allowed inputs in about a second.

Worked example:
lists = [[1, 4, 8], [2, 5, 9], [3, 6, 10]]
q = 5
The merged order is [1, 2, 3, 4, 5, 6, 8, 9, 10], so the return value is 5.
'''

ENTRY = "kth_merge_without_heap"

def brute(lists, q):
    items = []
    for lst in lists:
        items.extend(lst)
    if not isinstance(q, int) or isinstance(q, bool):
        return None
    if q < 1 or q > len(items):
        return None
    items.sort()
    return items[q - 1]

def gen_small(rng):
    return [
        ([], 1),
        ([[]], 1),
        ([[5]], 1),
        ([[5]], 2),
        ([[1, 2, 3]], 2),
        ([[1, 2, 3]], 0),
        ([[1, 2, 3]], 4),
        ([[1, 2, 3], [4, 5, 6]], 4),
        ([[1, 2, 3], [4, 5, 6]], 6),
        ([[1, 1, 1], [1, 1]], 3),
        ([[7, 7, 7], [7, 7]], 5),
        ([[1, 5, 9], [2, 5, 8], [3, 5, 7]], 5),
        ([[-5, -1, 0], [-10, -2, 3]], 3),
        ([[10 ** 9, 10 ** 9 + 1], [10 ** 9 + 2]], 2),
        ([[-10 ** 9], [-10 ** 9 - 1]], 1),
        ([[1, 2, 3, 4, 5], [2, 3, 4, 5, 6]], 6),
        ([[1, 2, 3], [1, 2, 3]], 2),
        ([[5], [5], [5], [5]], 4),
        ([[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]], 10),
        ([[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]], 1),
        ([[2, 4, 6, 8], [1, 3, 5, 7]], 5),
        ([[0], [0], [0], [0], [0]], 5),
        ([[100, 200, 300], [50, 150, 250]], 3),
        ([[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]], 12),
        ([[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]], 13),
        ([[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]], 6),
        ([[3, 3, 3, 3, 3], [3, 3, 3]], 8),
        ([[-100, -50, 0, 50, 100], [-75, -25, 25, 75]], 5),
        ([[1, 1000000], [2, 999999]], 2),
        ([[123, 456, 789], [111, 222, 333], [444, 555, 666]], 6),
    ]

def gen_large(rng):
    m = 2000
    n = 10000
    lists = []
    for _ in range(m):
        lst = [rng.randint(0, 1000) for _ in range(n)]
        lst.sort()
        lists.append(lst)
    total = m * n
    return [(lists, 1), (lists, total // 2), (lists, total)]
