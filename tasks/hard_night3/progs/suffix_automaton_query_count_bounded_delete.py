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

SPEC = r'''
suffix_automaton_query_count_bounded_delete(streams, queries)

All strings are binary strings over {'0', '1'}.

For a query tuple (stream_index, pattern, max_deletes, max_xor_weight):
- Let s be streams[stream_index].
- A substring q of s is valid iff:
  1. q is a subsequence of pattern: every character of q appears in pattern in the same relative order.
  2. Bounded deletes: len(pattern) - len(q) <= max_deletes.
  3. Bounded xor weight: the xor weight of q, defined as the number of '1' characters in q, is <= max_xor_weight.
- The query answer is the number of distinct valid substrings q of s, not the number of occurrences.

Return a list of integers, one per query, in the same order as queries.

Input limits:
- streams has 1 to 5 strings.
- Each stream length is 0 to 20000; total stream length is at most 50000.
- queries has 1 to 50 tuples.
- pattern length is 0 to 200.
- max_deletes is 0 to 20.
- max_xor_weight is 0 to 30.
- stream_index is valid.
- The solution must handle the largest inputs in about one second.

Worked example:
streams = ["00101"]
queries = [(0, "101", 1, 1)]
Return [2].
The valid distinct substrings are "01" and "10".
'''

ENTRY = "suffix_automaton_query_count_bounded_delete"


def _is_subsequence(q, p):
    it = iter(p)
    return all(ch in it for ch in q)


def brute(streams, queries):
    answers = []
    for query in queries:
        stream_index, pattern, max_deletes, max_xor_weight = query
        s = streams[stream_index]
        n = len(s)
        distinct = set()
        for i in range(n):
            for j in range(i + 1, n + 1):
                distinct.add(s[i:j])
        count = 0
        for q in distinct:
            if len(q) > len(pattern):
                continue
            if len(pattern) - len(q) > max_deletes:
                continue
            if q.count('1') > max_xor_weight:
                continue
            if not _is_subsequence(q, pattern):
                continue
            count += 1
        answers.append(count)
    return answers


def gen_small(rng):
    tuples = [
        ([""], [(0, "", 0, 0)]),
        (["0"], [(0, "0", 0, 0)]),
        (["1"], [(0, "1", 0, 1)]),
        (["01"], [(0, "01", 0, 1)]),
        (["01"], [(0, "10", 1, 1)]),
        (["00101"], [(0, "101", 1, 1)]),
        (["010"], [(0, "01", 1, 1)]),
        (["11"], [(0, "11", 0, 0)]),
        (["00"], [(0, "01", 1, 0)]),
        (["10"], [(0, "01", 1, 1)]),
        (["101"], [(0, "101", 0, 2)]),
        (["101"], [(0, "101", 1, 1)]),
        (["00101"], [(0, "001", 0, 1)]),
        (["00101"], [(0, "001", 2, 1)]),
        (["0101"], [(0, "01", 2, 2)]),
        (["0101"], [(0, "10", 2, 1)]),
        (["000"], [(0, "00", 0, 0)]),
        (["111"], [(0, "11", 1, 2)]),
        (["010"], [(0, "010", 0, 1)]),
        (["010"], [(0, "010", 1, 0)]),
        (["00101"], [(0, "101", 2, 2)]),
        (["00101"], [(0, "101", 0, 2)]),
        (["00101"], [(0, "101", 1, 0)]),
        (["00101"], [(0, "01", 1, 1)]),
        (["00101"], [(0, "10", 1, 1)]),
    ]
    while len(tuples) < 30:
        stream_len = rng.randint(0, 5)
        s = ''.join(rng.choice('01') for _ in range(stream_len))
        pattern_len = rng.randint(0, 4)
        p = ''.join(rng.choice('01') for _ in range(pattern_len))
        queries = []
        for _ in range(rng.randint(1, 3)):
            queries.append((0, p, rng.randint(0, 2), rng.randint(0, 2)))
        tuples.append(([s], queries))
    return tuples


def gen_large(rng):
    streams_list = []
    for _ in range(2):
        length = 20000 if len(streams_list) == 0 else 10000
        streams_list.append(''.join(rng.choice('01') for _ in range(length)))
    tuples = []
    for _ in range(3):
        queries = []
        for _ in range(30):
            pattern = ''.join(rng.choice('01') for _ in range(120))
            queries.append((rng.randint(0, 1), pattern, rng.randint(0, 8), rng.randint(0, 15)))
        tuples.append((streams_list, queries))
    return tuples
