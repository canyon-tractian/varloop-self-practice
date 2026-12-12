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
xor_trie_kth_nearest_audit(trie, query, k)

A binary trie is represented as a nested dictionary. A node is a dictionary whose only possible keys are "0" and "1"; a missing key means that child does not exist. The root is the argument trie; None denotes an empty trie. Every node, including the root, is a node.

For a node at path bits b_1...b_d (empty path for the root), its integer value is int(''.join(map(str, path)), 2), i.e. the path bits read as a binary number with leading zeros allowed. The xor distance from query to that node is query ^ value.

Return the value of the kth node when all nodes are ordered by (distance, value) ascending. If k is not an integer or is outside 1..(number of nodes), return None. Nodes with the same distance and value are indistinguishable for the returned value.

Limits: number of nodes at most 150000; depth at most 24; 0 <= query <= 2**24 - 1; k is an integer. A solution must handle the largest sizes in about a second.

Worked example: trie = {"0": {"0": {}, "1": {}}, "1": {"0": {}}}, query = 1, k = 2 returns 0. The five nodes have values 0, 0, 0, 1, 2 and distances 1, 1, 1, 0, 3; ordered by (distance, value) they are (0, 1), (1, 0), (1, 0), (1, 0), (3, 2), so the second node has value 0.
'''

ENTRY = "xor_trie_kth_nearest_audit"

def brute(trie, query, k):
    nodes = []

    def rec(node, path):
        value = 0
        for bit in path:
            value = (value << 1) | bit
        nodes.append((query ^ value, value))
        for bit in (0, 1):
            child = node.get(str(bit))
            if child is not None:
                rec(child, path + (bit,))

    if trie is not None:
        rec(trie, ())

    if not isinstance(k, int) or isinstance(k, bool):
        return None
    if k < 1 or k > len(nodes):
        return None

    remaining = list(nodes)
    best = None
    for _ in range(k):
        best_index = 0
        best_item = remaining[0]
        for i in range(1, len(remaining)):
            if remaining[i] < best_item:
                best_item = remaining[i]
                best_index = i
        best = remaining.pop(best_index)
    return best[1]

def gen_small(rng):
    return [
        (None, 0, 1),
        ({}, 0, 1),
        ({}, 5, 1),
        ({}, 5, 2),
        ({}, 5, 0),
        ({"0": {}}, 3, 1),
        ({"0": {}}, 3, 2),
        ({"1": {}}, 0, 1),
        ({"1": {}}, 0, 2),
        ({"1": {}}, 1, 1),
        ({"0": {"0": {}}}, 0, 3),
        ({"0": {"1": {}}}, 0, 3),
        ({"1": {"0": {}}}, 0, 3),
        ({"1": {"1": {}}}, 0, 3),
        ({"0": {"0": {}, "1": {}}, "1": {"0": {}}}, 1, 1),
        ({"0": {"0": {}, "1": {}}, "1": {"0": {}}}, 1, 2),
        ({"0": {"0": {}, "1": {}}, "1": {"0": {}}}, 1, 5),
        ({"0": {"0": {}, "1": {}}, "1": {"0": {}}}, 1, 6),
        ({"1": {"1": {"1": {}}}}, 0, 4),
        ({"0": {"1": {"0": {}}}}, 0, 4),
        ({"0": {"1": {"1": {}}}}, 0, 4),
        ({"1": {"0": {"1": {}}}}, 0, 4),
        ({"1": {"1": {"0": {}}}}, 0, 4),
        ({"0": {"0": {"0": {}}}}, 7, 4),
        ({"1": {"0": {"0": {}}}}, 9, 4),
        ({"0": {"1": {"1": {}}}}, 15, 4),
        ({"1": {"1": {"1": {}}}}, 15, 4),
        ({"0": {"0": {"1": {}}}}, 4, 4),
        ({"1": {"0": {"1": {}}}}, 4, 4),
        ({"0": {"1": {"0": {}}}}, 4, 4),
    ]

def gen_large(rng):
    depth = 16
    trie = {}
    current = [trie]
    for _ in range(depth):
        nxt = []
        for node in current:
            left = {}
            right = {}
            node["0"] = left
            node["1"] = right
            nxt.append(left)
            nxt.append(right)
        current = nxt
    n = (1 << (depth + 1)) - 1
    return [
        (trie, 0, 1),
        (trie, (1 << 24) - 1, n),
        (trie, 123456, n // 2),
    ]
