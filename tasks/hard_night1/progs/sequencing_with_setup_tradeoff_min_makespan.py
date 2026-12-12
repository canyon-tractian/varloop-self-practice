import random
import itertools

SPEC = '''
sequencing_with_setup_tradeoff_min_makespan(durations, dependencies, setup)

You are given jobs indexed 0 through n-1.

- durations is a list of n positive integers.
- dependencies is a list of pairs (u, v), meaning job u must be scheduled before job v. The dependency relation is acyclic.
- setup is an n by n list of nonnegative integers. setup[i][j] is the cost to start job j immediately after job i. The cost to start the first job is 0.

A sequencing is a permutation of the jobs that satisfies every dependency. Its makespan is:

    sum(durations) + sum(setup[previous][next] for adjacent pairs (previous, next) in the sequencing)

Return the minimum makespan over all valid sequencing.

Input limits: 0 <= n <= 18; durations are between 1 and 100; setup entries are between 0 and 1000; dependencies are acyclic. The largest cases have n = 18 and must be solved in about a second.

Worked example:

    durations = [3, 2, 4]
    dependencies = [(0, 2)]
    setup = [
        [0, 5, 1],
        [2, 0, 3],
        [4, 1, 0],
    ]

Valid sequences include (0, 1, 2), (0, 2, 1), and (1, 0, 2). Their makespans are 17, 11, and 12 respectively, so the function returns 11.
'''

ENTRY = "sequencing_with_setup_tradeoff_min_makespan"

def brute(durations, dependencies, setup):
    n = len(durations)
    if n == 0:
        return 0
    best = None
    for perm in itertools.permutations(range(n)):
        pos = [0] * n
        for idx, job in enumerate(perm):
            pos[job] = idx
        valid = True
        for u, v in dependencies:
            if pos[u] >= pos[v]:
                valid = False
                break
        if not valid:
            continue
        total = sum(durations)
        for k in range(1, n):
            total += setup[perm[k - 1]][perm[k]]
        if best is None or total < best:
            best = total
    return best

def gen_small(rng):
    cases = [
        ([], [], []),
        ([7], [], [[0]]),
        ([2, 2, 2], [], [[0, 0, 0], [0, 0, 0], [0, 0, 0]]),
        ([100, 1, 99], [(0, 1), (1, 2)], [[0, 10, 20], [30, 0, 40], [50, 60, 0]]),
        ([1, 2], [(0, 1)], [[0, 5], [7, 0]]),
        ([5, 5], [], [[0, 9], [9, 0]]),
        ([3, 1, 4, 1, 5], [], [[0 for _ in range(5)] for _ in range(5)]),
        ([1, 2, 3, 4], [(0, 3)], [[0 for _ in range(4)] for _ in range(4)]),
        ([4, 3, 2, 1], [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], [[0 for _ in range(4)] for _ in range(4)]),
        ([2, 2, 2, 2], [(0, 2), (1, 3)], [[0 for _ in range(4)] for _ in range(4)]),
        ([10, 20, 30], [(0, 2)], [[0, 1, 2], [3, 0, 4], [5, 6, 0]]),
        ([1, 1, 1, 1, 1], [], [[0, 1, 2, 3, 4], [4, 0, 1, 2, 3], [3, 4, 0, 1, 2], [2, 3, 4, 0, 1], [1, 2, 3, 4, 0]]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 5)
        durations = [rng.randint(1, 20) for _ in range(n)]
        perm = list(range(n))
        rng.shuffle(perm)
        deps = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.25:
                    deps.append((perm[i], perm[j]))
        setup = [[rng.randint(0, 50) for _ in range(n)] for _ in range(n)]
        cases.append((durations, deps, setup))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 18
        durations = [rng.randint(1, 80) for _ in range(n)]
        perm = list(range(n))
        rng.shuffle(perm)
        deps = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.08:
                    deps.append((perm[i], perm[j]))
        setup = [[rng.randint(0, 120) for _ in range(n)] for _ in range(n)]
        cases.append((durations, deps, setup))
    return cases
