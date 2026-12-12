import random

SPEC = '''
vector_majorization_arms_selector(vectors)

Given m vectors in nonnegative integer coordinates, split them into two groups (the two arms).
Each group's load vector is the coordinatewise sum of the vectors assigned to it.
The arm load of a group is the largest coordinate of its load vector.
A partition's arm load is the larger of the two groups' arm loads.

Ordering round 1: order the two load vectors lexicographically by coordinates, smaller first.
Ordering round 2: compare the ordered pair of load vectors lexicographically, first load vector then second.

Choose the partition that minimizes the partition's arm load.
Among partitions achieving that minimum, choose the one whose ordered pair of load vectors is lexicographically smallest.
Return a list of two load vectors in that ordered form.

Rules:
- vectors is a list of m lists of d nonnegative integers.
- All vectors have the same length d >= 1.
- Groups may be empty; an empty group has load vector all zeros and arm load 0.
- If m == 0, return [[], []].
- Input limits: m <= 80, d <= 3, and the sum of all coordinates over all vectors is at most 60.
- The solution must handle the largest allowed sizes in about a second.

Worked example:
vectors = [[2, 1], [1, 2], [1, 1]]
returns [[1, 1], [3, 3]]
'''

ENTRY = "vector_majorization_arms_selector"


def brute(vectors):
    vectors = [list(map(int, v)) for v in vectors]
    if not vectors:
        return [[], []]
    d = len(vectors[0])
    n = len(vectors)
    best = None
    for mask in range(1 << n):
        load1 = [0] * d
        load2 = [0] * d
        for i, v in enumerate(vectors):
            target = load1 if ((mask >> i) & 1) else load2
            for j in range(d):
                target[j] += v[j]
        arm1 = max(load1) if load1 else 0
        arm2 = max(load2) if load2 else 0
        arm_load = max(arm1, arm2)
        ordered = tuple(sorted([tuple(load1), tuple(load2)]))
        key = (arm_load, ordered)
        if best is None or key < best:
            best = key
    return [list(x) for x in best[1]]


def gen_small(rng):
    manual = [
        [],
        [[0]],
        [[1]],
        [[2], [2]],
        [[1, 2], [2, 1]],
        [[1, 1], [1, 1], [1, 1]],
        [[3, 0], [0, 3]],
        [[2, 2], [1, 1], [1, 1]],
        [[1, 0, 0], [0, 1, 0], [0, 0, 1]],
        [[5, 5], [1, 1]],
        [[0, 0], [0, 0], [0, 0]],
        [[4, 1], [1, 4], [2, 2]],
        [[2, 0, 0], [0, 2, 0], [0, 0, 2], [1, 1, 1]],
        [[3, 3, 0], [0, 0, 3], [1, 1, 1]],
        [[1, 2, 3], [3, 2, 1], [2, 1, 0]],
    ]
    cases = [(vectors,) for vectors in manual]
    for _ in range(20):
        d = rng.randint(1, 3)
        m = rng.randint(1, 9)
        vectors = [[rng.randint(0, 3) for _ in range(d)] for _ in range(m)]
        cases.append((vectors,))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        vectors = [[0, 0, 0] for _ in range(80)]
        for _ in range(60):
            i = rng.randrange(80)
            j = rng.randrange(3)
            vectors[i][j] += 1
        cases.append((vectors,))
    return cases
