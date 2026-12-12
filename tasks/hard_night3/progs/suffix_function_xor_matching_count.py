import random

SPEC = '''
suffix_function_xor_matching_count(text, pattern, target)

Count how many starting positions i in text have text[i:i + len(pattern)] exactly equal to pattern, and whose XOR equals target.

Arguments:
- text: list of ints, 0 <= len(text) <= 200000, each value 0 <= x <= 255.
- pattern: list of ints, 0 <= len(pattern) <= 10000, each value 0 <= x <= 255.
- target: int, 0 <= target <= 255.

Return value:
- int: number of starting positions i such that text[i:i + len(pattern)] == pattern and XOR(text[i:i + len(pattern)]) == target.
- If pattern is empty, return 0.
- If len(text) < len(pattern), return 0.
- Overlapping occurrences are counted separately.

Limits:
- The largest inputs must be processed in about one second.
- Brute force is not acceptable for the largest inputs.

Worked example:
suffix_function_xor_matching_count([1, 2, 3, 1, 2, 3], [1, 2, 3], 0) == 2
because 1 ^ 2 ^ 3 == 0 and the pattern occurs at positions 0 and 3.
'''

ENTRY = "suffix_function_xor_matching_count"

def brute(text, pattern, target):
    if not pattern:
        return 0
    p_xor = 0
    for x in pattern:
        p_xor ^= x
    if target != p_xor:
        return 0
    n = len(text)
    m = len(pattern)
    count = 0
    for i in range(n - m + 1):
        ok = True
        for j in range(m):
            if text[i + j] != pattern[j]:
                ok = False
                break
        if ok:
            count += 1
    return count

def gen_small(rng):
    tuples = [
        ([], [], 0),
        ([], [1], 1),
        ([5], [], 0),
        ([5], [5], 5),
        ([5], [5], 6),
        ([1, 2, 3], [1, 2, 3], 0),
        ([1, 2, 3, 1, 2, 3], [1, 2, 3], 0),
        ([7, 7, 7], [7, 7], 0),
        ([1, 2, 1, 2], [1, 2], 3),
        ([9, 9, 9, 9], [9, 9, 9], 9),
        ([0, 0, 0], [0, 0], 0),
        ([255, 255], [255], 255),
        ([1, 2, 3, 4], [2, 3, 4], 5),
        ([1, 2, 3, 4, 5], [3, 4, 5], 2),
        ([5, 5, 5, 5, 5], [5, 5], 0),
        ([1, 2, 3, 4, 5, 6], [2, 3, 4], 5),
        ([3, 1, 4, 1, 5, 9, 2, 6], [1, 5], 4),
        ([8, 8, 8, 8, 8, 8], [8, 8, 8], 8),
    ]
    for _ in range(18):
        n = rng.randint(0, 8)
        m = rng.randint(0, 4)
        text = [rng.randint(0, 15) for _ in range(n)]
        pattern = [rng.randint(0, 15) for _ in range(m)]
        p_xor = 0
        for x in pattern:
            p_xor ^= x
        if pattern and rng.random() < 0.5:
            target = p_xor
        else:
            target = rng.randint(0, 15)
        tuples.append((text, pattern, target))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        text = [rng.randint(0, 255) for _ in range(200000)]
        pattern = [rng.randint(0, 255) for _ in range(10000)]
        p_xor = 0
        for x in pattern:
            p_xor ^= x
        tuples.append((text, pattern, p_xor))
    return tuples
