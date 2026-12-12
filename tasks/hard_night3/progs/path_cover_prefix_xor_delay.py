```python
import random

SPEC = '''
path_cover_prefix_xor_delay(n, edges, xor_values, delays, caps)

You are given a directed acyclic graph on nodes 0..n-1. edges is a list of [u, v] with 0 <= u < v < n. xor_values, delays, and caps are lists of length n.

For a path P, a nonempty sequence of distinct nodes following edges:
- xor_value(P) = xor of xor_values[i] for i in P.
- delay(P) = max(delays[i] for i in P).
- cap_min(P) = min(caps[i] for i in P).
P is valid iff xor_value(P) != 0 and delay(P) <= cap_min(P).

A path cover partitions all n nodes into valid paths. Among all path covers, minimize the number of paths; among those, minimize the sum of delay(P) over the paths. Return (number_of_paths, total_delay). If no valid path cover exists, return (-1, -1).

Input limits: 0 <= n <= 120; edges are valid DAG edges with u < v; xor_values are nonnegative integers; delays and caps are nonnegative integers. The largest instances may have about n*(n-1)/2 edges. A solution must handle n = 120 in about one second.

Worked example: n = 3, edges = [[0, 1], [1, 2], [0, 2]], xor_values = [1, 1, 1], delays = [1, 1, 1], caps = [1, 1, 1]. The path [0, 1, 2] has xor 1 ^ 1 ^ 1 = 1, delay 1, and cap_min 1, so it is valid and covers all nodes. Return (1, 1).
'''

ENTRY = "path_cover_prefix_xor_delay"


def brute(n, edges, xor_values, delays, caps):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
    for lst in adj:
        lst.sort()

    def all_paths_from(start, used):
        result = []

        def rec(node, path):
            result.append(tuple(path))
            for nxt in adj[node]:
                if not used[nxt]:
                    used[nxt] = True
                    rec(nxt, path + [nxt])
                    used[nxt] = False

        rec(start, [start])
        return result

    def valid(path):
        x = 0
        d = 0
        c = None
        for i in path:
            x ^= xor_values[i]
            if delays[i] > d:
                d = delays[i]
            if c is None or caps[i] < c:
                c = caps[i]
        return x != 0 and d <= c

    def path_delay(path):
        return max(delays[i] for i in path)

    best = [None]

    def rec(used, paths):
        s = -1
        for i in range(n):
            if not used[i]:
                s = i
                break
        if s == -1:
            total = sum(path_delay(p) for p in paths)
            obj = (len(paths), total)
            if best[0] is None or obj < best[0]:
                best[0] = obj
            return

        for path in all_paths_from(s, used):
            if not valid(path):
                continue
            for i in path:
                used[i] = True
            rec(used, paths + [path])
            for i in path:
                used[i] = False

    used = [False] * n
    rec(used, [])
    if best[0] is None:
        return (-1, -1)
    return best[0]


def gen_small(rng):
    cases = [
        (0, [], [], [], []),
        (1, [], [1], [0], [0]),
        (1, [], [0], [0], [9]),
        (1, [], [1], [3], [2]),
        (2, [[0, 1]], [1, 1], [1, 1], [1, 1]),
        (2, [[0, 1]], [1, 0], [1, 1], [1, 1]),
        (2, [[0, 1]], [0, 0], [0, 0], [5, 5]),
        (3, [[0, 1], [1, 2], [0, 2]], [1, 1, 1], [1, 1, 1], [1, 1, 1]),
        (3, [[0, 1], [1, 2]], [1, 1, 1], [0, 0, 0], [0, 0, 0]),
        (3, [[0, 1], [1, 2]], [1, 1, 0], [2, 2, 2], [1, 1, 1]),
        (4, [[0, 1], [1, 2], [2, 3], [0, 2], [1, 3]], [1, 0, 1, 0], [1, 2, 1, 2], [2, 1, 2, 1]),
        (4, [[0, 1], [0, 2], [1, 3], [2, 3]], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]),
    ]

    while len(cases) < 30:
        n = rng.randint(0, 5)
        edges = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.35:
                    edges.append([i, j])
        xor_values = [rng.randint(0, 1) for _ in range(n)]
        delays = [rng.randint(0, 2) for _ in range(n)]
        caps = [rng.randint(0, 2) for _ in range(n)]
        cases.append((n, edges, xor_values, delays, caps))

    return cases[:30]


def gen_large(rng):
    def