SPEC = '''
range_chmin_leveled_count(a, ops)

Maintain an array under range-chmin updates and answer threshold-count queries.

Arguments:
- a: list of n integers, 0 <= n <= 50000. Every value is an integer in [0, 100].
- ops: list of q operations, 0 <= q <= 50000. Each operation is a list/tuple:
  - [1, l, r, v]: for every index i with l <= i <= r (0-based inclusive), set a[i] = min(a[i], v).
  - [2, t]: ask how many current a[i] are <= t. t is an integer in [-1, 101].

Return:
- a list of integers, one answer for each [2, t] operation, in the order they appear.

Rules:
- Updates are applied to the current array, not to the original array.
- A query sees all updates before it in ops.
- Values and thresholds are integers.
- The solution must handle n = q = 50000 in about one second.

Worked example:
a = [5, 1, 4]
ops = [[1, 0, 2, 2], [2, 2], [2, 1]]
After the update, a = [2, 1, 2].
range_chmin_leveled_count(a, ops) == [3, 1]
'''

ENTRY = "range_chmin_leveled_count"

def brute(a, ops):
    arr = list(a)
    ans = []
    for op in ops:
        if op[0] == 1:
            _, l, r, v = op
            for i in range(l, r + 1):
                if arr[i] > v:
                    arr[i] = v
        elif op[0] == 2:
            t = op[1]
            ans.append(sum(1 for x in arr if x <= t))
        else:
            raise ValueError("unknown op")
    return ans

def gen_small(rng):
    cases = [
        ([], []),
        ([], [[2, 5]]),
        ([5], []),
        ([5], [[2, 5], [2, 4]]),
        ([3, 3, 3], [[2, 3], [2, 2]]),
        ([5, 1, 4], [[1, 0, 2, 2], [2, 2], [2, 1]]),
        ([1, 2], [[1, 0, 1, 10], [2, 2]]),
        ([9, 8, 7], [[1, 0, 2, 5], [2, 5], [2, 6]]),
        ([1], [[2, -1]]),
        ([1, 2], [[2, 100]]),
        ([10, 20, 30], [[1, 1, 2, 15], [2, 15], [2, 20]]),
        ([7], [[1, 0, 0, 3], [2, 3]]),
        ([2, 2, 5], [[2, 2], [2, 2], [2, 4]]),
        ([4, 4], [[1, 0, 1, 4], [2, 4]]),
        ([8, 9], [[1, 0, 1, 1], [2, 1], [2, 8]]),
        ([6], [[1, 0, 0, 6], [2, 6]]),
        ([2, 7, 3], [[1, 0, 1, 5], [2, 5], [2, 6]]),
        ([1, 2, 3, 4], [[1, 1, 2, 2], [2, 2], [2, 3]]),
        ([5, 5], [[1, 0, 1, 0], [2, 0], [2, 5]]),
        ([3], [[2, 3], [1, 0, 0, 2], [2, 2]]),
        ([9, 1], [[1, 0, 0, 1], [2, 1]]),
        ([2, 2, 2], [[1, 0, 2, 1], [2, 1], [2, 2]]),
        ([1, 1], [[1, 0, 1, 1], [2, 1]]),
        ([4, 3, 2, 1], [[1, 0, 3, 2], [2, 2], [2, 1]]),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 5) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 6)):
            if n > 0 and rng.random() < 0.55:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                v = rng.randint(0, 5)
                ops.append([1, l, r, v])
            else:
                t = rng.randint(-1, 6)
                ops.append([2, t])
        cases.append((a, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 50000
        q = 50000
        a = [rng.randint(0, 100) for _ in range(n)]
        ops = []
        for _ in range(q):
            if rng.random() < 0.6:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                v = rng.randint(0, 100)
                ops.append([1, l, r, v])
            else:
                t = rng.randint(-1, 101)
                ops.append([2, t])
        cases.append((a, ops))
    return cases
