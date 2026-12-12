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
minimum_edits_with_block_swaps_and_mismatches(s, t)

Transform string s into string t using only these operations, each costing 1:
- substitution: replace one character with another character from the alphabet;
- insertion: insert one alphabet character at any position;
- deletion: delete one character;
- adjacent block swap: find two adjacent blocks in the current string and swap their contents.

A block is a maximal run of identical characters in the current string. The alphabet is the set of characters appearing in s or t. Block swaps preserve total length and cost 1.

Return the minimum total cost of a sequence of operations transforming s into t.

Input size limits: |s| and |t| are at most 80 characters, and the alphabet has at most 3 characters. The solution must handle the largest sizes in about a second.

Worked example:
minimum_edits_with_block_swaps_and_mismatches("ab", "ba") == 1
because swapping the two adjacent blocks "a" and "b" turns "ab" into "ba".
'''

ENTRY = "minimum_edits_with_block_swaps_and_mismatches"

def brute(s, t):
    from collections import deque

    alphabet = sorted(set(s) | set(t))
    if s == t:
        return 0
    if not alphabet:
        return -1

    max_len = max(len(s), len(t))
    dist = {s: 0}
    q = deque([s])

    while q:
        cur = q.popleft()
        d = dist[cur]
        if cur == t:
            return d

        neighbors = []

        for i, ch in enumerate(cur):
            for c in alphabet:
                if c != ch:
                    neighbors.append(cur[:i] + c + cur[i + 1:])

        for p in range(len(cur) + 1):
            for c in alphabet:
                neighbors.append(cur[:p] + c + cur[p:])

        for i in range(len(cur)):
            neighbors.append(cur[:i] + cur[i + 1:])

        runs = []
        i = 0
        while i < len(cur):
            j = i
            while j < len(cur) and cur[j] == cur[i]:
                j += 1
            runs.append((cur[i], j - i))
            i = j

        for k in range(len(runs) - 1):
            new_runs = runs.copy()
            new_runs[k], new_runs[k + 1] = new_runs[k + 1], new_runs[k]
            neighbors.append("".join(ch * length for ch, length in new_runs))

        for nb in neighbors:
            if len(nb) <= max_len and nb not in dist:
                dist[nb] = d + 1
                q.append(nb)

    return -1

def gen_small(rng):
    tuples = [
        ("", ""),
        ("", "a"),
        ("a", ""),
        ("a", "a"),
        ("a", "b"),
        ("b", "a"),
        ("ab", "ba"),
        ("ab", "ab"),
        ("ba", "ab"),
        ("ba", "ba"),
        ("aa", "aa"),
        ("aa", "ab"),
        ("aa", "ba"),
        ("ab", "aa"),
        ("ab", "bb"),
        ("aab", "aba"),
        ("aab", "aab"),
        ("aba", "aab"),
        ("aaa", "aab"),
        ("aab", "aaa"),
        ("ab", "aab"),
        ("aab", "ab"),
        ("aa", "aaa"),
        ("aaa", "aa"),
        ("bb", "ab"),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 4)
        m = rng.randint(0, 4)
        s = "".join(rng.choice("ab") for _ in range(n))
        t = "".join(rng.choice("ab") for _ in range(m))
        tuples.append((s, t))
    return tuples

def gen_large(rng):
    return [
        (
            "".join(rng.choice("ab") for _ in range(80)),
            "".join(rng.choice("ab") for _ in range(80)),
        )
        for _ in range(3)
    ]
