import random

SPEC = '''
nontransitive_assignment_xor_cost(items, slots, capacities)

Assign every item to exactly one slot, respecting slot capacities, and minimize the total cost.

Inputs:
- items: list of n nonnegative integers, each < 2^20.
- slots: list of m nonnegative integers, each < 2^20.
- capacities: list of m nonnegative integers. sum(capacities) >= n.

Cost between item i and slot j:
- d = items[i] ^ slots[j]
- popcount(d) = number of 1 bits in d
- cost(i, j) = popcount(d) + (1 if items[i] > slots[j] else 0)

Return:
- (total_cost, assignment)
- assignment is a list of length n giving, for each item in order, the index of the chosen slot.
- Among all feasible assignments with minimal total_cost, return the assignment whose slot-index tuple is lexicographically smallest.
- If n == 0, return (0, []).

Limits:
- 0 <= n, m <= 60
- 0 <= items[i], slots[j] < 2^20
- capacities[j] >= 0 and sum(capacities) >= n
- A solution must handle the largest sizes in about one second.

Worked example:
nontransitive_assignment_xor_cost([1, 2], [1, 2], [1, 1])
returns (0, [0, 1])
because item 1 to slot 0 costs popcount(1 ^ 1) + 0 = 0 and item 2 to slot 1 costs popcount(2 ^ 2) + 0 = 0.
'''

ENTRY = "nontransitive_assignment_xor_cost"


def brute(items, slots, capacities):
    n = len(items)
    m = len(slots)

    def cost(i, j):
        d = items[i] ^ slots[j]
        return d.bit_count() + (1 if items[i] > slots[j] else 0)

    assign = [None] * n
    used = [0] * m
    best = None

    def rec(i, total):
        nonlocal best
        if i == n:
            key = tuple(assign)
            value = (total, key)
            if best is None or value < best:
                best = value
            return
        for j in range(m):
            if used[j] < capacities[j]:
                used[j] += 1
                assign[i] = j
                rec(i + 1, total + cost(i, j))
                used[j] -= 1
                assign[i] = None

    rec(0, 0)
    if best is None:
        return (0, [])
    return (best[0], list(best[1]))


def gen_small(rng):
    tuples = [
        ([], [], []),
        ([], [5], [3]),
        ([7], [7], [1]),
        ([7], [8], [1]),
        ([8], [7], [1]),
        ([0], [0], [1]),
        ([2 ** 20 - 1], [2 ** 20 - 1], [1]),
        ([2 ** 20 - 1], [0], [1]),
        ([0], [2 ** 20 - 1], [1]),
        ([1, 2], [1, 2], [1, 1]),
        ([1, 2], [2, 1], [1, 1]),
        ([1, 1], [1, 1], [1, 1]),
        ([1, 2], [1], [2]),
        ([1], [1, 2], [0, 1]),
        ([3, 4, 5], [3, 4], [1, 2]),
        ([5, 5], [5, 6], [2, 0]),
        ([9], [1, 2, 3], [0, 0, 1]),
        ([2, 3], [2, 3], [2, 2]),
        ([6, 7], [6, 7], [1, 1]),
        ([10, 11], [11, 10], [1, 1]),
        ([4, 4, 4], [4], [3]),
        ([8, 9], [8, 9], [1, 1]),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 3)
        m = rng.randint(0, 3)
        if n > 0 and m == 0:
            m = 1
        if n == 0:
            m = rng.randint(0, 2)
        items = [rng.randint(0, 15) for _ in range(n)]
        slots = [rng.randint(0, 15) for _ in range(m)]
        capacities = [rng.randint(0, 2) for _ in range(m)]
        if sum(capacities) < n:
            capacities[0] += n - sum(capacities)
        tuples.append((items, slots, capacities))
    return tuples


def gen_large(rng):
    out = []
    for _ in range(3):
        n = 60
        m = 60
        items = [rng.randint(0, (1 << 20) - 1) for _ in range(n)]
        slots = [rng.randint(0, (1 << 20) - 1) for _ in range(m)]
        capacities = [1] * m
        out.append((items, slots, capacities))
    return out
