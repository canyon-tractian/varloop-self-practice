import math
import random

SPEC = '''
heavy_light_prefix_gcd_batch(n, parent, values, queries)

You are given a forest of n nodes numbered 0..n-1. parent[i] is the parent of node i, or -1 for a root. Nodes are acyclic and every node has a unique root-to-node path. values[i] is a positive integer weight of node i.

Queries are tuples (op, node, k), where op is either "min" or "gcd", node is a valid node, and 1 <= k <= depth(node)+1, where depth(node) is the number of edges from the root to node. The query asks for the minimum value, or the greatest common divisor, of the first k nodes on the root-to-node path (root first).

Return a list of answers in the same order as queries. For "min", return the smallest value among those k nodes. For "gcd", return the gcd of those k values.

Limits: n <= 200000, len(queries) <= 200000, 1 <= values[i] <= 10^9, and k is between 1 and depth(node)+1. The solution must handle the largest sizes in about one second.

Worked example:
n = 4
parent = [-1, 0, 0, 1]
values = [12, 18, 30, 6]
queries = [("min", 3, 2), ("gcd", 3, 3), ("min", 2, 1)]
The root-to-node-3 path is 0-1-3 with values 12, 18, 6.
Answers: min(12, 18) = 12; gcd(12, 18, 6) = 6; min(12) = 12.
Return [12, 6, 12].
'''

ENTRY = "heavy_light_prefix_gcd_batch"


def brute(n, parent, values, queries):
    depth = [0] * n
    for i in range(n):
        d = 0
        j = i
        while parent[j] != -1:
            j = parent[j]
            d += 1
        depth[i] = d

    answers = []
    for op, node, k in queries:
        path = []
        j = node
        while j != -1:
            path.append(j)
            j = parent[j]
        path.reverse()
        vals = [values[i] for i in path[:k]]
        if op == "min":
            answers.append(min(vals))
        elif op == "gcd":
            ans = 0
            for v in vals:
                ans = math.gcd(ans, v)
            answers.append(ans)
        else:
            raise ValueError("unknown op")
    return answers


def gen_small(rng):
    cases = [
        (1, [-1], [7], [("min", 0, 1), ("gcd", 0, 1)]),
        (2, [-1, 0], [5, 10], [("min", 1, 1), ("gcd", 1, 2)]),
        (3, [-1, 0, 0], [4, 4, 4], [("min", 2, 2), ("gcd", 2, 2)]),
        (4, [-1, 0, 0, 1], [12, 18, 30, 6], [("min", 3, 2), ("gcd", 3, 3), ("min", 2, 1)]),
        (5, [-1, 0, 1, 2, 3], [2, 4, 8, 16, 32], [("gcd", 4, 5), ("min", 4, 5)]),
        (6, [-1, -1, 0, 0, 2, 3], [9, 15, 6, 10, 3, 5], [("min", 5, 3), ("gcd", 5, 3)]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 8)
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randrange(i)
        values = [rng.choice([1, 2, 3, 4, 6, 7, 9, 12]) for _ in range(n)]
        depth = [0] * n
        for i in range(n):
            if parent[i] != -1:
                depth[i] = depth[parent[i]] + 1
        queries = []
        for _ in range(rng.randint(1, 5)):
            node = rng.randrange(n)
            k = rng.randint(1, depth[node] + 1)
            op = rng.choice(["min", "gcd"])
            queries.append((op, node, k))
        cases.append((n, parent, values, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        parent = [-1] * n
        for i in range(1, n):
            parent[i] = rng.randrange(i)
        values = [rng.randint(1, 10 ** 9) for _ in range(n)]
        depth = [0] * n
        for i in range(n):
            if parent[i] != -1:
                depth[i] = depth[parent[i]] + 1
        queries = []
        for _ in range(200000):
            node = rng.randrange(n)
            k = rng.randint(1, depth[node] + 1)
            op = rng.choice(["min", "gcd"])
            queries.append((op, node, k))
        cases.append((n, parent, values, queries))
    return cases
