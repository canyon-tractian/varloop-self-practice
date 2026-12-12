SPEC = '''
window_boundary_xor_count(arr, w)

Given a list arr of nonnegative integers and an integer w, consider every contiguous window of length w in arr. If w is not even, w < 2, or w > len(arr), return 0. Otherwise split each valid window into a first half of length w // 2 and a second half of length w // 2. Count windows whose xor of the first half equals the xor of the second half.

Return an integer: the number of such windows.

Input size limits: 0 <= len(arr) <= 200000, 0 <= w <= len(arr), and arr[i] are nonnegative integers less than 2^31. The solution must handle the largest sizes in about a second.

Worked example:
arr = [1, 2, 3, 0]
w = 4
The only window is [1, 2, 3, 0]. The first half [1, 2] has xor 3 and the second half [3, 0] has xor 3, so the function returns 1.
'''
ENTRY = "window_boundary_xor_count"

def brute(arr, w):
    n = len(arr)
    if not isinstance(w, int) or isinstance(w, bool):
        return 0
    if w < 2 or w % 2 != 0 or w > n:
        return 0
    half = w // 2
    count = 0
    for i in range(0, n - w + 1):
        left = 0
        right = 0
        for j in range(i, i + half):
            left ^= arr[j]
        for j in range(i + half, i + w):
            right ^= arr[j]
        if left == right:
            count += 1
    return count

def gen_small(rng):
    cases = [
        ([], 2),
        ([], 0),
        ([7], 2),
        ([7], 1),
        ([1, 2], 2),
        ([5, 5], 2),
        ([1, 2, 3, 4], 4),
        ([1, 2, 3, 0], 4),
        ([1, 2, 3, 0, 9], 4),
        ([9, 9, 9, 9], 4),
        ([0, 0, 0, 0], 4),
        ([10**9, 10**9, 10**9, 10**9], 4),
        ([2**31 - 1, 2**31 - 1, 2**31 - 1, 2**31 - 1], 4),
        ([1, 2, 3, 4, 5, 6], 6),
        ([1, 2, 3, 4, 5, 6], 4),
        ([1, 2, 3, 4, 5, 6], 2),
        ([1, 2, 3, 4, 5, 6], 3),
        ([1, 2, 3, 4, 5, 6], 8),
        ([3, 1, 2, 3, 1, 2], 6),
        ([8, 4, 2, 1, 8, 4, 2, 1], 8),
        ([6, 3, 5, 6, 3, 5], 6),
        ([7, 8, 9, 10, 11, 12, 13, 14], 8),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 8)
        arr = [rng.randint(0, 50) for _ in range(n)]
        w = rng.choice([0, 1, 2, 3, 4, 6, 8, 10])
        cases.append((arr, w))
    return cases

def gen_large(rng):
    cases = []
    for w in (1000, 2000, 4000):
        n = 200000
        arr = [rng.randint(0, 10**9) for _ in range(n)]
        cases.append((arr, w))
    return cases
