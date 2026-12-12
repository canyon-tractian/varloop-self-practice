SPEC = '''
persistence_binary_search_fenwick_range_kth(n, a, ops)

You are given an integer array a of length n and a list ops of offline operations.
Return a list containing the answer to every kth operation, in the order the kth operations appear.

Operation format:
- ["add", l, r, delta]: add delta to every element a[i] with l <= i <= r.
- ["kth", l, r, k]: after all previous operations, find the kth smallest value in a[l..r], where k is 1-based.

All indices are 0-based. l <= r always holds. For a kth operation, 1 <= k <= r - l + 1.
Initial values are integers from 0 to 999. Delta values are integers from -50 to 50.
After updates, values may be negative.

Input size limits:
- 0 <= n <= 6000
- 0 <= len(ops) <= 60000
- initial values are integers from 0 to 999
- delta values are integers from -50 to 50
- k is always valid for its range

The solution must handle the largest sizes in about a second.

Worked example:
n = 5
a = [3, 1, 2, 1, 4]
ops = [
    ["add", 0, 2, 10],
    ["kth", 0, 4, 2],
    ["add", 2, 4, -1],
    ["kth", 0, 4, 3]
]

After the first add, a = [13, 11, 12, 1, 4].
The second smallest value in a[0..4] is 4.
After the second add, a = [13, 11, 11, 0, 3].
The third smallest value in a[0..4] is 11.

Return [4, 11].
'''

ENTRY = "persistence_binary_search_fenwick_range_kth"


def brute(n, a, ops):
    arr = list(a)
    out = []
    for op in ops:
        if op[0] == "add":
            _, l, r, delta = op
            for i in range(l, r + 1):
                arr[i] += delta
        elif op[0] == "kth":
            _, l, r, k = op
            vals = sorted(arr[l:r + 1])
            out.append(vals[k - 1])
        else:
            raise ValueError("unknown operation")
    return out


def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [5], [["kth", 0, 0, 1]]),
        (3, [2, 2, 2], [["kth", 0, 2, 2]]),
        (4, [10, 0, 10, 0], [["add", 0, 3, -5], ["kth", 0, 3, 1]]),
        (2, [1, 2], [["add", 0, 1, 100], ["kth", 0, 1, 2]]),
        (5, [3, 1, 2, 1, 4], [["add", 0, 2, 10], ["kth", 0, 4, 2], ["add", 2, 4, -1], ["kth", 0, 4, 3]]),
        (3, [7, 7, 7], [["add", 0, 2, -10], ["kth", 0, 2, 3]]),
        (4, [1, 2, 3, 4], [["kth", 0, 3, 4]]),
        (4, [1, 2, 3, 4], [["kth", 0, 3, 1]]),
        (2, [5, 5], [["add", 0, 0, 1], ["kth", 0, 1, 1]]),
        (2, [5, 5], [["add", 0, 0, 1], ["kth", 0, 1, 2]]),
        (6, [9, 8, 7, 6, 5, 4], [["add", 1, 4, 100], ["kth", 0, 5, 3]]),
        (5, [0, 0, 0, 0, 0], [["add", 0, 4, 7], ["kth", 0, 4, 5]]),
        (4, [-3, 4, -3, 4], [["kth", 0, 3, 2]]),
        (4, [-3, 4, -3, 4], [["add", 0, 3, 10], ["kth", 0, 3, 1]]),
        (3, [1, 2, 3], [["add", 0, 1, -10], ["kth", 0, 2, 1]]),
        (3, [1, 2, 3], [["add", 1, 2, 10], ["kth", 0, 2, 3]]),
        (2, [8, 8], [["add", 0, 1, -100], ["kth", 0, 1, 1]]),
        (5, [5, 4, 3, 2, 1], [["kth", 1, 3, 2]]),
        (5, [5, 4, 3, 2, 1], [["add", 0, 4, 10], ["kth", 0, 4, 3]]),
    ]
    for _ in range(30):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 4) for _ in range(n)]
        ops = []
        if n > 0:
            for _ in range(rng.randint(0, 10)):
                if rng.random() < 0.45:
                    l = rng.randint(0, n - 1)
                    r = rng.randint(l, n - 1)
                    delta = rng.randint(-2, 2)
                    ops.append(["add", l, r, delta])
                else:
                    l = rng.randint(0, n - 1)
                    r = rng.randint(l, n - 1)
                    k = rng.randint(1, r - l + 1)
                    ops.append(["kth", l, r, k])
        cases.append((n, a, ops))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 6000
        a = [rng.randint(0, 999) for _ in range(n)]
        ops = []
        for _ in range(60000):
            if rng.random() < 0.35:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                delta = rng.randint(-50, 50)
                ops.append(["add", l, r, delta])
            else:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                k = rng.randint(1, r - l + 1)
                ops.append(["kth", l, r, k])
        cases.append((n, a, ops))
    return cases
