import random
import math

SPEC = '''
rank_compressed_union_find_query: Maintain rank-compressed disjoint sets under offline unions and rank queries, answering compressed rank of an element after each query.

Function signature:
    rank_compressed_union_find_query(n, ops)

Input:
    n: number of elements, indexed 0 through n - 1.
    ops: list of operations in order. Each operation is one of:
        ('union', a, b): merge the disjoint sets containing a and b.
        ('query', x): ask for the compressed rank of element x.

Definitions:
    Initially every element is its own set.
    For a set S, size(S) = |S|.
    rank(S) = floor(log2(size(S))), computed as the largest integer r such that 2^r <= size(S).
        size 1 -> rank 0
        size 2-3 -> rank 1
        size 4-7 -> rank 2
        size 8-15 -> rank 3
    The compressed rank of element x is rank(set containing x).

Return value:
    A list of integers, one per ('query', x) operation, in the order the queries appear.

Rules:
    All indices are valid.
    Unions may merge sets of equal size or different sizes.
    Queries are answered after all previous operations have been applied.
    Do not modify the input lists.

Input limits:
    1 <= n <= 60000
    0 <= len(ops) <= 180000
    The solution must handle the largest inputs in about one second.

Worked example:
    n = 4
    ops = [('union', 0, 1), ('union', 2, 3), ('query', 0), ('union', 0, 2), ('query', 3)]
    After the first two unions, {0,1} and {2,3} exist.
    query 0 asks for rank({0,1}) = 1.
    The union merges {0,1} and {2,3} into a set of size 4.
    query 3 asks for rank({0,1,2,3}) = 2.
    Return [1, 2].
'''

ENTRY = "rank_compressed_union_find_query"


def brute(n, ops):
    parent = list(range(n))
    size = [1] * n

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    def rank_of_size(s):
        r = 0
        while (1 << (r + 1)) <= s:
            r += 1
        return r

    out = []
    for op in ops:
        if op[0] == 'union':
            _, a, b = op
            ra = find(a)
            rb = find(b)
            if ra != rb:
                parent[rb] = ra
                size[ra] += size[rb]
        else:
            _, x = op
            out.append(rank_of_size(size[find(x)]))
    return out


def gen_small(rng):
    cases = [
        (1, []),
        (1, [('query', 0)]),
        (2, [('query', 0), ('query', 1)]),
        (2, [('union', 0, 1), ('query', 0), ('query', 1)]),
        (3, [('union', 0, 1), ('query', 0)]),
        (3, [('union', 0, 1), ('union', 0, 2), ('query', 2)]),
        (4, [('union', 0, 1), ('union', 2, 3), ('union', 0, 2), ('query', 3)]),
        (7, [('union', 0, 1), ('union', 2, 3), ('union', 4, 5), ('union', 0, 2), ('union', 4, 6), ('union', 0, 4), ('query', 6)]),
        (8, [('union', 0, 1), ('union', 2, 3), ('union', 4, 5), ('union', 6, 7), ('union', 0, 2), ('union', 4, 6), ('union', 0, 4), ('query', 7)]),
        (5, [('union', 0, 1), ('union', 2, 3), ('union', 0, 2), ('query', 4)]),
        (1, [('union', 0, 0), ('query', 0)]),
        (4, [('union', 0, 0), ('query', 0)]),
        (6, [('union', 0, 1), ('union', 2, 3), ('union', 4, 5), ('query', 0), ('query', 5)]),
        (8, [('union', 0, 1), ('union', 2, 3), ('union', 4, 5), ('union', 6, 7), ('query', 0), ('query', 7)]),
        (10, [('union', 0, 1), ('union', 2, 3), ('union', 4, 5), ('union', 6, 7), ('union', 8, 9), ('query', 9)]),
        (9, [('union', 0, 1), ('union', 2, 3), ('union', 4, 5), ('union', 6, 7), ('union', 0, 2), ('union', 4, 6), ('union', 0, 4), ('query', 8)]),
        (16, [('union', 0, 1), ('union', 2, 3), ('union', 4, 5), ('union', 6, 7), ('union', 8, 9), ('union', 10, 11), ('union', 12, 13), ('union', 14, 15), ('query', 15)]),
        (16, [('union', 0, 1), ('union', 2, 3), ('union', 4, 5), ('union', 6, 7), ('union', 8, 9), ('union', 10, 11), ('union', 12, 13), ('union', 14, 15), ('union', 0, 2), ('union', 4, 6), ('union', 8, 10), ('union', 12, 14), ('union', 0, 4), ('union', 8, 12), ('union', 0, 8), ('query', 15)]),
    ]

    while len(cases) < 30:
        n = rng.randint(1, 8)
        m = rng.randint(0, 12)
        ops = []
        for _ in range(m):
            if rng.random() < 0.55:
                ops.append(('union', rng.randint(0, n - 1), rng.randint(0, n - 1)))
            else:
                ops.append(('query', rng.randint(0, n - 1)))
        cases.append((n, ops))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 60000
        m = 180000
        ops = []
        for _ in range(m):
            if rng.random() < 0.6:
                ops.append(('union', rng.randint(0, n - 1), rng.randint(0, n - 1)))
            else:
                ops.append(('query', rng.randint(0, n - 1)))
        cases.append((n, ops))
    return cases
