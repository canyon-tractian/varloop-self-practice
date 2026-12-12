import random
import itertools

SPEC = '''
online_matching_xor_conflict_penalty(labels, keys, capacities, starts, ends)

Requests arrive in list order at positions 0, 1, ..., n-1. There are m slots.
Slot j has a fixed key keys[j], a capacity capacities[j], and an inclusive
available window [starts[j], ends[j]]. Request i may be assigned to slot j only
if starts[j] <= i <= ends[j]. Slot j may be assigned at most capacities[j]
requests in total. Each request is assigned to at most one slot. Assigning
request i to slot j costs labels[i] XOR keys[j]. A request that cannot be
assigned contributes 10**18 to the total penalty.

Return the minimum possible total penalty over all valid assignments.

Input limits: 0 <= n <= 1500, 0 <= m <= 8, 0 <= labels[i], keys[j] < 2**20,
0 <= capacities[j] <= n, and 0 <= starts[j] <= ends[j] < n when n > 0.
The solution must handle the largest sizes in about a second.

Worked example:
labels = [1, 2]
keys = [3, 1]
capacities = [1, 1]
starts = [0, 0]
ends = [1, 1]

Costs are: request 0 to slot 0 costs 2, request 0 to slot 1 costs 0,
request 1 to slot 0 costs 1, request 1 to slot 1 costs 3.
The minimum total is 1, achieved by assigning request 0 to slot 1 and
request 1 to slot 0.
'''

ENTRY = "online_matching_xor_conflict_penalty"


def brute(labels, keys, capacities, starts, ends):
    n = len(labels)
    m = len(keys)
    BIG = 10 ** 18
    best = None
    for choice in itertools.product(range(m + 1), repeat=n):
        used = [0] * m
        total = 0
        valid = True
        for i, j in enumerate(choice):
            if j == m:
                total += BIG
                continue
            if not (starts[j] <= i <= ends[j]):
                valid = False
                break
            used[j] += 1
            if used[j] > capacities[j]:
                valid = False
                break
            total += labels[i] ^ keys[j]
        if not valid:
            continue
        if best is None or total < best:
            best = total
    return best


def gen_small(rng):
    cases = [
        ([], [], [], [], []),
        ([], [5], [1], [0], [0]),
        ([7], [3], [1], [0], [0]),
        ([0], [0], [1], [0], [0]),
        ([5], [5], [0], [0], [0]),
        ([1, 2], [3, 1], [1, 1], [0, 0], [1, 1]),
        ([1, 2], [3, 1], [1, 0], [0, 0], [1, 1]),
        ([9, 9, 9], [1, 2, 3], [1, 1, 1], [0, 0, 0], [2, 2, 2]),
        ([1, 2, 3, 4], [1, 2], [2, 2], [0, 1], [3, 3]),
        ([0, 0, 0, 0], [0, 0, 0], [1, 1, 1], [0, 0, 0], [3, 3, 3]),
        ([15, 10, 7], [15, 10, 7], [1, 1, 1], [0, 0, 0], [2, 2, 2]),
        ([3, 1, 4, 1, 5], [2, 4], [2, 2], [0, 2], [4, 4]),
    ]
    for _ in range(20):
        n = rng.randint(0, 4)
        m = rng.randint(0, 3)
        labels = [rng.randint(0, 15) for _ in range(n)]
        keys = [rng.randint(0, 15) for _ in range(m)]
        capacities = [rng.randint(0, 2) for _ in range(m)]
        if n == 0:
            starts = [0] * m
            ends = [0] * m
        else:
            starts = [rng.randint(0, n - 1) for _ in range(m)]
            ends = [rng.randint(0, n - 1) for _ in range(m)]
            for j in range(m):
                if starts[j] > ends[j]:
                    starts[j], ends[j] = ends[j], starts[j]
        cases.append((labels, keys, capacities, starts, ends))
    return cases


def gen_large(rng):
    cases = []
    n = 1400
    m = 7
    for _ in range(3):
        labels = [rng.randint(0, 2 ** 20 - 1) for _ in range(n)]
        keys = [rng.randint(0, 2 ** 20 - 1) for _ in range(m)]
        capacities = [200] * m
        starts = [0] * m
        ends = [n - 1] * m
        cases.append((labels, keys, capacities, starts, ends))
    return cases
