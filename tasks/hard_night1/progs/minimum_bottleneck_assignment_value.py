import itertools

SPEC = '''
minimum_bottleneck_assignment_value(costs)

You are given an n x n integer matrix costs, where costs[i][j] is the cost of assigning worker i to job j. Assign each worker to exactly one job and each job to exactly one worker. The bottleneck value of an assignment is the maximum cost among the n assigned pairs. Return the minimum possible bottleneck value over all valid assignments.

Input: costs is a list of n lists of n integers. 0 <= n <= 200. Each cost is an integer from 0 to 1000000000 inclusive. If n == 0, return 0. The solution must handle n == 200 in about one second.

Output: a single integer, the minimum possible maximum assigned cost.

Example: costs = [[4, 2], [2, 4]]. Assign worker 0 to job 1 and worker 1 to job 0; the assigned costs are 2 and 2, so the bottleneck is 2. Return 2.
'''

ENTRY = "minimum_bottleneck_assignment_value"

def brute(costs):
    n = len(costs)
    if n == 0:
        return 0
    best = None
    for perm in itertools.permutations(range(n)):
        m = 0
        for i in range(n):
            c = costs[i][perm[i]]
            if c > m:
                m = c
        if best is None or m < best:
            best = m
    return best

def gen_small(rng):
    matrices = [
        [],
        [[7]],
        [[0, 0], [0, 0]],
        [[5, 1], [1, 5]],
        [[3, 9], [9, 3]],
        [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
        [[2, 2, 2], [2, 2, 2], [2, 2, 2]],
        [[0, 1000000000], [1000000000, 0]],
        [[1000000000, 1000000000], [1000000000, 1000000000]],
        [[0, 5, 9], [5, 0, 9], [9, 9, 0]],
        [[4, 1, 7], [2, 8, 3], [6, 5, 9]],
        [[1, 9, 2, 8], [8, 2, 9, 1], [3, 7, 1, 6], [6, 3, 5, 2]],
        [[5, 1, 4, 2], [3, 6, 1, 7], [2, 8, 5, 1], [7, 2, 6, 4]],
        [[1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [2, 1, 5, 3, 4], [4, 3, 1, 2, 5], [3, 5, 2, 4, 1]],
        [[9, 8, 7, 6, 5], [5, 6, 7, 8, 9], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [2, 4, 6, 8, 10]],
    ]
    for _ in range(18):
        n = rng.randint(1, 4)
        matrices.append([[rng.randint(0, 20) for _ in range(n)] for _ in range(n)])
    return [(m,) for m in matrices]

def gen_large(rng):
    result = []
    for _ in range(3):
        n = 200
        matrix = [[rng.randint(0, 1000) for _ in range(n)] for _ in range(n)]
        result.append((matrix,))
    return result
