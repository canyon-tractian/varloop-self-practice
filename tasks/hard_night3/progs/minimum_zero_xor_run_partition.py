SPEC = '''
minimum_zero_xor_run_partition(a, min_len, max_len)

Partition the nonnegative integer list `a` into consecutive nonempty runs.
Every run must have length between `min_len` and `max_len`, inclusive.
A run is xor-zero when the bitwise XOR of its elements is 0.
All runs in the partition must be xor-zero.

Minimize the number of runs. Among partitions with that minimum number of runs,
minimize the total run cost. The cost of a run is the maximum element in that
run; the total run cost is the sum of the run costs.

Return a tuple `(num_runs, total_cost)`, or `None` if no such partition exists.

Limits: `0 <= len(a) <= 2000`, `1 <= min_len <= max_len <= 8`, and each element is a nonnegative integer less than `2**31`.
A good solution must handle the largest inputs in about one second.

Worked example:
`minimum_zero_xor_run_partition([1, 1, 2, 2], 2, 2)`
returns `(2, 3)`:
- run `[1, 1]` has XOR 0 and cost 1;
- run `[2, 2]` has XOR 0 and cost 2;
- total cost is `1 + 2 = 3`.
'''

ENTRY = "minimum_zero_xor_run_partition"

def brute(a, min_len, max_len):
    n = len(a)
    best = None

    def rec(i, count, cost):
        nonlocal best
        if i == n:
            cand = (count, cost)
            if best is None or cand < best:
                best = cand
            return
        for length in range(min_len, min(max_len, n - i) + 1):
            block = a[i:i + length]
            x = 0
            m = block[0]
            for v in block:
                x ^= v
                if v > m:
                    m = v
            if x == 0:
                rec(i + length, count + 1, cost + m)

    rec(0, 0, 0)
    return best

def gen_small(rng):
    return [
        ([], 1, 2),
        ([5], 1, 1),
        ([1, 1], 1, 2),
        ([1, 1, 2, 2], 2, 2),
        ([0, 0, 0, 0], 1, 2),
        ([3, 3, 4, 4], 2, 2),
        ([1, 2, 3], 3, 3),
        ([1, 2, 3, 4], 2, 2),
        ([5, 5, 6, 6, 7, 7], 2, 2),
        ([1, 1, 1, 1], 2, 2),
        ([2, 2, 3, 3], 1, 2),
        ([1, 2, 3, 4, 5, 6], 2, 3),
        ([7, 7, 7, 7], 1, 4),
        ([1, 2, 3, 4, 5, 6, 7, 8], 4, 4),
        ([9, 9, 8, 8], 2, 2),
        ([0], 1, 1),
        ([0, 0], 1, 2),
        ([1, 1, 1, 1, 1, 1], 3, 3),
        ([4, 4, 4, 4, 4, 4], 3, 3),
        ([1, 1, 2, 2, 3, 3], 2, 2),
        ([5, 5, 5, 5], 2, 4),
        ([2, 3, 1, 0], 2, 2),
        ([6, 6, 6, 6, 6, 6], 2, 3),
        ([10, 10, 20, 20], 2, 2),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5, 5),
        ([8, 8, 9, 9, 10, 10], 2, 3),
        ([3, 3, 3, 3, 3, 3, 3, 3], 4, 4),
        ([2, 2, 5, 5, 7, 7, 9, 9], 2, 2),
        ([1, 1, 1, 1, 2, 2], 2, 3),
        ([0, 1, 1, 0], 2, 2),
    ]

def gen_large(rng):
    return [
        ([1] * 2000, 2, 2),
        ([2] * 2000, 4, 4),
        ([1, 1] * 1000, 2, 4),
    ]
