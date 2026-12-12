import itertools

SPEC = '''
cycle_cover_xor_assignment_min_cost(n, cost, xor_edge, target_xor, forbidden_parity)

Find a minimum-cost cycle cover of the complete directed graph on vertices 0..n-1.

A cycle cover is a permutation pi of range(n), meaning edge i -> pi[i] is used for every i. The permutation decomposes into cycles. For each cycle C:
- xor_edge[i][j] is the label of edge i -> j.
- The xor of labels along C must equal target_xor.
- The parity of len(C), namely len(C) % 2, must not be in forbidden_parity.

Return the minimum total cost sum_{i} cost[i][pi[i]] over all valid cycle covers, or -1 if none exists.

Input limits:
- 0 <= n <= 16.
- cost and xor_edge are n x n lists of nonnegative integers.
- target_xor is a nonnegative integer.
- forbidden_parity is a list of integers, each 0 or 1.
- The three largest generated cases must be solvable in about one second total.

Worked example:
n=2, cost=[[10, 1], [2, 20]], xor_edge=[[0, 5], [5, 0]], target_xor=0, forbidden_parity=[]
returns 3, using the two-cycle 0 -> 1 -> 0 with cost 1 + 2 and xor 5 ^ 5 = 0.
'''

ENTRY = "cycle_cover_xor_assignment_min_cost"

def brute(n, cost, xor_edge, target_xor, forbidden_parity):
    if n == 0:
        return 0
    best = None
    for perm in itertools.permutations(range(n)):
        seen = [False] * n
        total = 0
        valid = True
        for start in range(n):
            if seen[start]:
                continue
            cur = start
            length = 0
            x = 0
            while not seen[cur]:
                seen[cur] = True
                nxt = perm[cur]
                total += cost[cur][nxt]
                x ^= xor_edge[cur][nxt]
                cur = nxt
                length += 1
            if x != target_xor:
                valid = False
                break
            if (length % 2) in forbidden_parity:
                valid = False
                break
        if valid:
            if best is None or total < best:
                best = total
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        (0, [], [], 0, []),
        (1, [[5]], [[3]], 3, []),
        (1, [[5]], [[3]], 4, []),
        (1, [[5]], [[3]], 3, [1]),
        (1, [[7]], [[2]], 2, [0]),
        (2, [[1, 2], [3, 4]], [[0, 1], [1, 0]], 1, []),
        (2, [[5, 1], [1, 5]], [[0, 0], [0, 0]], 0, [0]),
        (2, [[9, 8], [7, 6]], [[3, 3], [3, 3]], 3, [1]),
        (3, [[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[0, 1, 2], [3, 4, 5], [6, 7, 0]], 0, []),
        (3, [[0, 0, 0], [0, 0, 0], [0, 0, 0]], [[1, 1, 1], [1, 1, 1], [1, 1, 1]], 1, [0, 1]),
        (4, [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]], [[0, 1, 2, 3], [4, 5, 6, 7], [8, 9, 10, 11], [12, 13, 14, 15]], 0, []),
        (4, [[100, 0, 0, 0], [0, 100, 0, 0], [0, 0, 100, 0], [0, 0, 0, 100]], [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]], 0, [1]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 4)
        cost = [[rng.randint(0, 9) for _ in range(n)] for _ in range(n)]
        xor_edge = [[rng.randint(0, 7) for _ in range(n)] for _ in range(n)]
        target = rng.randint(0, 7)
        forbidden = [p for p in (0, 1) if rng.random() < 0.4]
        cases.append((n, cost, xor_edge, target, forbidden))
    return cases[:30]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 16
        cost = [[rng.randint(0, 20) for _ in range(n)] for _ in range(n)]
        xor_edge = [[rng.randint(0, 15) for _ in range(n)] for _ in range(n)]
        target = rng.randint(0, 15)
        forbidden = [p for p in (0, 1) if rng.random() < 0.5]
        cases.append((n, cost, xor_edge, target, forbidden))
    return cases
