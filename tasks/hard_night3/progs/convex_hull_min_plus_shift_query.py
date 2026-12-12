from fractions import Fraction

SPEC = '''
convex_hull_min_plus_shift_query(lines, queries)

lines is a list of [slope, intercept] pairs for lines y = slope*x + intercept.
A min-plus shift only changes an intercept and does not change a slope.
All slopes are distinct integers. No three lines are concurrent. Intercepts are integers.
queries is a list of [left, right] intervals with left <= right.

An asked intersection is the point where two lines with slopes m_left < m_right
intersect and that point lies on the lower envelope of all lines, meaning its y
equals min over all lines of y at that x. For each query, return the asked
intersections whose x-coordinate lies in [left, right], sorted by
(m_left, m_right, x). The function returns a list with one inner list per query,
in query order. Each inner list contains [x, y, m_left, m_right] as floats.
If no asked intersection lies in a query, the inner list is empty.

Limits: len(lines) <= 1500, len(queries) <= 1500, slopes and intercepts are
integers in [-1000000, 1000000], and query bounds are integers in
[-3000000, 3000000]. The solution must handle the largest inputs in about a second.

Worked example:
lines = [[1, 0], [-1, 4]]
queries = [[0, 10]]
The two lines intersect at x = 2, y = 2, and it lies on the lower envelope.
Return [[2.0, 2.0, -1.0, 1.0]].
'''

ENTRY = "convex_hull_min_plus_shift_query"

def brute(lines, queries):
    L = [(int(m), int(c)) for m, c in lines]
    cand = []
    n = len(L)
    for i in range(n):
        for j in range(i + 1, n):
            m1, c1 = L[i]
            m2, c2 = L[j]
            if m1 == m2:
                continue
            if m1 < m2:
                ml, cl, mr, cr = m1, c1, m2, c2
            else:
                ml, cl, mr, cr = m2, c2, m1, c1
            x = Fraction(cr - cl, ml - mr)
            y = ml * x + cl
            mn = min(m * x + c for m, c in L)
            if y == mn:
                cand.append((x, y, ml, mr))
    cand.sort(key=lambda item: (item[2], item[3], item[0]))
    out = []
    for q in queries:
        l, r = q[0], q[1]
        inner = []
        for x, y, ml, mr in cand:
            if Fraction(l) <= x <= Fraction(r):
                inner.append([float(x), float(y), float(ml), float(mr)])
        out.append(inner)
    return out

def gen_small(rng):
    cases = [
        ([], [[0, 10]]),
        ([(5, 7)], [[-100, 100]]),
        ([(1, 0), (-1, 4)], [[0, 10]]),
        ([(1, 0), (-1, 4)], [[3, 10]]),
        ([(1, 0), (-1, 4)], [[2, 2]]),
        ([(2, 100), (-2, -100)], [[-1000, 1000]]),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 5)
        slopes = rng.sample(list(range(-4, 5)), n)
        lines = [(m, rng.randint(-4, 4)) for m in slopes]
        bad = False
        for i in range(len(lines)):
            for j in range(i + 1, len(lines)):
                m1, c1 = lines[i]
                m2, c2 = lines[j]
                if m1 == m2:
                    continue
                x = Fraction(c2 - c1, m1 - m2)
                y = m1 * x + c1
                for k in range(len(lines)):
                    if k == i or k == j:
                        continue
                    m3, c3 = lines[k]
                    if m3 * x + c3 == y:
                        bad = True
                        break
                if bad:
                    break
            if bad:
                break
        if bad:
            continue
        q = rng.randint(1, 3)
        queries = []
        for _ in range(q):
            l = rng.randint(-30, 30)
            r = l + rng.randint(0, 30)
            queries.append([l, r])
        cases.append((lines, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        slopes = list(range(-750, 750))
        rng.shuffle(slopes)
        lines = [(m, rng.randint(-1000000, 1000000)) for m in slopes]
        queries = []
        for _ in range(1500):
            l = rng.randint(-3000000, 3000000)
            r = rng.randint(l, 3000000)
            queries.append([l, r])
        cases.append((lines, queries))
    return cases
