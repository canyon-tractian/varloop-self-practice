import random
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
sparse_boundary_xor_enumeration_batch(n, edges, labels, queries, k)

You are given a sparse undirected graph on vertices 0..n-1 and a 4-bit label for every vertex.
edges is a list of [u, v] undirected edges. labels is a list of n integers, each in 0..15.
queries is a list of vertex indices. k is a nonnegative integer.

For a vertex v, let N(v) be its neighbor set. A boundary xor of v is the xor of labels of any nonempty subset of N(v).
The xor order compares boundary xors by integer value, equivalently by their 4-bit binary strings.

Return a list with one entry per query, in query order. Each entry is the list of up to k distinct boundary xors of that query vertex, sorted in xor order. If k is 0 or there are fewer than k distinct boundary xors, return all available values.

Input limits: n up to 25000, m up to 75000, queries up to 250, k up to 16, vertex degree up to 32, labels in 0..15. A correct solution must handle the largest cases in about one second. Do not enumerate all subsets of a high-degree vertex.

Worked example:
n=3, edges=[[0,1],[0,2]], labels=[1,2,3], queries=[0], k=3.
Neighbors of 0 have labels 1 and 2. Nonempty subset xors are 1, 2, and 1 xor 2 = 3.
Return [[1, 2, 3]].
'''

ENTRY = "sparse_boundary_xor_enumeration_batch"

def brute(n, edges, labels, queries, k):
    adj = [[] for _ in range(n)]
    for e in edges:
        u, v = e
        adj[u].append(v)
        adj[v].append(u)

    out = []
    for q in queries:
        neigh = [labels[u] for u in adj[q]]
        vals = set()
        size = len(neigh)
        for mask in range(1, 1 << size):
            x = 0
            for i in range(size):
                if (mask >> i) & 1:
                    x ^= neigh[i]
            vals.add(x)
        out.append(sorted(vals)[:k])
    return out

def gen_small(rng):
    tuples = [
        (0, [], [], [], 0),
        (1, [], [9], [0], 5),
        (2, [[0, 1]], [7, 7], [0, 1], 1),
        (3, [[0, 1], [0, 2]], [1, 2, 3], [0], 4),
        (3, [[0, 1], [0, 2]], [1, 1, 1], [0], 2),
        (4, [[0, 1], [0, 2], [0, 3]], [1, 2, 4, 8], [0], 16),
        (5, [[0, 1], [1, 2], [2, 3], [3, 0]], [3, 5, 6, 9], [0, 2], 3),
        (6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 0]], [0, 0, 0, 0, 0, 0], [0, 5], 2),
        (4, [[0, 1], [0, 2], [1, 2]], [15, 15, 15], [0, 1, 2], 1),
        (5, [[0, 1], [0, 2], [0, 3], [0, 4]], [8, 8, 8, 8], [0], 2),
        (7, [[0, 1], [0, 2], [0, 3], [0, 4], [0, 5], [0, 6]], [1, 2, 4, 8, 1, 2, 4], [0], 16),
        (3, [[0, 1], [1, 2]], [5, 6, 7], [1], 0),
    ]
    for _ in range(20):
        n = rng.randint(1, 6)
        edge_set = set()
        for u in range(n):
            for v in range(u + 1, n):
                if rng.random() < 0.35:
                    edge_set.add((u, v))
        edges = [[u, v] for u, v in edge_set]
        labels = [rng.randint(0, 3) for _ in range(n)]
        queries = [rng.randint(0, n - 1) for _ in range(rng.randint(1, 3))]
        k = rng.randint(0, 4)
        tuples.append((n, edges, labels, queries, k))
    return tuples

def gen_large(rng):
    specs = [
        (20000, 60000, 200, 4, 30),
        (15000, 45000, 150, 7, 28),
        (25000, 75000, 250, 3, 32),
    ]
    out = []
    for n, m, q_count, k, center_degree in specs:
        edge_set = set()
        for v in range(1, center_degree + 1):
            edge_set.add((0, v))
        while len(edge_set) < m:
            u = rng.randint(1, n - 1)
            v = rng.randint(1, n - 1)
            if u == v:
                continue
            if u > v:
                u, v = v, u
            edge_set.add((u, v))
        edges = [[u, v] for u, v in edge_set]
        labels = [rng.randint(0, 15) for _ in range(n)]
        half = q_count // 2
        queries = [0] * half + [rng.randint(0, n - 1) for _ in range(q_count - half)]
        out.append((n, edges, labels, queries, k))
    return out
