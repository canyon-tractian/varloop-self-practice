import random

SPEC = '''
point_stabbing_kth_color_rank(intervals, queries, k)

intervals is a list of tuples (l, r, color, weight), where l and r are integers with l <= r, color is a nonempty string, and weight is an integer.
queries is a list of integers.
k is a positive integer, 1-based.

For each query point p, consider every interval with l <= p <= r. Sort those intervals by (weight, color), using Python string ordering for color. If at least k intervals cover p, return the kth interval's (weight, color) tuple. Otherwise return None. Duplicate intervals count separately.

Return a list with the same length as queries.

Input limits: 1 <= len(intervals) <= 25000, 1 <= len(queries) <= 25000, 1 <= k <= 1000, coordinates are integers from 0 to 10^9, and weights are integers from 1 to 10^9. The solution must handle the largest sizes in about a second.

Worked example:
intervals = [(1, 10, 'red', 5), (2, 20, 'blue', 3), (5, 15, 'green', 5)]
queries = [7, 30]
k = 2
At p = 7, all three intervals cover p. Sorted by (weight, color): [(3, 'blue'), (5, 'green'), (5, 'red')]. The 2nd element is (5, 'green'). At p = 30, no interval covers p, so the answer is None.
Return [(5, 'green'), None].
'''

ENTRY = "point_stabbing_kth_color_rank"


def brute(intervals, queries, k):
    answers = []
    for p in queries:
        chosen = [(weight, color) for (l, r, color, weight) in intervals if l <= p <= r]
        chosen.sort(key=lambda item: (item[0], item[1]))
        if len(chosen) >= k:
            answers.append(chosen[k - 1])
        else:
            answers.append(None)
    return answers


def gen_small(rng):
    return [
        ([], [5], 1),
        ([], [], 1),
        ([(3, 9, 'red', 7)], [5], 1),
        ([(3, 9, 'red', 7)], [10], 1),
        ([(3, 9, 'red', 7)], [5], 2),
        ([(0, 10, 'b', 5), (0, 10, 'a', 5)], [5], 1),
        ([(0, 10, 'a', 5), (0, 10, 'a', 5)], [5], 2),
        ([(0, 10, 'c', 9), (0, 10, 'a', 9), (0, 10, 'b', 9)], [5], 1),
        ([(0, 10, 'red', 1)], [0, 10, -1, 11], 1),
        ([(0, 10, 'red', 1)], [0, 10, -1, 11], 1),
        ([(0, 10, 'red', 1), (0, 10, 'blue', 2)], [5], 2),
        ([(0, 10, 'red', 1), (0, 10, 'blue', 2)], [5], 3),
        ([(0, 10**9, 'red', 1)], [0, 10**9], 1),
        ([(0, 10**9, 'red', 1), (0, 10**9, 'blue', 10**9)], [5], 2),
        ([(0, 10, 'B', 5), (0, 10, 'a', 5)], [5], 1),
        ([(7, 7, 'red', 5)], [7, 6, 8], 1),
        ([(0, 10, 'red', 5)], [], 1),
        ([], [1, 2, 3], 1),
        ([(0, 10, 'red', 1), (0, 10, 'blue', 2), (0, 10, 'green', 3)], [5], 1),
        ([(0, 10, 'red', 1), (0, 10, 'blue', 2), (0, 10, 'green', 3)], [5], 3),
        ([(0, 10, 'red', 1), (0, 10, 'blue', 2)], [5], 3),
        ([(0, 10, 'red', 5), (0, 10, 'red', 5)], [5], 2),
        ([(0, 10, 'red', 5), (0, 10, 'red', 5)], [5], 1),
        ([(0, 10, 'red', 5)], [0], 1),
        ([(0, 10**9, 'red', 5)], [10**9], 1),
        ([(0, 10, 'red', 5)], [5], 2),
        ([(0, 10, 'red', 5), (0, 10, 'blue', 5), (0, 10, 'green', 4)], [5], 2),
        ([(0, 10, 'red', 1), (0, 10, 'blue', 2), (0, 10, 'green', 3), (0, 10, 'yellow', 4)], [5], 2),
        ([(0, 10, 'red', 1), (0, 10, 'red', 2), (0, 10, 'red', 3)], [5], 2),
        ([(0, 10, 'red', 5), (0, 10, 'blue', 5), (0, 10, 'green', 5), (0, 10, 'yellow', 5)], [5], 4),
    ]


def gen_large(rng):
    coord_max = 100000
    colors = ['red', 'blue', 'green', 'yellow', 'purple']
    cases = []
    for _ in range(3):
        intervals = []
        for _ in range(25000):
            a = rng.randint(0, coord_max)
            b = rng.randint(a, coord_max)
            intervals.append((a, b, rng.choice(colors), rng.randint(1, 10**9)))
        queries = [rng.randint(0, coord_max) for _ in range(25000)]
        cases.append((intervals, queries, 1000))
    return cases
