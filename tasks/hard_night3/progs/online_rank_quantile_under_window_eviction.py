SPEC = '''
online_rank_quantile_under_window_eviction(operations, window_size, k)

operations is a list of operation tuples processed in order. Each operation is one of:
- ("insert", x): insert integer x into the sliding multiset.
- ("rank", x): ask for the number of elements currently in the multiset that are <= x.
- ("kth",): ask for the kth smallest element currently in the multiset, where k is 1-based.

window_size is a positive integer. At most window_size most recent inserted values are retained; older values are evicted FIFO. k is a positive integer with 1 <= k <= window_size.

Return a list with one answer for every ("rank", x) and ("kth",) operation, in the same order as those operations appear. For ("kth",), if k is greater than the current multiset size, return None.

Input size limits: len(operations) <= 200000; window_size <= 10000; k <= window_size; all inserted and queried integers are between -1000000000 and 1000000000 inclusive. The solution must handle the largest sizes in about a second.

Worked example:
operations = [("insert", 5), ("insert", 1), ("insert", 9), ("rank", 5), ("kth",)]
window_size = 2
k = 1
After the inserts, the retained multiset is {1, 9}. The rank query counts elements <= 5, so the answer is 1. The kth query returns the smallest retained element, 1. Return [1, 1].
'''

ENTRY = "online_rank_quantile_under_window_eviction"

def brute(operations, window_size, k):
    from collections import deque
    win = deque()
    answers = []
    for op in operations:
        kind = op[0]
        if kind == "insert":
            win.append(op[1])
            while len(win) > window_size:
                win.popleft()
        elif kind == "rank":
            x = op[1]
            answers.append(sum(1 for v in win if v <= x))
        elif kind == "kth":
            if k <= len(win):
                answers.append(sorted(win)[k - 1])
            else:
                answers.append(None)
    return answers

def gen_small(rng):
    return [
        ([], 3, 1),
        ([("insert", 7)], 1, 1),
        ([("insert", 7), ("kth",)], 1, 1),
        ([("insert", 5), ("insert", 5), ("rank", 5)], 2, 1),
        ([("insert", 3), ("insert", 1), ("insert", 2), ("kth",)], 3, 2),
        ([("insert", 10), ("insert", 20), ("insert", 30), ("rank", 15)], 2, 1),
        ([("insert", 10), ("insert", 20), ("insert", 30), ("kth",)], 2, 2),
        ([("insert", -5), ("insert", 5), ("rank", 0)], 2, 1),
        ([("insert", 100), ("insert", 200), ("insert", 300), ("insert", 400), ("rank", 250)], 2, 1),
        ([("insert", 4), ("insert", 4), ("insert", 4), ("kth",)], 3, 2),
        ([("insert", 1), ("insert", 2), ("insert", 3), ("kth",)], 3, 3),
        ([("insert", 1), ("insert", 2), ("insert", 3), ("kth",)], 2, 2),
        ([("insert", 9), ("insert", 9), ("insert", 1), ("rank", 9)], 2, 1),
        ([("insert", 5), ("rank", 4), ("rank", 5), ("rank", 6)], 1, 1),
        ([("insert", 8), ("insert", 8), ("insert", 8), ("rank", 8)], 2, 2),
        ([("insert", 2), ("insert", 4), ("insert", 6), ("insert", 8), ("kth",)], 2, 1),
        ([("insert", -100), ("insert", 100), ("rank", 0)], 2, 1),
        ([("insert", 1), ("insert", 2), ("insert", 3), ("insert", 4), ("rank", 2)], 2, 1),
        ([("insert", 5), ("insert", 5), ("insert", 5), ("kth",)], 1, 1),
        ([("insert", 7), ("insert", 7), ("insert", 7), ("insert", 7), ("rank", 7)], 3, 3),
        ([("insert", 0), ("insert", 0), ("rank", -1)], 2, 1),
        ([("insert", 0), ("insert", 0), ("rank", 0)], 2, 1),
        ([("insert", 1), ("insert", 2), ("insert", 3), ("insert", 4), ("insert", 5), ("rank", 3)], 3, 1),
        ([("insert", 10), ("insert", 20), ("insert", 30), ("insert", 40), ("kth",)], 3, 2),
        ([("insert", 1), ("insert", 1), ("insert", 2), ("insert", 2), ("insert", 3), ("kth",)], 5, 3),
        ([("insert", 1000), ("insert", -1000), ("rank", 0)], 2, 1),
        ([("insert", 5), ("insert", 5), ("insert", 5), ("insert", 5), ("kth",)], 2, 2),
        ([("insert", 3), ("insert", 1), ("insert", 2), ("rank", 2)], 3, 1),
        ([("insert", 9), ("insert", 8), ("insert", 7), ("kth",)], 3, 1),
        ([("insert", 6), ("insert", 6), ("insert", 6), ("insert", 6), ("insert", 6), ("rank", 6)], 4, 4),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        window_size = 10000
        k = rng.randint(1, window_size)
        operations = []
        for _ in range(120000):
            operations.append(("insert", rng.randint(1, 1000)))
        for _ in range(50000):
            operations.append(("rank", rng.randint(1, 1000)))
        for _ in range(30000):
            operations.append(("kth",))
        cases.append((operations, window_size, k))
    return cases
