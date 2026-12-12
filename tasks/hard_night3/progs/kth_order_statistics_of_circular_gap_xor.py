import random

SPEC = '''
kth_order_statistics_of_circular_gap_xor

Signature:
kth_order_statistics_of_circular_gap_xor(n, labels, queries)

You are given n arcs arranged around a circle. Arc i has a 32-bit unsigned xor label labels[i]. A circular interval is inclusive and may wrap around the circle: interval (l, r) contains arcs l, l+1, ..., r modulo n, in circular order. Its length is (r - l) mod n + 1.

Each query is a tuple (l1, r1, l2, r2, k). Let A be the labels of arcs in interval (l1, r1) and B be the labels of arcs in interval (l2, r2). Consider every xor a ^ b for a in A and b in B. Return the kth smallest xor value, where k is 1-based. If k is not between 1 and |A| * |B|, return -1 for that query. If n is 0, return -1 for every query.

Return a list of integers, one value per query, in the same order as queries.

Limits: n <= 20000; labels are 32-bit unsigned integers; queries length <= 10; each interval is nonempty; k may be as large as |A| * |B| + 1. A correct solution must handle the largest allowed inputs in about a second.

Worked example:
n = 4
labels = [1, 2, 3, 4]
queries = [(0, 1, 2, 3, 2)]

Interval 1 contains labels [1, 2]; interval 2 contains labels [3, 4].
All xors are: 1^3 = 2, 1^4 = 5, 2^3 = 1, 2^4 = 6.
Sorted: [1, 2, 5, 6]. The 2nd smallest is 2.
Return: [2]
'''

ENTRY = "kth_order_statistics_of_circular_gap_xor"


def brute(n, labels, queries):
    result = []
    for query in queries:
        l1, r1, l2, r2, k = query
        if n <= 0:
            result.append(-1)
            continue

        def arcs(l, r):
            length = (r - l) % n + 1
            return [labels[(l + i) % n] for i in range(length)]

        a_values = arcs(l1, r1)
        b_values = arcs(l2, r2)
        values = [a ^ b for a in a_values for b in b_values]
        values.sort()
        if 1 <= k <= len(values):
            result.append(values[k - 1])
        else:
            result.append(-1)
    return result


def gen_small(rng):
    cases = [
        (0, [], [(0, 0, 0, 0, 1)]),
        (1, [0], [(0, 0, 0, 0, 1), (0, 0, 0, 0, 2)]),
        (1, [9], [(0, 0, 0, 0, 1)]),
        (2, [1, 1], [(0, 1, 0, 1, 1), (0, 1, 0, 1, 2), (0, 1, 0, 1, 3), (0, 1, 0, 1, 4), (0, 1, 0, 1, 5)]),
        (2, [1, 2], [(0, 1, 0, 1, 1), (0, 1, 0, 1, 2), (0, 1, 0, 1, 3), (0, 1, 0, 1, 4), (0, 1, 0, 1, 5)]),
        (3, [1, 2, 3], [(0, 2, 0, 2, i) for i in range(1, 11)]),
        (3, [0, 0, 0], [(0, 2, 0, 2, 5)]),
        (4, [1, 2, 4, 8], [(0, 3, 0, 3, 1), (0, 3, 0, 3, 2), (0, 3, 0, 3, 3), (0, 3, 0, 3, 4), (0, 3, 0, 3, 5), (0, 3, 0, 3, 16), (0, 3, 0, 3, 17)]),
        (5, [1, 2, 3, 4, 5], [(4, 1, 0, 2, i) for i in range(1, 11)]),
        (5, [1, 2, 3, 4, 5], [(2, 4, 0, 1, i) for i in range(1, 11)]),
        (6, [7, 7, 7, 7, 7, 7], [(0, 5, 0, 5, 1), (0, 5, 0, 5, 36), (0, 5, 0, 5, 37)]),
        (6, [0, 15, 0, 15, 0, 15], [(0, 5, 0, 5, 1), (0, 5, 0, 5, 36), (0, 5, 0, 5, 37)]),
        (7, [0, 1, 2, 3, 4, 5, 6], [(0, 6, 0, 6, 1), (0, 6, 0, 6, 49), (0, 6, 0, 6, 50)]),
        (8, [2 ** 32 - 1] * 8, [(0, 7, 0, 7, 1), (0, 7, 0, 7, 64), (0, 7, 0, 7, 65)]),
        (8, [0, 2 ** 32 - 1, 0, 2 ** 32 - 1, 0, 2 ** 32 - 1, 0, 2 ** 32 - 1], [(0, 7, 0, 7, 1), (0, 7, 0, 7, 64), (0, 7, 0, 7, 65)]),
    ]

    for _ in range(10):
        n = rng.randint(0, 4)
        if n == 0:
            labels = []
            queries = [(0, 0, 0, 0, 1)]
        else:
            labels = [rng.randint(0, 15) for _ in range(n)]
            queries = []
            for _ in range(rng.randint(1, 3)):
                l1 = rng.randint(0, n - 1)
                r1 = rng.randint(0, n - 1)
                l2 = rng.randint(0, n - 1)
                r2 = rng.randint(0, n - 1)
                len_a = (r1 - l1) % n + 1
                len_b = (r2 - l2) % n + 1
                product = len_a * len_b
                k = rng.randint(1, product + 1)
                queries.append((l1, r1, l2, r2, k))
        cases.append((n, labels, queries))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        labels = [rng.getrandbits(32) for _ in range(n)]
        queries = [(0, 9999, 10000, 19999, 50000001)]
        cases.append((n, labels, queries))
    return cases
