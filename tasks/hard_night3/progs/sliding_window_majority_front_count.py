import random

SPEC = '''sliding_window_majority_front_count(arr, window, f):
Given a list arr of integers, an integer window length w with 1 <= w <= len(arr) (arr may be empty), and a float f in (0, 1], consider every contiguous window arr[i:i + w] for i = 0 .. len(arr) - w.
A window is "majority-front" if there exists an integer value v such that the number of occurrences of v in that window is at least f * w. Since occurrence counts are integers, compare count >= f * w.
Return the number of majority-front windows.
Input size limits: len(arr) up to 200000, 1 <= window <= len(arr), 0 < f <= 1. The solution must handle the largest inputs in about a second.
Worked example: arr = [1, 2, 1, 2, 1], window = 3, f = 0.5. Then f * w = 1.5. The windows are [1, 2, 1], [2, 1, 2], and [1, 2, 1]; each has a value occurring 2 times, so the answer is 3.'''

ENTRY = "sliding_window_majority_front_count"

def brute(arr, window, f):
    if not arr:
        return 0
    n = len(arr)
    if window < 1 or window > n:
        return 0
    total = 0
    for i in range(0, n - window + 1):
        window_arr = arr[i:i + window]
        counts = {}
        for x in window_arr:
            counts[x] = counts.get(x, 0) + 1
        if any(count >= f * window for count in counts.values()):
            total += 1
    return total

def gen_small(rng):
    cases = [
        ([], 1, 0.5),
        ([5], 1, 1.0),
        ([5], 1, 0.5),
        ([1, 1], 2, 1.0),
        ([1, 2], 2, 0.5),
        ([1, 2], 2, 0.6),
        ([1, 1, 2], 2, 0.5),
        ([1, 2, 1], 2, 0.5),
        ([1, 2, 3], 2, 0.5),
        ([1, 2, 3], 3, 0.5),
        ([1, 1, 2, 2], 2, 0.5),
        ([1, 2, 2, 1], 2, 0.5),
        ([1, 2, 1, 2], 2, 0.5),
        ([1, 1, 1, 2], 3, 0.5),
        ([1, 2, 1, 2, 1], 3, 0.5),
        ([1, 2, 1, 2, 1], 3, 0.6),
        ([1, 2, 1, 2, 1], 3, 0.7),
        ([1, 1, 2, 2, 1, 1], 4, 0.5),
        ([1, 2, 1, 2, 1, 2], 4, 0.5),
        ([1, 2, 3, 4], 4, 0.5),
        ([1, 1, 2, 2, 3, 3], 3, 0.5),
        ([1, 1, 2, 2, 3, 3], 3, 0.6),
        ([1, 1, 2, 2, 3, 3], 3, 0.7),
        ([7, 7, 7, 7, 7], 5, 1.0),
        ([7, 8, 7, 8, 7], 5, 0.6),
        ([7, 8, 7, 8, 9], 5, 0.6),
        ([3, 3, 3, 3, 3, 3], 6, 0.5),
    ]
    for _ in range(8):
        n = rng.randint(0, 7)
        arr = [rng.randint(0, 3) for _ in range(n)]
        w = 1 if n == 0 else rng.randint(1, n)
        f = rng.choice([0.5, 0.6, 0.75, 1.0])
        cases.append((arr, w, f))
    return cases

def gen_large(rng):
    arr1 = [rng.randint(0, 1000000) for _ in range(200000)]
    arr2 = [1] * 100000 + [2] * 100000
    arr3 = [i % 3 for i in range(200000)]
    return [
        (arr1, 100000, 0.5),
        (arr2, 100000, 1.0),
        (arr3, 100000, 0.4),
    ]
