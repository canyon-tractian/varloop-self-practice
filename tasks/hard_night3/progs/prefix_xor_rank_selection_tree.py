import random

SPEC = '''
prefix_xor_rank_selection_tree(s, queries)

s is a binary string of length n (0 <= n <= 100000), consisting only of '0' and '1'.
For each prefix length p from 0 to n, define key(p) as the bitwise XOR of ord(s[j]) for j = 0, ..., p-1; key(0) = 0.
Each query is a tuple (i, k), where 0 <= i <= n and 1 <= k <= n - i + 1.
For query (i, k), consider prefix positions p with i <= p <= n. Sort those positions by key(p) in ascending order; ties are broken by smaller p first. Return the p that is kth in that sorted order.
Return a list of integers, one answer per query, in the same order as queries.

Limits: n <= 100000, number of queries <= 100000. A correct solution must finish all three large generated cases in about a second.
Worked example: s = "00", queries = [(0, 1), (0, 2), (0, 3), (1, 1)].
Keys are key(0)=0, key(1)=48, key(2)=0.
Answers: (0,1)->0, (0,2)->2, (0,3)->1, (1,1)->2.
Return [0, 2, 1, 2].
'''

ENTRY = "prefix_xor_rank_selection_tree"


def brute(s, queries):
    n = len(s)
    keys = [0] * (n + 1)
    acc = 0
    for idx, ch in enumerate(s, start=1):
        acc ^= ord(ch)
        keys[idx] = acc
    answers = []
    for i, k in queries:
        items = [(keys[p], p) for p in range(i, n + 1)]
        items.sort(key=lambda item: (item[0], item[1]))
        answers.append(items[k - 1][1])
    return answers


def _random_queries(rng, n, q):
    queries = []
    for _ in range(q):
        i = rng.randint(0, n)
        k = rng.randint(1, n - i + 1)
        queries.append((i, k))
    return queries


def gen_small(rng):
    cases = [
        ("", [(0, 1)]),
        ("0", [(0, 1), (0, 2), (1, 1)]),
        ("1", [(0, 1), (0, 2), (1, 1)]),
        ("00", [(0, 1), (0, 2), (0, 3), (1, 1), (1, 2), (2, 1)]),
        ("111", [(0, 1), (0, 2), (0, 3), (0, 4), (2, 1), (2, 2), (3, 1)]),
        ("01", [(0, 1), (0, 2), (0, 3), (1, 1), (1, 2), (2, 1)]),
        ("10", [(0, 1), (0, 2), (0, 3), (1, 1), (1, 2), (2, 1)]),
        ("000", [(0, 1), (0, 2), (0, 3), (0, 4), (1, 1), (1, 2), (1, 3), (3, 1)]),
    ]
    while len(cases) < 28:
        n = rng.randint(0, 6)
        s = "".join(rng.choice("01") for _ in range(n))
        q = rng.randint(0, 5)
        cases.append((s, _random_queries(rng, n, q)))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        s = "".join(rng.choice("01") for _ in range(n))
        queries = _random_queries(rng, n, 100000)
        cases.append((s, queries))
    return cases
