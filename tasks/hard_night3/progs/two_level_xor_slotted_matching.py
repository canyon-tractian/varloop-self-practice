import random
import itertools

SPEC = '''two_level_xor_slotted_matching(jobs, slots, budgets)

You are given n jobs and m slots. Each job i has a nonnegative integer code jobs[i]. Each slot j has a nonnegative integer code slots[j] and an integer xor budget budgets[j]. The cost of matching job i to slot j is the number of 1-bits in the binary representation of jobs[i] ^ slots[j].

Choose an injective assignment of every job to a distinct slot, using at most n slots, minimizing the sum of matching costs. A slot j may be used only if the cost of the job assigned to it is at most budgets[j]. If n > m, or no feasible assignment exists, return None. Otherwise return a tuple (total_cost, assignment), where assignment is a list of [job_index, slot_index] pairs sorted by job_index. If several assignments attain the minimum total cost, return the one whose slot-index tuple (slot_of_job_0, ..., slot_of_job_{n-1}) is lexicographically smallest.

Input limits: 0 <= n <= m <= 120; 0 <= jobs[i], slots[j] < 4096; 0 <= budgets[j] <= 12. The solution must handle the largest sizes in about a second.

Worked example:
jobs = [2, 3]
slots = [0, 7]
budgets = [1, 1]
returns (2, [[0, 0], [1, 1]])
'''

ENTRY = "two_level_xor_slotted_matching"


def brute(jobs, slots, budgets):
    n = len(jobs)
    m = len(slots)
    if n > m:
        return None
    if n == 0:
        return (0, [])

    best = None
    for perm in itertools.permutations(range(m), n):
        total = 0
        feasible = True
        for i in range(n):
            cost = bin(jobs[i] ^ slots[perm[i]]).count("1")
            if cost > budgets[perm[i]]:
                feasible = False
                break
            total += cost
        if not feasible:
            continue
        candidate = (total, [[i, perm[i]] for i in range(n)])
        if best is None or (total, perm) < (best[0], tuple(best[1][i][1] for i in range(n))):
            best = candidate
    return best


def gen_small(rng):
    cases = [
        ([], [], []),
        ([], [3], [2]),
        ([5], [5], [0]),
        ([5], [5], [1]),
        ([1], [2], [0]),
        ([1], [2], [2]),
        ([1, 1], [0, 0], [1, 1]),
        ([1, 1], [0, 0], [0, 0]),
        ([0, 0], [1, 1], [1, 1]),
        ([7], [0], [3]),
        ([7], [0], [2]),
        ([1, 2], [3], [3]),
        ([1, 2], [0, 1], [3, 3]),
        ([3, 3], [1, 2], [2, 2]),
        ([0, 1, 2], [2, 1, 0], [2, 2, 2]),
        ([15], [0], [4]),
        ([15], [0], [3]),
        ([0, 1], [0, 1], [0, 0]),
        ([0, 1], [1, 0], [0, 0]),
        ([1], [2, 2], [2, 2]),
        ([2, 3], [0, 7], [1, 1]),
    ]
    for _ in range(30):
        n = rng.randint(0, 3)
        m = rng.randint(n, 4)
        jobs = [rng.randint(0, 7) for _ in range(n)]
        slots = [rng.randint(0, 7) for _ in range(m)]
        budgets = [rng.randint(0, 3) for _ in range(m)]
        cases.append((jobs, slots, budgets))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 120
        m = 120
        jobs = [rng.getrandbits(12) for _ in range(n)]
        slots = [rng.getrandbits(12) for _ in range(m)]
        budgets = [12] * m
        cases.append((jobs, slots, budgets))
    return cases
