SPEC = '''
minimum_feedback_arc_in_interval_dag(intervals, equalities, arcs)

You are given:
- intervals: a list of [l, r] integer pairs with 0 <= l <= r <= 10**9.
- equalities: a list of [i, j] index pairs meaning intervals i and j must be identical.
- arcs: a list of [i, j] directed arcs on indices 0..len(intervals)-1.

Build equivalence classes from equalities by union-find. An equality constraint is feasible only when intervals[i] == intervals[j]; otherwise the whole input is infeasible.

From the remaining arcs, build a class graph:
- map each arc [i, j] to (class(i), class(j));
- if class(i) == class(j), it is a self-loop;
- multiple original arcs mapping to the same class arc still count as separate arcs for deletion.

A remaining set of arcs is valid exactly when this class graph has no directed cycle. Delete the minimum number of original arcs so the remaining class graph is valid.

Return a tuple (feasible, min_deleted):
- if any equality constraint is infeasible, return (False, -1);
- otherwise return (True, k), where k is the minimum number of arcs to delete.

Input limits:
- len(intervals) <= 20
- len(equalities) <= 20
- len(arcs) <= 60
- endpoints are integers in [0, 10**9]
- a correct solution must handle the largest limits in about a second.

Worked example:
intervals = [[1, 4], [1, 4], [2, 3]]
equalities = [[0, 1]]
arcs = [[0, 2], [2, 1], [1, 0]]
returns (True, 2)

Explanation: indices 0 and 1 are one class. Arc [1, 0] is a self-loop and must be deleted. Arcs [0, 2] and [2, 1] still form a two-cycle between the two classes, so one of them must also be deleted.
'''

ENTRY = "minimum_feedback_arc_in_interval_dag"

def brute(intervals, equalities, arcs):
    n = len(intervals)

    for i, j in equalities:
        if intervals[i] != intervals[j]:
            return (False, -1)

    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    for i, j in equalities:
        union(i, j)

    roots = [find(i) for i in range(n)]
    class_id = {r: k for k, r in enumerate(dict.fromkeys(roots))}
    m = len(class_id)

    def graph_for(remaining):
        adj = [set() for _ in range(m)]
        for i, j in remaining:
            ci = class_id[find(i)]
            cj = class_id[find(j)]
            adj[ci].add(cj)
        return adj

    def has_cycle(adj):
        color = [0] * m

        def dfs(u):
            color[u] = 1
            for v in adj[u]:
                if color[v] == 0:
                    if dfs(v):
                        return True
                elif color[v] == 1:
                    return True
            color[u] = 2
            return False

        for u in range(m):
            if color[u] == 0 and dfs(u):
                return True
        return False

    import itertools

    total = len(arcs)
    for k in range(0, total + 1):
        for combo in itertools.combinations(range(total), k):
            combo_set = set(combo)
            remaining = [arcs[idx] for idx in range(total) if idx not in combo_set]
            if not has_cycle(graph_for(remaining)):
                return (True, k)
    return (True, total)

def gen_small(rng):
    cases = [
        ([], [], []),
        ([[3, 7]], [], []),
        ([[1, 2], [1, 2]], [[0, 1]], []),
        ([[1, 2], [1, 3]], [[0, 1]], []),
        ([[1, 2], [1, 2]], [[0, 1]], [[0, 0]]),
        ([[1, 2], [3, 4]], [], [[0, 1], [1, 0]]),
        ([[1, 2], [3, 4], [5, 6]], [], [[0, 1], [1, 2], [2, 0]]),
        ([[1, 2], [3, 4], [5, 6]], [], [[0, 1], [1, 2], [2, 0], [0, 2]]),
        ([[1, 2], [1, 2]], [], [[0, 1], [1, 0]]),
        ([[0, 10 ** 9], [0, 10 ** 9]], [[0, 1]], [[0, 1]]),
        ([[2, 5], [2, 5], [2, 5]], [[0, 1], [1, 2]], [[0, 2], [2, 0]]),
        ([[1, 9], [2, 8], [3, 7]], [], [[0, 1], [1, 2], [2, 0], [0, 2]]),
    ]

    for _ in range(30):
        n = rng.randint(0, 5)
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 5)
            r = l + rng.randint(0, 3)
            intervals.append([l, r])

        equalities = []
        if n:
            for _ in range(rng.randint(0, 2)):
                i = rng.randint(0, n - 1)
                j = rng.randint(0, n - 1)
                if rng.random() < 0.5:
                    intervals[j] = intervals[i].copy()
                equalities.append([i, j])

        arcs = []
        if n:
            for _ in range(rng.randint(0, 6)):
                arcs.append([rng.randint(0, n - 1), rng.randint(0, n - 1)])

        cases.append((intervals, equalities, arcs))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20
        intervals = []
        for _ in range(n):
            l = rng.randint(0, 10 ** 9 - 10 ** 6)
            r = l + rng.randint(0, 10 ** 6)
            intervals.append([l, r])

        equalities = []
        possible = [(i, j) for i in range(n) for j in range(n)]
        rng.shuffle(possible)
        arcs = [[i, j] for i, j in possible[:55]]
        cases.append((intervals, equalities, arcs))
    return cases
