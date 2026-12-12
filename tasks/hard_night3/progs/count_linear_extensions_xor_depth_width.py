import random
import itertools

SPEC = '''
count_linear_extensions_xor_depth_width(n, edges, width_limit, xor_depth_limit)

Count linear extensions of a finite poset on elements 0..n-1.

Input:
- n: nonnegative integer, 0 <= n <= 14.
- edges: list of directed constraints (u, v), meaning u must appear before v. Edges may be redundant and must be acyclic.
- width_limit: nonnegative integer, 0 <= width_limit <= n.
- xor_depth_limit: nonnegative integer, 0 <= xor_depth_limit <= 4.

Definitions:
- The order relation is the transitive closure of edges.
- Width is the maximum size of a pairwise incomparable subset of elements.
- Element i has label b_i = i + 1.
- For a permutation pi of 0..n-1, define running XOR x_k = b_{pi_1} XOR ... XOR b_{pi_k} for k = 1..n.
- XOR-depth is max_{1 <= k <= n} popcount(x_k), where popcount(x) is the number of 1 bits in x. The empty extension has XOR-depth 0.
- A linear extension is a permutation satisfying every edge constraint.
- Return the number of linear extensions whose poset width is at most width_limit and whose XOR-depth is at most xor_depth_limit.

Limits:
- n <= 14.
- The three largest test cases have n = 14 and must be solved in about one second total.

Worked example:
count_linear_extensions_xor_depth_width(2, [(0, 1)], 1, 2) == 1
Reason: the only extension is (0, 1); width is 1; running XORs are 1 and 3, with popcounts 1 and 2, so XOR-depth is 2.
'''

ENTRY = "count_linear_extensions_xor_depth_width"

def brute(n, edges, width_limit, xor_depth_limit):
    if width_limit < 0 or xor_depth_limit < 0:
        return 0
    edges = [(int(u), int(v)) for u, v in edges]
    n = int(n)

    reach = [[False for _ in range(n)] for _ in range(n)]
    for u, v in edges:
        reach[u][v] = True
    for k in range(n):
        for i in range(n):
            if reach[i][k]:
                for j in range(n):
                    if reach[k][j]:
                        reach[i][j] = True

    width = 0
    for mask in range(1, 1 << n):
        elems = [i for i in range(n) if (mask >> i) & 1]
        ok = True
        for ii in range(len(elems)):
            i = elems[ii]
            for jj in range(ii + 1, len(elems)):
                j = elems[jj]
                if reach[i][j] or reach[j][i]:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            width = max(width, len(elems))

    if width > width_limit:
        return 0

    labels = [i + 1 for i in range(n)]
    count = 0
    for perm in itertools.permutations(range(n)):
        pos = [0] * n
        for p, x in enumerate(perm):
            pos[x] = p
        ok = True
        for u, v in edges:
            if not pos[u] < pos[v]:
                ok = False
                break
        if not ok:
            continue
        x = 0
        depth = 0
        for elem in perm:
            x ^= labels[elem]
            depth = max(depth, bin(x).count('1'))
            if depth > xor_depth_limit:
                break
        if depth <= xor_depth_limit:
            count += 1
    return count

def gen_small(rng):
    return [
        (0, [], 0, 0),
        (0, [], 5, 5),
        (1, [], 1, 1),
        (1, [], 0, 1),
        (1, [], 1, 0),
        (2, [(0, 1)], 1, 2),
        (2, [(0, 1)], 1, 1),
        (2, [(0, 1)], 0, 2),
        (2, [], 2, 2),
        (2, [], 1, 2),
        (3, [(0, 1), (1, 2)], 1, 3),
        (3, [(0, 1), (0, 2)], 2, 2),
        (3, [], 3, 2),
        (3, [], 3, 1),
        (4, [(0, 1), (2, 3)], 2, 3),
        (4, [(0, 1), (2, 3)], 1, 3),
        (4, [(0, 1), (1, 2), (2, 3)], 1, 3),
        (4, [(0, 2), (1, 2)], 2, 2),
        (5, [(0, 1), (2, 3), (3, 4)], 2, 3),
        (5, [], 5, 3),
        (5, [], 5, 1),
        (6, [(0, 1), (2, 3), (4, 5)], 3, 3),
        (6, [(0, 1), (2, 3), (4, 5)], 2, 3),
        (6, [(0, 1), (1, 2), (3, 4), (4, 5)], 2, 3),
        (6, [], 6, 3),
        (6, [], 6, 0),
        (6, [(0, 2), (1, 2), (2, 4), (3, 4)], 3, 3),
        (5, [(0, 1), (1, 2), (2, 3), (3, 4)], 1, 4),
        (4, [(0, 1), (0, 2), (1, 3), (2, 3)], 2, 3),
        (3, [(0, 1), (1, 2), (0, 2)], 1, 2),
    ]

def gen_large(rng):
    pairs = [(0, 1), (2, 3), (4, 5), (6, 7), (8, 9), (10, 11), (12, 13)]
    return [
        (14, pairs, 7, 4),
        (14, pairs, 6, 4),
        (14, [], 14, 4),
    ]
