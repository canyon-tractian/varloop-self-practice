import math

SPEC = '''
rotating_wedge_vertex_stabbing_batch(vertices, weights, queries)

You are given a static strictly convex polygon given by its vertices in counterclockwise order. The origin is strictly inside the polygon. Each vertex has a nonnegative finite weight.

For a vertex p = (x, y), its polar angle is degrees(atan2(y, x)) normalized to [0, 360).

A query is a rotated wedge query (rotation, width), where rotation is in [0, 360) and width is in [0, 360]. The wedge covers angles a in [0, 360) satisfying:

    ((a - rotation) % 360.0) < width

Thus width = 360 covers every angle, and width = 0 covers no angle.

Return a list of the same length as queries. For each query, return the 0-based index of a vertex whose polar angle lies inside the wedge and whose weight is minimal. If several vertices have the minimal weight, return the smallest index. If no vertex lies inside the wedge, return None.

Input size limits: n = len(vertices) and m = len(queries) are at most 60000. The solution must handle the largest sizes in about a second.

Worked example:

    vertices = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    weights = [5.0, 1.0, 9.0, 2.0]
    queries = [(0.0, 100.0), (0.0, 360.0), (270.0, 90.0), (90.0, 90.0)]

    returns [1, 1, 3, 1]

Reason: polar angles are 0, 90, 180, 270. The first wedge covers angles 0 and 90, so the minimum weight is 1 at index 1. The second covers all angles, so the answer is index 1. The third covers only angle 270, so the answer is index 3. The fourth covers only angle 90, so the answer is index 1.
'''

ENTRY = "rotating_wedge_vertex_stabbing_batch"

def brute(vertices, weights, queries):
    angles = []
    for x, y in vertices:
        angles.append(math.degrees(math.atan2(y, x)) % 360.0)

    answers = []
    for query in queries:
        rotation, width = query
        best_index = None
        best_weight = float("inf")
        for i, angle in enumerate(angles):
            inside = ((angle - rotation) % 360.0) < width
            if not inside:
                continue
            weight = weights[i]
            if weight < best_weight:
                best_weight = weight
                best_index = i
        answers.append(best_index)
    return answers

def gen_small(rng):
    cases = [
        ([], [], [(0.0, 10.0)]),
        ([], [], []),
        ([(1, 0)], [3.0], [(0.0, 1.0)]),
        ([(1, 0)], [3.0], [(0.0, 360.0)]),
        ([(1, 0)], [3.0], [(1.0, 1.0)]),
        ([(1, 0), (0, 1)], [2.0, 2.0], [(0.0, 100.0)]),
        ([(1, 0), (0, 1)], [2.0, 2.0], [(0.0, 90.0)]),
        ([(1, 0), (0, 1)], [2.0, 2.0], [(0.0, 90.0000001)]),
        ([(1, 0), (0, 1)], [2.0, 2.0], [(90.0, 90.0)]),
        ([(1, 0), (0, 1), (-1, 0), (0, -1)], [5.0, 1.0, 9.0, 2.0], [(0.0, 100.0), (0.0, 360.0), (270.0, 90.0)]),
        ([(1, 0), (0, 1), (-1, 0), (0, -1)], [5.0, 1.0, 9.0, 2.0], [(0.0, 0.0)]),
        ([(1, 0), (0, 1), (-1, 0), (0, -1)], [5.0, 1.0, 9.0, 2.0], [(359.0, 2.0)]),
        ([(1, 0), (0, 1), (-1, 0), (0, -1)], [5.0, 1.0, 9.0, 2.0], [(359.0, 1.0)]),
        ([(1, 0), (0, 1), (-1, 0), (0, -1)], [5.0, 1.0, 9.0, 2.0], [(0.0, 360.0)]),
        ([(1, 0), (0, 1), (-1, 0), (0, -1)], [5.0, 1.0, 9.0, 2.0], [(180.0, 180.0)]),
        ([(1, 0), (0, 1), (-1, 0), (0, -1)], [5.0, 1.0, 9.0, 2.0], [(270.0, 90.0)]),
        ([(1, 0), (0, 1), (-1, 0), (0, -1)], [5.0, 1.0, 9.0, 2.0], [(0.0, 1.0)]),
        ([(1, 0), (0, 1), (-1, 0), (0, -1)], [5.0, 1.0, 9.0, 2.0], [(359.0, 2.0), (0.0, 2.0)]),
        ([(1, 0), (0, 1), (-1, 0), (0, -1)], [5.0, 1.0, 9.0, 2.0], [(0.0, 360.0), (0.0, 0.0), (359.0, 1.0)]),
        ([(1, 0), (0, 1), (-1, 0), (0, -1)], [5.0, 1.0, 9.0, 2.0], [(90.0, 270.0)]),
        ([(1, 0), (0, 1), (-1, 0), (0, -1)], [5.0, 1.0, 9.0, 2.0], [(0.0, 90.0)]),
        ([(1, 0), (0, 1), (-1, 0), (0, -1)], [5.0, 1.0, 9.0, 2.0], [(0.0, 90.0000001)]),
        ([(1, 0), (0, 1), (-1, 0), (0, -1)], [5.0, 1.0, 9.0, 2.0], [(270.0, 90.0000001)]),
        ([(1, 0), (0, 1), (-1, 0), (0, -1)], [5.0, 1.0, 9.0, 2.0], [(0.0, 360.0), (359.0, 2.0)]),
    ]

    for _ in range(10):
        n = rng.randint(1, 5)
        angles = sorted(rng.uniform(0.0, 360.0) for _ in range(n))
        vertices = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in angles]
        weights = [rng.random() for _ in range(n)]
        queries = [(rng.uniform(0.0, 360.0), rng.uniform(0.0, 360.0)) for _ in range(rng.randint(1, 3))]
        cases.append((vertices, weights, queries))

    return cases

def gen_large(rng):
    n = 60000
    m = 60000
    cases = []
    for _ in range(3):
        angles = sorted(rng.uniform(0.0, 360.0) for _ in range(n))
        vertices = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in angles]
        weights = [rng.random() for _ in range(n)]
        queries = [(rng.uniform(0.0, 360.0), rng.uniform(0.0, 360.0)) for _ in range(m)]
        cases.append((vertices, weights, queries))
    return cases
