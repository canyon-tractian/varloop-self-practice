SPEC = '''
xor_matching_with_capacity_penalty(left_items, right_items, penalties, left_capacity, right_capacity)

Given two lists of nonnegative integers `left_items` and `right_items`, a `penalties` matrix of nonnegative integers, and two nonnegative integer capacities, choose a maximum-size set of disjoint pairs `(i, j)` such that `left_items[i] XOR right_items[j] == 0` and the number of chosen pairs does not exceed `left_capacity` or `right_capacity`. Among all choices with the largest possible number of pairs, return the pair count and the minimum total penalty as a tuple `(pair_count, total_penalty)`. If no pair can be chosen, return `(0, 0)`.

Rules:
- Each left item and each right item may be used at most once.
- A pair is allowed only when the XOR of the two values is 0.
- `penalties[i][j]` is the nonnegative cost of pairing left item `i` with right item `j`.
- Capacities limit the number of pairs, equivalently the number of selected items on each side.
- Return only a tuple `(int, int)`.

Input size limits: `0 <= len(left_items), len(right_items) <= 150`; values are `0 <= v < 2**31`; penalties are `0 <= p <= 10**9`; capacities satisfy `0 <= left_capacity <= len(left_items)` and `0 <= right_capacity <= len(right_items)`. The solution must handle all largest cases in about one second.

Worked example:
`left_items=[1, 2]`, `right_items=[2, 1]`, `penalties=[[5, 7], [9, 3]]`, `left_capacity=1`, `right_capacity=1`.
Allowed pairs are `(0, 1)` with cost 7 and `(1, 0)` with cost 9. The maximum pair count is 1, and the cheaper choice has cost 7, so return `(1, 7)`.
'''

ENTRY = "xor_matching_with_capacity_penalty"

def brute(left_items, right_items, penalties, left_capacity, right_capacity):
    left_len = len(left_items)
    right_len = len(right_items)
    used_right = [False] * right_len
    best_count = -1
    best_penalty = None

    def rec(i, count, penalty):
        nonlocal best_count, best_penalty
        if count > best_count:
            best_count = count
            best_penalty = penalty
        elif count == best_count:
            if best_penalty is None or penalty < best_penalty:
                best_penalty = penalty
        if i == left_len:
            return
        rec(i + 1, count, penalty)
        if count >= left_capacity or count >= right_capacity:
            return
        for j in range(right_len):
            if used_right[j]:
                continue
            if left_items[i] ^ right_items[j] != 0:
                continue
            used_right[j] = True
            rec(i + 1, count + 1, penalty + penalties[i][j])
            used_right[j] = False

    rec(0, 0, 0)
    return (best_count, best_penalty)

def gen_small(rng):
    cases = [
        ([], [], [], 0, 0),
        ([5], [], [], 1, 0),
        ([], [5], [], 0, 1),
        ([5], [5], [[7]], 1, 1),
        ([5], [6], [[7]], 1, 1),
        ([1, 2], [2, 1], [[5, 7], [9, 3]], 1, 1),
        ([1, 1], [1], [[5], [7]], 2, 1),
        ([1], [1, 1], [[5, 9]], 1, 2),
        ([1, 2], [1, 2], [[4, 8], [6, 2]], 2, 2),
        ([1, 2], [1, 2], [[4, 8], [6, 2]], 1, 2),
        ([1, 2], [1, 2], [[4, 8], [6, 2]], 2, 1),
        ([1, 2, 3], [1, 2, 3], [[1, 2, 3], [4, 5, 6], [7, 8, 9]], 3, 3),
        ([1, 2, 3], [2, 3, 1], [[9, 9, 9], [9, 9, 9], [9, 9, 9]], 3, 3),
        ([0, 0], [0, 0], [[10, 20], [30, 40]], 2, 2),
        ([7], [7], [[10 ** 9]], 1, 1),
        ([2 ** 31 - 1], [2 ** 31 - 1], [[10 ** 9]], 1, 1),
        ([5], [5], [[0]], 1, 1),
        ([5], [5], [[5]], 0, 1),
        ([5], [5], [[5]], 1, 0),
        ([1, 2], [1, 2], [[1, 2], [3, 4]], 5, 5),
        ([1, 2, 3, 4], [4, 3, 2, 1], [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]], 4, 4),
        ([1, 1, 2], [1, 1, 2], [[1, 2, 3], [4, 5, 6], [7, 8, 9]], 2, 2),
        ([3, 3, 3], [3, 3], [[2, 4], [6, 8], [10, 12]], 2, 2),
        ([1, 2], [1, 2], [[9, 9], [9, 9]], 2, 2),
        ([1, 2], [1, 2], [[5, 5], [5, 5]], 1, 1),
    ]
    for _ in range(10):
        left_len = rng.randint(0, 4)
        right_len = rng.randint(0, 4)
        left = [rng.randint(0, 3) for _ in range(left_len)]
        right = [rng.randint(0, 3) for _ in range(right_len)]
        penalties = [[rng.randint(0, 9) for _ in range(right_len)] for _ in range(left_len)]
        left_capacity = rng.randint(0, left_len)
        right_capacity = rng.randint(0, right_len)
        cases.append((left, right, penalties, left_capacity, right_capacity))
    return cases

def gen_large(rng):
    size = 150
    cases = []

    left = [5] * size
    right = [5] * size
    penalties = [[rng.randint(0, 1000) for _ in range(size)] for _ in range(size)]
    cases.append((left, right, penalties, size, size))

    left = [rng.randint(0, 20) for _ in range(size)]
    right = [rng.randint(0, 20) for _ in range(size)]
    penalties = [[rng.randint(0, 1000) for _ in range(size)] for _ in range(size)]
    cases.append((left, right, penalties, size, size))

    left = [rng.randint(0, 10) for _ in range(size)]
    right = [rng.randint(0, 10) for _ in range(size)]
    penalties = [[rng.randint(0, 1000) for _ in range(size)] for _ in range(size)]
    cases.append((left, right, penalties, 80, 70))

    return cases
