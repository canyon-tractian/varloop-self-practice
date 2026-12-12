SPEC = '''
maximum_weight_closure_with_positive_conflict_costs(n, implications, node_weights, conflicts)

Choose a subset S of node indices {0, ..., n-1}. The implication edges are directed: if u in S and (u, v) is an implication edge, then v must also be in S. Each conflict edge (u, v, cost) has cost > 0 and is incurred exactly when both u and v are in S.

Maximize:

    sum(node_weights[i] for i in S) - sum(cost for (u, v, cost) in conflicts if u in S and v in S)

Return the maximum possible value as an integer. The empty subset is allowed and has value 0.

Input rules:
- 1 <= n <= 1500.
- implications contains at most 6000 directed edges [u, v], with 0 <= u, v < n, no duplicate edges.
- node_weights has length n and each entry is an integer in [-1000, 1000].
- conflicts contains at most 2250 edges [u, v, cost], with 0 <= u < v < n, cost an integer in [1, 1000], no duplicate conflict pairs.
- Every conflict pair (u, v) is mutually reachable from each other by implication edges.
- The solution must handle the largest inputs in about one second.

Worked example:
n = 3
implications = [[0, 1], [1, 0], [1, 2]]
node_weights = [10, 20, 30]
conflicts = [[0, 1, 5]]

The best choice is {0, 1, 2}: node weight sum is 60 and the conflict costs 5, so the value is 55. Return 55.
'''

ENTRY = "maximum_weight_closure_with_positive_conflict_costs"

def brute(n, implications, node_weights, conflicts):
    adj = [[] for _ in range(n)]
    for u, v in implications:
        adj[u].append(v)
    best = 0
    for mask in range(1, 1 << n):
        chosen = [i for i in range(n) if ((mask >> i) & 1)]
        ok = True
        for u in chosen:
            for v in adj[u]:
                if not ((mask >> v) & 1):
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        total = sum(node_weights[i] for i in chosen)
        for u, v, cost in conflicts:
            if ((mask >> u) & 1) and ((mask >> v) & 1):
                total -= cost
        if total > best:
            best = total
    return best

def gen_small(rng):
    cases = [
        (1, [], [5], []),
        (1, [], [-5], []),
        (2, [[0, 1]], [10, 20], []),
        (2, [[0, 1]], [10, -100], []),
        (2, [[0, 1], [1, 0]], [10, 10], [[0, 1, 5]]),
        (2, [[0, 1], [1, 0]], [50, 50], [[0, 1, 100]]),
        (3, [[0, 1], [1, 0], [1, 2]], [10, 20, 30], [[0, 1, 5]]),
        (3, [[0, 1], [1, 0]], [5, 5, 100], [[0, 1, 10]]),
        (2, [], [7, 7], []),
        (2, [], [1000, -1000], []),
        (3, [], [-1, -2, -3], []),
        (3, [[0, 1], [1, 2]], [1, 1, 1], []),
        (3, [[0, 1], [1, 0], [1, 2], [2, 1]], [1, 1, 1], [[0, 1, 100], [1, 2, 100], [0, 2, 100]]),
        (4, [[0, 1], [1, 0], [2, 3], [3, 2], [1, 2]], [5, 5, 6, 6], [[0, 1, 1], [2, 3, 1]]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 8)
        blocks = []
        i = 0
        while i < n:
            size = min(rng.choice([1, 2, 3]), n - i)
            blocks.append(list(range(i, i + size)))
            i += size
        implications = set()
        conflicts = []
        for block in blocks:
            for a in range(len(block)):
                for b in range(a + 1, len(block)):
                    u, v = block[a], block[b]
                    implications.add((u, v))
                    implications.add((v, u))
                    if rng.random() < 0.7:
                        conflicts.append([u, v, rng.randint(1, 20)])
        for bi in range(len(blocks) - 1):
            for bj in range(bi + 1, len(blocks)):
                if rng.random() < 0.15:
                    u = rng.choice(blocks[bi])
                    v = rng.choice(blocks[bj])
                    if u != v:
                        implications.add((u, v))
        node_weights = [rng.randint(-30, 30) for _ in range(n)]
        cases.append((n, [[u, v] for u, v in sorted(implications)], node_weights, conflicts))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1500
        block_size = 4
        blocks = [list(range(i, i + block_size)) for i in range(0, n, block_size)]
        implications = set()
        conflicts = []
        for block in blocks:
            for a in range(block_size):
                for b in range(a + 1, block_size):
                    u, v = block[a], block[b]
                    implications.add((u, v))
                    implications.add((v, u))
                    conflicts.append([u, v, rng.randint(1, 1000)])
        dag = set()
        while len(dag) < 1500:
            bi = rng.randrange(len(blocks) - 1)
            bj = rng.randrange(bi + 1, len(blocks))
            u = rng.choice(blocks[bi])
            v = rng.choice(blocks[bj])
            dag.add((u, v))
        implications.update(dag)
        node_weights = [rng.randint(-1000, 1000) for _ in range(n)]
        cases.append((n, [[u, v] for u, v in sorted(implications)], node_weights, conflicts))
    return cases
