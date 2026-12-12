import math
import itertools
import collections
import string
import re
import fractions
import functools
import heapq
import bisect

SPEC = '''
tree_path_xor_parity_quantile_batch(trees, values, queries)

trees: list of trees. Each tree is a list of parent indices of length n_i.
parent[0] = -1. For j >= 1, 0 <= parent[j] < j. Node ids are local to each tree, 0..n_i-1.
values: list of lists of ints, same length as trees. values[i][j] is the value of node j in tree i.
prefix_xor(i, j) is the XOR of values[i][u] for u on the root-to-j path, including j.
parity(i, j) is prefix_xor(i, j) & 1.
subtree(i, u) is all nodes v in tree i whose root-to-v path passes through u, including u.

queries: list of tuples (tree_index, node_id, parity, k).
For each query, consider the multiset {prefix_xor(tree_index, v) : v in subtree(tree_index, node_id) and parity(tree_index, v) == parity}.
Return the kth smallest prefix_xor in that multiset, using 1-based k.
If k < 1 or k is larger than the multiset size, return -1.
Return a list of ints, one per query, in query order.

Limits: total nodes across all trees <= 100000, trees <= 100, queries <= 50000,
values are nonnegative ints < 2^16, k is between 0 and 1000.
A correct solution must handle the largest sizes in about a second.

Worked example:
trees = [[-1, 0, 0]]
values = [[5, 3, 6]]
prefix_xor values are node 0 = 5, node 1 = 5 ^ 3 = 6, node 2 = 5 ^ 6 = 3.
queries = [(0, 0, 0, 1), (0, 0, 1, 1), (0, 0, 1, 2), (0, 0, 0, 2), (0, 1, 0, 1)]
returns [6, 3, 5, -1, 6]
'''

ENTRY = "tree_path_xor_parity_quantile_batch"

def brute(trees, values, queries):
    prefix_all = []
    for parent, vals in zip(trees, values):
        n = len(parent)
        pref = [0] * n
        for j in range(n):
            if parent[j] == -1:
                pref[j] = vals[j]
            else:
                pref[j] = pref[parent[j]] ^ vals[j]
        prefix_all.append(pref)

    results = []
    for query in queries:
        t, u, parity, k = query
        parent = trees[t]
        pref = prefix_all[t]
        n = len(parent)
        children = [[] for _ in range(n)]
        for j in range(1, n):
            children[parent[j]].append(j)

        stack = [u]
        nodes = []
        while stack:
            v = stack.pop()
            nodes.append(v)
            stack.extend(children[v])

        arr = [pref[v] for v in nodes if (pref[v] & 1) == parity]
        if k < 1 or k > len(arr):
            results.append(-1)
        else:
            arr.sort()
            results.append(arr[k - 1])
    return results

def gen_small(rng):
    cases = [
        ([], [], []),
        ([[-1]], [[0]], [(0, 0, 0, 1)]),
        ([[-1]], [[7]], [(0, 0, 1, 1)]),
        ([[-1]], [[7]], [(0, 0, 0, 1)]),
        ([[-1]], [[9]], [(0, 0, 1, 2)]),
        ([[-1]], [[9]], [(0, 0, 1, 0)]),
        ([[-1]], [[5]], []),
        ([[-1, 0]], [[1, 1]], [(0, 0, 0, 1), (0, 0, 1, 1), (0, 1, 0, 1), (0, 1, 1, 1)]),
        ([[-1, 0, 0]], [[5, 3, 3]], [(0, 0, 0, 1), (0, 0, 0, 2), (0, 0, 1, 1), (0, 0, 1, 2)]),
        ([[-1, 0, 1]], [[1, 2, 4]], [(0, 0, 1, 1), (0, 0, 1, 2), (0, 0, 1, 3), (0, 0, 0, 1)]),
        ([[-1, 0]], [[0, 131071]], [(0, 0, 0, 1), (0, 0, 1, 1), (0, 1, 1, 1), (0, 1, 0, 1)]),
    ]
    for _ in range(20):
        n = rng.randint(1, 5)
        parent = [-1] + [rng.randrange(j) for j in range(1, n)]
        vals = [rng.randint(0, 7) for _ in range(n)]
        queries = []
        for _ in range(rng.randint(1, 3)):
            u = rng.randrange(n)
            parity = rng.randint(0, 1)
            k = rng.randint(1, 3)
            queries.append((0, u, parity, k))
        cases.append(([parent], [vals], queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        trees = []
        values = []
        for _ in range(100):
            n = 1000
            parent = [-1] + [rng.randrange(j) for j in range(1, n)]
            vals = [rng.randint(0, 65535) for _ in range(n)]
            trees.append(parent)
            values.append(vals)
        queries = []
        for _ in range(50000):
            t = rng.randrange(100)
            u = rng.randrange(1000)
            parity = rng.randint(0, 1)
            k = rng.randint(1, 20)
            queries.append((t, u, parity, k))
        cases.append((trees, values, queries))
    return cases
