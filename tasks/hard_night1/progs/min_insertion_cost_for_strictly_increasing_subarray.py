SPEC = '''
min_insertion_cost_for_strictly_increasing_subarray(p, k)

You are given a permutation p of the integers 1..n (n = len(p)) and an integer k with 1 <= k <= n. An adjacent swap exchanges two neighboring elements. A contiguous subarray is strictly increasing if each element is greater than the element immediately before it.

Return the least number of adjacent swaps needed to transform p into a permutation q such that q contains at least one length-k contiguous subarray that is strictly increasing.

Rules:
- p is a permutation of list(range(1, n + 1)); all elements are distinct.
- k is an integer between 1 and n inclusive.
- The returned value is a nonnegative integer.
- For k = 1 the answer is always 0.
- Input size limits: 1 <= n <= 200 and 1 <= k <= n. A correct solution must handle n = 200 in about one second.

Worked example:
min_insertion_cost_for_strictly_increasing_subarray([3, 2, 1], 2) == 1
Reason: the adjacent pairs are (3, 2) and (2, 1), both decreasing. Swapping the last two elements gives [3, 1, 2], whose second pair (1, 2) is increasing, and zero swaps cannot work.
'''

ENTRY = "min_insertion_cost_for_strictly_increasing_subarray"

def brute(p, k):
    p = list(p)
    n = len(p)
    if k == 1:
        return 0

    def has_increasing_window(state):
        for i in range(0, len(state) - k + 1):
            ok = True
            for j in range(i, i + k - 1):
                if not state[j] < state[j + 1]:
                    ok = False
                    break
            if ok:
                return True
        return False

    start = tuple(p)
    if has_increasing_window(start):
        return 0

    seen = {start}
    queue = [(start, 0)]
    while queue:
        state, cost = queue.pop(0)
        for i in range(n - 1):
            lst = list(state)
            lst[i], lst[i + 1] = lst[i + 1], lst[i]
            ns = tuple(lst)
            if ns not in seen:
                seen.add(ns)
                if has_increasing_window(ns):
                    return cost + 1
                queue.append((ns, cost + 1))
    return -1

def gen_small(rng):
    cases = [
        ([1], 1),
        ([2, 1], 2),
        ([1, 2], 2),
        ([3, 2, 1], 2),
        ([3, 2, 1], 3),
        ([3, 1, 2], 3),
        ([2, 3, 1], 2),
        ([2, 1, 3], 2),
        ([1, 3, 2], 2),
        ([2, 3, 4, 1], 3),
        ([4, 3, 2, 1], 2),
        ([2, 4, 1, 3], 2),
        ([3, 4, 1, 2], 3),
        ([5, 4, 3, 2, 1], 3),
    ]
    while len(cases) < 30:
        n = rng.randint(2, 6)
        p = list(range(1, n + 1))
        rng.shuffle(p)
        k = rng.randint(1, n)
        cases.append((p, k))
    return cases

def gen_large(rng):
    cases = []
    for k in (100, 125, 150):
        n = 200
        p = list(range(1, n + 1))
        rng.shuffle(p)
        cases.append((p, k))
    return cases
