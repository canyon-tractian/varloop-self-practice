SPEC = '''sliding_window_median_insert_merge_sort_trees(values, window)

Given a mutable array `values` of integers and an integer `window`, consider every contiguous window of exactly `window` elements starting at index i = 0, 1, ..., len(values) - window.

For each window:
- Sort the window.
- Define the median as the lower median: sorted_window[(window - 1) // 2].
- Define below_count as the number of elements in the window strictly less than that median.

Return a list of [median, below_count] pairs, one for each valid start index in increasing order.

Rules:
- If window < 1 or window > len(values), return [].
- If values is empty, return [].
- Return only plain Python literals: a list of lists of ints.
- values may contain negative integers.
- Input limits: 0 <= len(values) <= 60000, 1 <= window <= 1000, and -10^9 <= values[i] <= 10^9.
- The solution must handle the largest sizes in about a second.

Worked example:
values = [5, 1, 5, 2, 5]
window = 3
Windows:
[5, 1, 5] -> sorted [1, 5, 5] -> median 5 -> below_count 1
[1, 5, 2] -> sorted [1, 2, 5] -> median 2 -> below_count 1
[5, 2, 5] -> sorted [2, 5, 5] -> median 5 -> below_count 1
Return [[5, 1], [2, 1], [5, 1]]
'''

ENTRY = "sliding_window_median_insert_merge_sort_trees"

def brute(values, window):
    if window < 1 or window > len(values):
        return []
    result = []
    for start in range(0, len(values) - window + 1):
        window_values = sorted(values[start:start + window])
        median = window_values[(window - 1) // 2]
        below_count = sum(1 for x in window_values if x < median)
        result.append([median, below_count])
    return result

def gen_small(rng):
    cases = [
        ([], 1),
        ([], 0),
        ([5], 1),
        ([5], 2),
        ([1, 2, 3, 4], 2),
        ([4, 3, 2, 1], 4),
        ([7, 7, 7, 7], 4),
        ([10, -10, 10, -10, 5], 5),
        ([10**9, -10**9, 0], 3),
        ([1, 2, 3, 4, 5, 6], 6),
        ([9, 1, 9, 1, 9], 5),
        ([2, 2, 2], 3),
        ([1, 1, 2, 2, 3], 5),
        ([5, 1, 4, 1, 5, 9], 3),
        ([3, 3, 1, 1, 2], 4),
        ([8, 8, 8, 1, 1], 5),
        ([0] * 10, 10),
        (list(range(20)), 7),
        (list(range(20, 0, -1)), 5),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 10),
        ([42] * 100, 50),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], 12),
        ([-5, -1, -5, 0, 5], 5),
        ([100, 1, 100, 1, 100], 5),
        ([1, 2, 2, 2, 3, 3, 4], 7),
    ]
    for _ in range(12):
        length = rng.randint(0, 10)
        values = [rng.randint(-10, 10) for _ in range(length)]
        window = rng.randint(0, length + 1)
        cases.append((values, window))
    return cases

def gen_large(rng):
    return [
        ([rng.randint(-10**9, 10**9) for _ in range(60000)], 1000),
        ([rng.randint(-1000, 1000) for _ in range(60000)], 1000),
        ([rng.randint(-10**9, 10**9) for _ in range(60000)], 1000),
    ]
