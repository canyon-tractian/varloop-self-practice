SPEC = '''
knapsack_generate_xor_count_batch(cases) -> list[int]

Each case is a tuple (items, cap, mode). items is a list of [value, weight] pairs. mode is "weight" or "count".

For mode "weight", count subsets S of items such that the xor of the values in S is 0 and the sum of the weights in S is at most cap.
For mode "count", count subsets S of items such that the xor of the values in S is 0 and |S| is at most cap.
The empty subset is included. Return one integer per case, in the same order as cases.

Input limits: batch length is at most 3. Each case has n <= 30 items. value and weight are nonnegative integers at most 1000000. For "weight", 0 <= cap <= 1000000. For "count", 0 <= cap <= n. The largest cases must be solvable in about a second.

Worked example:
cases = [([[1, 1], [2, 1], [3, 1], [4, 1], [4, 1]], 3, "count")]
returns [3]
The xor-zero subsets of size at most 3 are the empty set, {1, 2, 3}, and {4, 4}.
'''

ENTRY = "knapsack_generate_xor_count_batch"


def brute(cases):
    answers = []
    for items, cap, mode in cases:
        n = len(items)
        total = 0
        for mask in range(1 << n):
            xor_value = 0
            total_weight = 0
            size = 0
            for i in range(n):
                if (mask >> i) & 1:
                    value, weight = items[i]
                    xor_value ^= value
                    total_weight += weight
                    size += 1
            if xor_value != 0:
                continue
            if mode == "weight":
                ok = total_weight <= cap
            elif mode == "count":
                ok = size <= cap
            else:
                raise ValueError("unknown mode")
            if ok:
                total += 1
        answers.append(total)
    return answers


def gen_small(rng):
    cases = [
        ([], 0, "count"),
        ([], 10, "weight"),
        ([[5, 7]], 0, "count"),
        ([[5, 7]], 1, "count"),
        ([[0, 0]], 0, "weight"),
        ([[0, 0]], 0, "count"),
        ([[1, 1], [1, 1]], 2, "count"),
        ([[1, 1], [1, 1]], 1, "count"),
        ([[1, 1], [1, 1]], 2, "weight"),
        ([[1, 1], [2, 2], [3, 3]], 3, "count"),
        ([[1, 1], [2, 2], [3, 3]], 2, "count"),
        ([[1, 1], [2, 2], [3, 3]], 6, "weight"),
        ([[4, 1], [4, 1]], 2, "count"),
        ([[4, 1], [4, 1]], 1, "count"),
        ([[1, 5], [2, 5], [3, 5]], 10, "weight"),
        ([[1, 5], [2, 5], [3, 5]], 15, "weight"),
        ([[2, 4], [3, 4], [1, 4]], 12, "weight"),
        ([[0, 0], [0, 0]], 2, "count"),
        ([[0, 0], [0, 0]], 1, "count"),
        ([[1, 1], [1, 1], [2, 2]], 3, "count"),
        ([[1, 1], [2, 2], [3, 3], [0, 0]], 4, "count"),
        ([[1, 1], [2, 2], [3, 3], [0, 0]], 3, "count"),
        ([[9, 9], [9, 9], [9, 9], [9, 9]], 4, "count"),
        ([[8, 1], [8, 1], [8, 1], [8, 1]], 2, "count"),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        items = []
        for _ in range(n):
            items.append([rng.randint(0, 7), rng.randint(0, 4)])
        mode = rng.choice(["weight", "count"])
        if mode == "count":
            cap = rng.randint(0, n)
        else:
            cap = rng.randint(0, 30)
        cases.append((items, cap, mode))
    return cases


def gen_large(rng):
    cases = []

    items1 = []
    for _ in range(30):
        items1.append([rng.randint(0, 1000000), rng.randint(1, 100)])
    cases.append((items1, 30, "count"))

    items2 = []
    for _ in range(30):
        items2.append([rng.randint(0, 1000000), rng.randint(1, 100)])
    cases.append((items2, 1500, "weight"))

    items3 = []
    for _ in range(30):
        items3.append([rng.randint(0, 1000000), rng.randint(1, 100)])
    cases.append((items3, 15, "count"))

    return cases
