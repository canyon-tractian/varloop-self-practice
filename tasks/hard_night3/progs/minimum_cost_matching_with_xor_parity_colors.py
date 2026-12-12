import itertools

SPEC = '''
minimum_cost_matching_with_xor_parity_colors(left_colors, right_colors, left_values, right_values, cost)

Task:
- There are n left vertices and n right vertices.
- left_colors and right_colors are lists of n values in {0, 1}.
- left_values and right_values are lists of n nonnegative integers.
- cost is an n x n list of nonnegative integers.
- A matching pairs every left vertex i with a distinct right vertex j.
- Edge i -> j is allowed iff:
  1. left_colors[i] == right_colors[j], and
  2. (left_values[i] xor right_values[j]) is even, equivalently left_values[i] and right_values[j] have the same parity.
- Minimize the sum of cost[i][j] over all perfect matchings using only allowed edges.
- If no perfect matching exists, return (None, None).
- Otherwise return (total_cost, matching), where matching is a list of [left_index, right_index] pairs with left indices increasing.
- If several optimal matchings exist, return the lexicographically smallest matching list.

Input size limits:
- 0 <= n <= 240.
- Values and costs are nonnegative integers.
- The solution must handle the largest sizes in about a second.

Worked example:
minimum_cost_matching_with_xor_parity_colors(
    [0, 1], [0, 1],
    [1, 2], [3, 4],
    [[5, 1], [2, 3]]
)
returns (8, [[0, 0], [1, 1]])
'''

ENTRY = "minimum_cost_matching_with_xor_parity_colors"


def brute(left_colors, right_colors, left_values, right_values, cost):
    n = len(left_colors)
    if n == 0:
        return (0, [])

    best_cost = None
    best_matching = None

    for perm in itertools.permutations(range(n)):
        total = 0
        ok = True
        for i in range(n):
            j = perm[i]
            if left_colors[i] != right_colors[j]:
                ok = False
                break
            if (left_values[i] & 1) != (right_values[j] & 1):
                ok = False
                break
            total += cost[i][j]
        if not ok:
            continue
        if best_cost is None or total < best_cost:
            best_cost = total
            best_matching = [[i, perm[i]] for i in range(n)]

    if best_cost is None:
        return (None, None)
    return (best_cost, best_matching)


def gen_small(rng):
    fixed = [
        ([], [], [], [], []),
        ([0], [0], [2], [4], [[7]]),
        ([0], [1], [0], [0], [[5]]),
        ([0, 1], [0, 1], [1, 2], [3, 4], [[5, 1], [2, 3]]),
        ([0, 0], [0, 0], [0, 0], [0, 0], [[1, 1], [1, 1]]),
        ([0, 1], [0, 1], [0, 1], [0, 1], [[0, 9], [9, 0]]),
        ([0, 0], [0, 0], [0, 0], [0, 1], [[1, 2], [3, 4]]),
        ([0, 0], [0, 1], [0, 0], [0, 0], [[1, 2], [3, 4]]),
        ([0, 0, 1], [0, 0, 1], [0, 2, 1], [0, 4, 3], [[1, 2, 3], [4, 5, 6], [7, 8, 9]]),
        ([0, 1, 0, 1], [0, 1, 0, 1], [0, 1, 2, 3], [0, 1, 4, 5], [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]),
        ([1, 1], [1, 1], [1, 3], [1, 3], [[0, 0], [0, 0]]),
        ([0, 0, 0, 0], [0, 0, 0, 0], [0, 2, 4, 6], [0, 2, 4, 6], [[5, 4, 3, 2], [1, 9, 8, 7], [6, 5, 4, 3], [2, 1, 0, 9]]),
    ]

    tuples = list(fixed)
    while len(tuples) < 25:
        n = rng.randint(0, 4)
        left_colors = [rng.randint(0, 1) for _ in range(n)]
        right_colors = [rng.randint(0, 1) for _ in range(n)]
        left_values = [rng.randint(0, 10) for _ in range(n)]
        right_values = [rng.randint(0, 10) for _ in range(n)]
        cost = [[rng.randint(0, 20) for _ in range(n)] for _ in range(n)]
        tuples.append((left_colors, right_colors, left_values, right_values, cost))
    return tuples


def gen_large(rng):
    n = 240
    types = [(0, 0)] * 60 + [(0, 1)] * 60 + [(1, 0)] * 60 + [(1, 1)] * 60
    tuples = []
    for _ in range(3):
        left_types = types.copy()
        right_types = types.copy()
        rng.shuffle(left_types)
        rng.shuffle(right_types)

        left_colors = [t[0] for t in left_types]
        right_colors = [t[0] for t in right_types]

        def make_value(parity):
            base = rng.randint(0, 1_000_000)
            return 2 * base if parity == 0 else 2 * base + 1

        left_values = [make_value(t[1]) for t in left_types]
        right_values = [make_value(t[1]) for t in right_types]
        cost = [[rng.randint(0, 100) for _ in range(n)] for _ in range(n)]
        tuples.append((left_colors, right_colors, left_values, right_values, cost))
    return tuples
