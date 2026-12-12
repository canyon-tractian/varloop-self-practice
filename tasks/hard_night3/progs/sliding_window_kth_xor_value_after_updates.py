import random

SPEC = '''
sliding_window_kth_xor_value_after_updates(arr, window_size, key, k, operations)

We maintain a multiset called the window. Initially the window contains the first window_size elements of arr; if arr has fewer than window_size elements, it contains all of arr.

Operations are tuples:
- ('add', v): insert nonnegative integer v into the window.
- ('remove', v): remove one occurrence of v from the window. If v is absent, this is a no-op.

For an element x in the window, its xor value is x ^ key. The kth smallest xor value of the current window is the kth smallest element of the multiset {x ^ key for x in window}, using 1-based indexing.

Return a list with one answer per operation, in the same order. Each answer is an integer, or None if the window is empty or k is larger than the current window size.

Limits: len(arr) <= 120000, window_size <= 60000, len(operations) <= 60000, all values and key are in [0, 2^20 - 1], and k is a positive integer. The solution must handle the largest sizes in about a second.

Worked example:
arr = [1, 2, 3, 4]
window_size = 2
key = 1
k = 2
operations = [('add', 5), ('remove', 1)]

Initial window: [1, 2]. After ('add', 5): [1, 2, 5]; xor values are [0, 3, 4]; second smallest is 3. After ('remove', 1): [2, 5]; xor values are [3, 4]; second smallest is 4. Return [3, 4].
'''

ENTRY = "sliding_window_kth_xor_value_after_updates"


def brute(arr, window_size, key, k, operations):
    window = list(arr[:window_size]) if window_size > 0 else []
    answers = []
    for op in operations:
        kind = op[0]
        value = op[1]
        if kind == 'add':
            window.append(value)
        elif kind == 'remove':
            if value in window:
                window.remove(value)
        else:
            raise ValueError('unknown operation')
        if not window or k > len(window):
            answers.append(None)
        else:
            values = sorted(x ^ key for x in window)
            answers.append(values[k - 1])
    return answers


def gen_small(rng):
    return [
        ([], 0, 0, 1, [('add', 7)]),
        ([5], 1, 0, 1, [('remove', 5)]),
        ([1], 1, 0, 2, [('add', 2)]),
        ([1, 2, 3], 2, 0, 1, [('add', 4), ('remove', 1)]),
        ([1, 1, 2], 3, 0, 2, [('add', 1)]),
        ([3, 5], 2, 0, 1, [('add', 9)]),
        ([1], 1, 0, 3, [('add', 2)]),
        ([1], 1, 0, 1, [('remove', 9)]),
        ([1, 1], 2, 0, 1, [('remove', 1), ('remove', 1)]),
        ([1, 2], 2, 3, 1, [('add', 4)]),
        ([7], 1, 5, 1, [('add', 8)]),
        ([9], 1, 0, 1, [('remove', 9)]),
        (list(range(10)), 5, 7, 3, [('add', 100), ('remove', 0), ('add', 200)]),
        ([0, 0, 0], 3, 0, 2, [('add', 0)]),
        ([2, 4, 6], 3, 1, 2, [('remove', 2), ('add', 8)]),
        ([1, 2, 4, 8], 4, 15, 1, [('remove', 8)]),
        ([10, 20, 30], 3, 5, 3, [('add', 40), ('remove', 10)]),
        ([1, 3, 5, 7], 2, 2, 2, [('add', 9)]),
        ([4, 4, 4, 4], 4, 0, 4, [('remove', 4), ('remove', 4)]),
        ([1, 2], 2, 0, 2, [('remove', 2)]),
        ([8, 9], 2, 7, 2, [('add', 1), ('remove', 8)]),
        ([6], 1, 6, 1, [('add', 6)]),
        ([2, 2, 3], 3, 3, 2, [('remove', 2), ('add', 2)]),
        ([5, 6, 7, 8], 4, 9, 2, [('add', 5), ('remove', 6)]),
        ([1, 1, 1, 2], 4, 0, 3, [('add', 2)]),
        ([3, 1, 4, 1, 5], 5, 2, 3, [('remove', 1), ('add', 9)]),
        ([2, 3, 5, 7, 11], 5, 10, 4, [('remove', 5)]),
        ([0], 1, 0, 1, [('add', 0), ('remove', 0)]),
        ([7, 7, 8], 3, 7, 2, [('add', 7)]),
        ([1, 2, 3, 4, 5], 5, 0, 5, [('remove', 1), ('remove', 2), ('remove', 3), ('remove', 4), ('remove', 5)]),
    ]


def gen_large(rng):
    result = []
    limit = 1 << 20
    for _ in range(3):
        n = 120000
        w = 60000
        arr = [rng.randrange(limit) for _ in range(n)]
        key = rng.randrange(limit)
        k = rng.randint(1, w)
        current = list(arr[:w])
        operations = []
        for _ in range(60000):
            if current and rng.random() < 0.5:
                idx = rng.randrange(len(current))
                value = current.pop(idx)
                operations.append(('remove', value))
            else:
                value = rng.randrange(limit)
                current.append(value)
                operations.append(('add', value))
        result.append((arr, w, key, k, operations))
    return result
