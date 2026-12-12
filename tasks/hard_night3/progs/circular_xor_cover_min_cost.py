import itertools

SPEC = '''
circular_xor_cover_min_cost(arr, w)

You are given a circular binary array `arr` of length `n`, where every element is either 0 or 1.
A circular window of length `w` starts at index `i` and contains the elements
`arr[i], arr[i+1], ..., arr[i+w-1]`, indices taken modulo `n`.

You may remove vertices from the array. Removing a vertex sets its value to 0 and it no longer contributes to any window.
After removals, every circular window of length `w` must have xor 0.

Return the minimum number of vertices that must be removed.

Rules:
- `arr` is a list of 0 and 1.
- `w` is an integer with `1 <= w <= n` for nonempty `arr`.
- For empty `arr`, return 0.
- Windows are circular, so indices wrap around the end of the array.
- The xor of a window is the bitwise xor of its element values.
- Return a single integer.

Input size limits:
- `n` may be as large as 200000.
- `w` may be as large as `n`.
- The solution must handle the largest allowed inputs in about one second.

Worked example:
`circular_xor_cover_min_cost([1, 1, 1, 0], 4)` returns `1`.
The whole circular array is one window. Three ones have xor 1, so at least one one must be removed. Removing one of the three ones leaves two ones, whose xor is 0.
'''

ENTRY = "circular_xor_cover_min_cost"

def brute(arr, w):
    n = len(arr)
    if n == 0:
        return 0
    if w < 1 or w > n:
        raise ValueError("w must satisfy 1 <= w <= len(arr)")

    for size in range(0, n + 1):
        for removed in itertools.combinations(range(n), size):
            y = list(arr)
            for i in removed:
                y[i] = 0
            ok = True
            for start in range(n):
                x = 0
                for j in range(w):
                    x ^= y[(start + j) % n]
                if x != 0:
                    ok = False
                    break
            if ok:
                return size
    return n

def gen_small(rng):
    fixed = [
        ([], 1),
        ([0], 1),
        ([1], 1),
        ([0, 0], 1),
        ([1, 1], 1),
        ([1, 0], 1),
        ([0, 1], 1),
        ([1, 1], 2),
        ([1, 0], 2),
        ([0, 1], 2),
        ([1, 1, 1], 3),
        ([1, 0, 1], 3),
        ([1, 1, 0], 3),
        ([0, 1, 1], 3),
        ([1, 0, 0], 2),
        ([0, 1, 0], 2),
        ([1, 1, 0, 0], 2),
        ([1, 0, 1, 0], 2),
        ([1, 1, 1, 1], 4),
        ([1, 0, 1, 0, 1, 0], 3),
        ([0, 0, 0, 0, 0], 5),
        ([1, 1, 1, 1, 1], 5),
        ([1, 0, 1, 0, 1], 4),
        ([1, 1, 0, 1, 0], 3),
    ]
    cases = list(fixed)
    for _ in range(12):
        n = rng.randint(0, 6)
        if n == 0:
            w = 1
        else:
            w = rng.randint(1, n)
        arr = [rng.randint(0, 1) for _ in range(n)]
        cases.append((arr, w))
    return cases

def gen_large(rng):
    n = 200000
    cases = []

    arr = [rng.randint(0, 1) for _ in range(n)]
    cases.append((arr, 1))

    arr = [rng.randint(0, 1) for _ in range(n)]
    cases.append((arr, n))

    arr = [rng.randint(0, 1) for _ in range(n)]
    w = rng.randint(2, n - 1)
    cases.append((arr, w))

    return cases
