SPEC = '''
minimum_cost_k_subsegment_xor_zero_extend(a, k, switch)

Given a list `a` of `n` nonnegative integers, an integer `k`, and a list `switch` of length `k - 1` nonnegative integers, partition `a` into exactly `k` nonempty consecutive subsegments.

Let `x_i` be the bitwise XOR of the elements in subsegment `i`, for `i = 1..k`.

Cost rules:
- Subsegment `i` costs `0` if `x_i == 0`, otherwise `1`.
- For each boundary between subsegment `i` and subsegment `i + 1`, for `i = 1..k - 1`, the boundary costs `switch[i - 1]` if `x_i != x_{i + 1}`, otherwise `0`.
- Return the minimum possible total cost over all valid partitions.

Constraints:
- `1 <= n <= 1200`
- `1 <= k <= min(40, n)`
- `0 <= a[i] < 2^30`
- `0 <= switch[i] < 10^9`
- The solution must handle `n = 1200`, `k = 40` in about one second.

Worked example:
`minimum_cost_k_subsegment_xor_zero_extend([1, 2, 3, 4], 2, [5])` returns `6`.
One optimal partition is `[1, 2, 3]` and `[4]`: the first subsegment has XOR `0`, the second has XOR `4`, the boundary costs `5`, and the total cost is `0 + 1 + 5 = 6`.
'''

ENTRY = "minimum_cost_k_subsegment_xor_zero_extend"

def brute(a, k, switch):
    n = len(a)
    if k < 1 or k > n or len(switch) != k - 1:
        raise ValueError("invalid arguments")

    best = None

    def rec(start, remaining, prev_xor, prev_exists, cost):
        nonlocal best
        if remaining == 0:
            if best is None or cost < best:
                best = cost
            return

        for end in range(start + 1, n - remaining + 2):
            x = 0
            for v in a[start:end]:
                x ^= v

            seg_cost = 0 if x == 0 else 1
            new_cost = cost + seg_cost

            if prev_exists:
                boundary_index = k - remaining - 1
                if x != prev_xor:
                    new_cost += switch[boundary_index]

            rec(end, remaining - 1, x, True, new_cost)

    rec(0, k, 0, False, 0)
    return best

def gen_small(rng):
    tuples = [
        ([7], 1, []),
        ([1, 2], 1, []),
        ([1, 2], 2, [3]),
        ([0, 0], 2, [9]),
        ([1, 1], 2, [4]),
        ([1, 2, 3], 2, [5]),
        ([1, 2, 3, 4], 2, [5]),
        ([5, 5, 5], 2, [7]),
        ([0, 1, 0, 1], 2, [2]),
        ([9, 9, 9, 9], 4, [1, 2, 3]),
        ([3, 4, 5, 6, 7], 5, [1, 1, 1, 1]),
        ([2, 3, 4, 5, 6, 7], 3, [8, 9]),
        ([1, 2, 3, 4, 5], 3, [0, 0]),
        ([10, 20, 30], 2, [100]),
        ([1, 1, 1, 1, 1, 1], 3, [2, 2]),
        ([7, 7, 7, 7, 7], 2, [0]),
        ([0, 0, 0, 0, 0, 0], 3, [5, 5]),
        ([1, 1, 1, 1, 1], 2, [3]),
        ([15, 14, 13, 12], 2, [6]),
        ([8, 8, 8], 3, [1, 1]),
    ]

    while len(tuples) < 30:
        n = rng.randint(1, 6)
        k = rng.randint(1, n)
        a = [rng.randint(0, 15) for _ in range(n)]
        switch = [rng.randint(0, 5) for _ in range(k - 1)]
        tuples.append((a, k, switch))

    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 1200
        k = 40
        a = [rng.randint(0, (1 << 30) - 1) for _ in range(n)]
        switch = [rng.randint(0, 10 ** 9) for _ in range(k - 1)]
        tuples.append((a, k, switch))
    return tuples
