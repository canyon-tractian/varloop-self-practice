SPEC = '''
implicit_treap_range_modify_rotate(a, ops) -> list[int]

You are given a sequence a of n integers and a list ops of operations. Apply the operations in order to the sequence and return the final sequence as a list of integers.

Indices are 0-based and inclusive.

Operations:
- ("add", l, r, delta): add delta to every element a[i] with l <= i <= r.
- ("rotate", l, r, k): rotate the subarray a[l:r+1] to the right by k positions. The effective rotation is k mod (r - l + 1). A right rotation by k moves the last k elements of the subarray to its front.

All operation arguments satisfy 0 <= l <= r < n. k is nonnegative.

Limits:
- 0 <= n <= 200000
- 0 <= len(ops) <= 200000
- -1000000000 <= a[i], delta <= 1000000000
- 0 <= k <= 1000000000
- The solution must handle the largest sizes in about one second.

Worked example:
a = [1, 2, 3, 4, 5]
ops = [("add", 1, 3, 10), ("rotate", 0, 4, 2)]
After the add: [1, 12, 13, 14, 5]
After rotating the whole array right by 2: [14, 5, 1, 12, 13]
Return [14, 5, 1, 12, 13]
'''

ENTRY = "implicit_treap_range_modify_rotate"

def brute(a, ops):
    arr = list(a)
    for op in ops:
        kind = op[0]
        if kind == "add":
            _, l, r, delta = op
            for i in range(l, r + 1):
                arr[i] += delta
        elif kind == "rotate":
            _, l, r, k = op
            length = r - l + 1
            k %= length
            if k:
                seg = arr[l:r + 1]
                arr[l:r + 1] = seg[length - k:] + seg[:length - k]
        else:
            raise ValueError("unknown op")
    return arr

def gen_small(rng):
    cases = [
        ([], []),
        ([5], []),
        ([1, 2, 3], []),
        ([1, 2, 3], [("add", 0, 2, 7)]),
        ([1, 2, 3], [("rotate", 0, 2, 1)]),
        ([1, 2, 3], [("rotate", 0, 2, 3)]),
        ([1, 2, 3], [("rotate", 0, 2, 4)]),
        ([-5, 0, 5], [("add", 0, 2, -10)]),
        ([1000000000, -1000000000], [("add", 0, 1, 1000000000)]),
        ([7, 7, 7], [("rotate", 0, 2, 2)]),
        ([1, 2, 3, 4], [("rotate", 1, 2, 1)]),
        ([1, 2, 3, 4], [("add", 1, 2, 100), ("rotate", 0, 3, 1)]),
        ([9], [("rotate", 0, 0, 123)]),
        ([2, 4, 6], [("add", 0, 0, -2), ("add", 2, 2, 2)]),
        ([1, 2, 3, 4, 5], [("rotate", 1, 3, 2)]),
    ]
    while len(cases) < 28:
        n = rng.randint(0, 6)
        a = [rng.randint(-20, 20) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 5)):
            if n == 0:
                break
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if rng.random() < 0.5:
                ops.append(("add", l, r, rng.randint(-20, 20)))
            else:
                ops.append(("rotate", l, r, rng.randint(0, 10)))
        cases.append((a, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(-1000000000, 1000000000) for _ in range(n)]
        ops = []
        for _ in range(200000):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            if rng.random() < 0.6:
                ops.append(("add", l, r, rng.randint(-1000000000, 1000000000)))
            else:
                ops.append(("rotate", l, r, rng.randint(0, 1000000000)))
        cases.append((a, ops))
    return cases
