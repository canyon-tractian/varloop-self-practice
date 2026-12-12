import random
from collections import deque

SPEC = '''
minimum_swaps_to_preserve_subarray_order_v2(a, desired, intervals, allowed)

Given a sequence `a` of integer labels, a desired cyclic order `desired` (a permutation of the labels), a list of inclusive 0-based marked subarrays `intervals`, and a list of allowed adjacent swaps `allowed`, find the minimum number of allowed adjacent swaps that makes every marked subarray nondecreasing by the desired order.

Definitions:
- `desired` lists labels in desired order. The rank of a label is its position in `desired`.
- A subarray `a[l:r+1]` is good when its ranks are nondecreasing: rank(a[l]) <= rank(a[l+1]) <= ... <= rank(a[r]).
- `allowed` contains adjacent position pairs `(i, i+1)` that may be swapped. Only those adjacent swaps may be performed.
- The goal is that every interval in `intervals` is good.
- Return the minimum number of allowed swaps, or -1 if no sequence reachable by allowed swaps can make all intervals good.

Input limits:
- 0 <= len(a) <= 3000.
- Labels are integers from 0 to 999.
- len(desired) <= 1000 and desired is a permutation of the used labels.
- len(intervals) <= 500; each interval satisfies 0 <= l <= r < len(a).
- len(allowed) <= len(a) - 1; each pair is `(i, i+1)` with 0 <= i < len(a) - 1.
- A solution must handle the largest inputs in about one second.

Example:
minimum_swaps_to_preserve_subarray_order_v2([2, 0, 1], [0, 1, 2], [[0, 2]], [(0, 1), (1, 2)])
returns 2.
'''

ENTRY = "minimum_swaps_to_preserve_subarray_order_v2"

def brute(a, desired, intervals, allowed):
    n = len(a)
    if n <= 1 or not intervals:
        return 0
    rank = {label: i for i, label in enumerate(desired)}
    allowed_set = set()
    for pair in allowed:
        i, j = pair
        if j == i + 1:
            allowed_set.add(i)

    def good(state):
        for l, r in intervals:
            prev = rank[state[l]]
            for k in range(l + 1, r + 1):
                cur = rank[state[k]]
                if cur < prev:
                    return False
                prev = cur
        return True

    start = tuple(a)
    if good(start):
        return 0
    seen = {start}
    q = deque([(start, 0)])
    while q:
        state, cost = q.popleft()
        for i in list(allowed_set):
            if i + 1 >= n:
                continue
            lst = list(state)
            lst[i], lst[i + 1] = lst[i + 1], lst[i]
            nxt = tuple(lst)
            if nxt in seen:
                continue
            seen.add(nxt)
            if good(nxt):
                return cost + 1
            q.append((nxt, cost + 1))
    return -1

def gen_small(rng):
    cases = [
        ([], [], [], []),
        ([5], [5], [[0, 0]], []),
        ([1, 1, 0], [0, 1], [[0, 2]], [(0, 1), (1, 2)]),
        ([2, 2, 2], [2, 0, 1], [[0, 2]], [(0, 1), (1, 2)]),
        ([0, 1, 2], [0, 1, 2], [[0, 2]], [(0, 1), (1, 2)]),
        ([2, 1, 0], [0, 1, 2], [[0, 2]], [(0, 1)]),
    ]
    for _ in range(30):
        k = rng.randint(2, 4)
        desired = list(range(k))
        rng.shuffle(desired)
        n = rng.randint(0, 5)
        a = [rng.randrange(k) for _ in range(n)]
        intervals = []
        if n:
            for _ in range(rng.randint(0, 3)):
                l = rng.randrange(n)
                r = rng.randint(l, n - 1)
                intervals.append([l, r])
        allowed = [(i, i + 1) for i in range(n - 1) if rng.random() < 0.6]
        cases.append((a, desired, intervals, allowed))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2500
        k = 800
        desired = list(range(k))
        rng.shuffle(desired)
        a = [rng.randrange(k) for _ in range(n)]
        intervals = []
        for _ in range(250):
            l = rng.randrange(n)
            r = rng.randint(l, n - 1)
            intervals.append([l, r])
        allowed = [(i, i + 1) for i in range(n - 1)]
        cases.append((a, desired, intervals, allowed))
    return cases
