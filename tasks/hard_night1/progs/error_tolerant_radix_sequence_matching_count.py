SPEC = '''
error_tolerant_radix_sequence_matching_count(stream, pattern, radix, max_mismatches, max_adjacent_mismatches)

You are given a stream of n digits and a pattern of m digits, all written in base `radix`. Each digit is an integer from 0 to radix-1. A window is a consecutive block of m digits in `stream`. For a window starting at s, compare it position by position with `pattern`. For position j, compute `stream[s + j] ^ pattern[j]`. Position j is a mismatch exactly when that XOR is nonzero.

Return the number of starting positions s in [0, n - m] such that both conditions hold:
1. The number of mismatching positions in the window is at most `max_mismatches`.
2. Every maximal run of consecutive mismatching positions inside the window has length at most `max_adjacent_mismatches`.

If n < m, return 0. `pattern` is nonempty. `radix` is between 2 and 16. The largest inputs have n up to 2,000,000, m up to 200, and `max_mismatches` and `max_adjacent_mismatches` between 0 and m. The solution must handle the largest cases in about a second.

Worked example:
stream = [1, 2, 3, 4, 5, 6]
pattern = [1, 2, 9, 4, 5]
radix = 10
max_mismatches = 1
max_adjacent_mismatches = 1
Only the window starting at 0 is valid: it has one mismatch at position 2 and no mismatch run longer than 1. The window starting at 1 has five mismatches. Return 1.
'''

ENTRY = "error_tolerant_radix_sequence_matching_count"

def brute(stream, pattern, radix, max_mismatches, max_adjacent_mismatches):
    n = len(stream)
    m = len(pattern)
    if m == 0:
        return n + 1
    count = 0
    for s in range(0, n - m + 1):
        mismatches = 0
        run = 0
        max_run = 0
        for j in range(m):
            if (stream[s + j] ^ pattern[j]) != 0:
                mismatches += 1
                run += 1
                if run > max_run:
                    max_run = run
            else:
                run = 0
        if mismatches <= max_mismatches and max_run <= max_adjacent_mismatches:
            count += 1
    return count

def gen_small(rng):
    cases = [
        ([], [1], 2, 0, 0),
        ([5], [5], 10, 0, 0),
        ([5], [6], 10, 1, 1),
        ([5], [6], 10, 0, 0),
        ([1, 2, 3], [1, 2, 3], 4, 0, 0),
        ([1, 2, 3], [1, 9, 3], 10, 1, 1),
        ([1, 2, 3, 4], [1, 9, 9, 4], 10, 2, 1),
        ([1, 2, 3, 4], [1, 9, 9, 4], 10, 2, 2),
        ([1, 2, 3, 4], [1, 9, 2, 4], 10, 1, 0),
        ([1, 2, 3, 4], [1, 9, 2, 4], 10, 1, 1),
        ([7, 7, 7, 7], [7, 8, 7, 7], 10, 1, 0),
        ([7, 8, 7, 7], [7, 8, 7, 7], 10, 0, 0),
        ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5], 6, 5, 5),
        ([1, 2, 3, 4, 5], [9, 9, 9, 9, 9], 10, 5, 5),
        ([1, 2, 3, 4, 5], [9, 9, 9, 9, 9], 10, 5, 4),
        ([1, 2], [1, 2, 3], 10, 3, 3),
        ([1, 2, 3], [1, 2, 3], 10, 0, 0),
        ([1, 2, 3, 4, 5, 6], [1, 2, 3], 10, 1, 1),
        ([1, 2, 3, 4, 5, 6], [1, 2, 3], 10, 2, 2),
        ([0, 1, 0, 1], [0, 1, 0, 1], 2, 0, 0),
        ([0, 1, 0, 1], [1, 0, 1, 0], 2, 4, 4),
        ([0, 1, 0, 1], [1, 0, 1, 0], 2, 4, 1),
        ([3, 3, 3, 3, 3], [3, 4, 3, 3, 3], 10, 1, 1),
        ([3, 4, 3, 3, 3], [3, 4, 3, 3, 3], 10, 0, 0),
        ([5, 6, 7, 8, 9, 0], [5, 6, 7, 8, 9, 0], 10, 0, 0),
    ]
    for _ in range(12):
        radix = rng.choice([2, 3, 5, 10])
        m = rng.randint(1, 4)
        n = rng.randint(0, 6)
        stream = [rng.randint(0, radix - 1) for _ in range(n)]
        pattern = [rng.randint(0, radix - 1) for _ in range(m)]
        cases.append((stream, pattern, radix, rng.randint(0, m), rng.randint(0, m)))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        radix = rng.choice([2, 10, 16])
        m = 200
        n = 2_000_000
        stream = [rng.randint(0, radix - 1) for _ in range(n)]
        pattern = [rng.randint(0, radix - 1) for _ in range(m)]
        max_mismatches = rng.randint(0, 40)
        max_adjacent_mismatches = rng.randint(0, 5)
        cases.append((stream, pattern, radix, max_mismatches, max_adjacent_mismatches))
    return cases
