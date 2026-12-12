SPEC = '''
bitset_trie_range_min_popcount_after_next_clears

Signature:
    bitset_trie_range_min_popcount_after_next_clears(bits, clears, queries)

Input:
    bits: string of length N, each character '0' or '1'. Position 0 is the leftmost bit.
    clears: list of inclusive integer pairs (l, r), 0 <= l <= r < N. They are applied in the given order.
            Each operation sets every bit in positions [l, r] to '0'.
    queries: list of pairs (p, k), where 0 <= p <= N and 1 <= k <= N + 1.

Meaning of a query:
    After all clear operations have been applied, look only at the prefix positions [0, p).
    Count set bits ('1') in that prefix from left to right.
    If there are at least k set bits, answer the 0-based position of the kth set bit.
    Otherwise answer -1.

Return value:
    A list of integers, one answer per query, in the same order as queries.

Limits:
    0 <= N <= 180000
    len(clears) <= 160000
    len(queries) <= 160000
    The solution must handle the largest sizes in about one second.

Worked example:
    bits = "1011"
    clears = [(1, 2)]
    queries = [(4, 1), (4, 2), (4, 3), (2, 1), (2, 2)]

    After clearing positions 1 and 2, bits becomes "1001".
    Answers:
        p=4, k=1 -> 0
        p=4, k=2 -> 3
        p=4, k=3 -> -1
        p=2, k=1 -> 0
        p=2, k=2 -> -1

    Return [0, 3, -1, 0, -1].
'''

ENTRY = "bitset_trie_range_min_popcount_after_next_clears"


def brute(bits, clears, queries):
    a = [1 if ch == '1' else 0 for ch in bits]
    for l, r in clears:
        for i in range(l, r + 1):
            a[i] = 0
    answers = []
    for p, k in queries:
        seen = 0
        found = -1
        for i in range(p):
            if a[i]:
                seen += 1
                if seen == k:
                    found = i
                    break
        answers.append(found)
    return answers


def gen_small(rng):
    cases = [
        ("", [], []),
        ("0", [], [(1, 1)]),
        ("1", [], [(1, 1)]),
        ("1", [], [(1, 2)]),
        ("10", [], [(2, 1), (2, 2)]),
        ("11", [], [(2, 1), (2, 2), (2, 3)]),
        ("101", [], [(3, 1), (3, 2), (3, 3)]),
        ("111", [(0, 2)], [(3, 1), (3, 2), (3, 3)]),
        ("111", [(0, 1)], [(3, 1), (3, 2), (3, 3)]),
        ("111", [(1, 1)], [(3, 1), (3, 2), (3, 3)]),
        ("101", [(0, 2)], [(3, 1)]),
        ("101", [(1, 1)], [(3, 1), (3, 2)]),
        ("110", [(0, 1), (1, 2)], [(3, 1)]),
        ("110", [(0, 0)], [(3, 1), (3, 2)]),
        ("110", [(2, 2)], [(3, 1), (3, 2)]),
        ("1010", [(0, 3)], [(4, 1)]),
        ("1010", [(0, 1)], [(4, 1), (4, 2)]),
        ("1010", [(2, 3)], [(4, 1), (4, 2)]),
        ("1010", [(0, 0), (2, 2)], [(4, 1)]),
        ("1111", [(0, 3)], [(4, 1)]),
        ("1111", [(1, 2)], [(4, 1), (4, 2), (4, 3), (4, 4)]),
        ("1111", [(0, 0), (3, 3)], [(4, 1), (4, 2)]),
        ("1111", [(0, 3), (0, 3)], [(4, 1)]),
        ("1111", [(0, 3)], [(0, 1)]),
        ("1111", [], [(0, 1), (4, 1), (4, 4), (4, 5)]),
    ]
    for _ in range(15):
        n = rng.randint(0, 12)
        bits = ''.join('1' if rng.random() < 0.5 else '0' for _ in range(n))
        clears = []
        for _ in range(rng.randint(0, 4)):
            if n:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                clears.append((l, r))
        queries = []
        for _ in range(rng.randint(0, 5)):
            p = rng.randint(0, n)
            k = rng.randint(1, n + 1)
            queries.append((p, k))
        cases.append((bits, clears, queries))
    return cases


def gen_large(rng):
    n = 180000
    clear_count = 160000
    query_count = 160000
    cases = []
    for _ in range(3):
        bits = ''.join('1' if rng.random() < 0.5 else '0' for _ in range(n))
        clears = []
        for _ in range(clear_count):
            l = rng.randint(0, n - 1)
            r = rng.randint(l, n - 1)
            clears.append((l, r))
        queries = []
        for _ in range(query_count):
            p = rng.randint(0, n)
            k = rng.randint(1, n + 1)
            queries.append((p, k))
        cases.append((bits, clears, queries))
    return cases
