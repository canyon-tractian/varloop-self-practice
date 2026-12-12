SPEC = '''
minimum_xor_partition_under_cut_costs(a, cut_costs, max_odd_blocks)

Partition the sequence a into one or more consecutive nonempty blocks. For each block, compute the XOR of its elements. The cost of a partition is:

  sum of block XORs + sum of cut_costs at every cut position

cut_costs has length len(a) - 1; cut_costs[i] is the cost of cutting between a[i] and a[i + 1].

Additional parity constraint: the number of blocks whose XOR is odd must be at most max_odd_blocks.

Return the minimum possible cost, or -1 if no partition satisfies the parity constraint.

Input limits:
- 0 <= len(a) <= 3000
- 0 <= a[i] < 2^64
- 0 <= cut_costs[i] < 2^64
- 0 <= max_odd_blocks <= 2
- The solution must handle the largest sizes in about one second.

Worked example:
minimum_xor_partition_under_cut_costs([1, 2, 4], [10, 20], 1) == 7
'''

ENTRY = "minimum_xor_partition_under_cut_costs"

def brute(a, cut_costs, max_odd_blocks):
    n = len(a)

    def block_xor_parity(start, end):
        x = 0
        odd = 0
        for v in a[start:end]:
            x ^= v
            odd ^= (v & 1)
        return x, odd

    best = None

    def rec(start, cost, odd_blocks):
        nonlocal best
        if odd_blocks > max_odd_blocks:
            return
        if start == n:
            if best is None or cost < best:
                best = cost
            return
        for end in range(start + 1, n + 1):
            x, odd = block_xor_parity(start, end)
            cut = 0 if start == 0 else cut_costs[start - 1]
            rec(end, cost + x + cut, odd_blocks + odd)

    rec(0, 0, 0)
    return -1 if best is None else best

def gen_small(rng):
    tuples = [
        ([], [], 0),
        ([], [], 2),
        ([0], [], 0),
        ([1], [], 0),
        ([1], [], 1),
        ([2], [], 0),
        ([3], [], 0),
        ([3], [], 1),
        ([1, 1], [4], 0),
        ([1, 1], [4], 1),
        ([1, 2, 4], [10, 20], 1),
        ([1, 2, 3], [5, 7], 1),
        ([255, 255, 255], [0, 0], 2),
        ([7, 8, 9, 10], [1, 2, 3], 2),
        ([5, 5, 5, 5], [9, 9, 9], 0),
        ([1, 2, 3, 4], [0, 0, 0], 1),
        ([2, 4, 6, 8], [3, 3, 3], 0),
        ([1, 3, 5, 7], [2, 2, 2], 2),
        ([9, 8, 7, 6, 5], [4, 4, 4, 4], 1),
        ([0, 0, 0, 0, 0, 0], [1, 1, 1, 1, 1], 0),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 6)
        a = [rng.randint(0, 7) for _ in range(n)]
        cut_costs = [rng.randint(0, 20) for _ in range(n - 1)]
        k = rng.randint(0, 2)
        tuples.append((a, cut_costs, k))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 3000
        a = [rng.randint(0, 255) for _ in range(n)]
        cut_costs = [rng.randint(0, 1000) for _ in range(n - 1)]
        k = 2
        tuples.append((a, cut_costs, k))
    return tuples
