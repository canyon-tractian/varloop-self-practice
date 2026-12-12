SPEC = '''
dynamic_median_similarity_count_le_budget(initial, reference, operations, budget)

You are given a dynamic integer multiset starting from `initial`, a fixed reference integer multiset `reference`, and a sequence of edit operations `operations`.

Each operation is a tuple `(kind, value)`:
- `('+', v)` inserts one occurrence of integer `v` into the dynamic multiset.
- `('-', v)` removes one occurrence of integer `v` from the dynamic multiset. Deletes are guaranteed to find an occurrence.

For a nonempty multiset, define its median as the lower median: sort the values and take the element at zero-based index `(n - 1) // 2`, where `n` is the current size. For even `n`, this is the smaller of the two middle elements.

The median similarity between the current multiset and `reference` is `abs(median(current) - median(reference))`. If `reference` is empty, the answer is `0`. If the current multiset becomes empty after an operation, that state is not counted.

After each operation, check whether the median similarity is at most `budget`. Return the total number of operation states whose similarity is at most `budget`.

Input limits:
- `len(initial) <= 1000`
- `len(reference) <= 1000`
- `len(operations) <= 100000`
- all values are integers in `[0, 1000]`
- `budget` is an integer in `[0, 1000]`

The solution must handle the largest sizes in about a second.

Worked example:
`dynamic_median_similarity_count_le_budget([1, 2, 3], [2, 2, 4], [('+', 4), ('-', 1)], 1)`
- Initially, `reference` has median `2`.
- After `('+', 4)`, current is `[1, 2, 3, 4]`, whose lower median is `2`; similarity is `0 <= 1`, count becomes `1`.
- After `('-', 1)`, current is `[2, 3, 4]`, whose median is `3`; similarity is `1 <= 1`, count becomes `2`.
- Return `2`.
'''

ENTRY = "dynamic_median_similarity_count_le_budget"


def brute(initial, reference, operations, budget):
    def lower_median_from_counts(counts, total):
        if total == 0:
            return None
        k = (total - 1) // 2
        acc = 0
        for v in sorted(counts):
            acc += counts[v]
            if acc > k:
                return v
        return None

    def lower_median_from_list(values):
        if not values:
            return None
        s = sorted(values)
        return s[(len(s) - 1) // 2]

    ref_med = lower_median_from_list(reference)
    if ref_med is None:
        return 0

    counts = {}
    for v in initial:
        counts[v] = counts.get(v, 0) + 1
    total = len(initial)
    answer = 0

    for op in operations:
        kind, v = op
        if kind == '+':
            counts[v] = counts.get(v, 0) + 1
            total += 1
        elif kind == '-':
            if counts.get(v, 0) > 0:
                counts[v] -= 1
                if counts[v] == 0:
                    del counts[v]
                total -= 1
        else:
            raise ValueError('unknown operation kind')

        if total == 0:
            continue

        cur_med = lower_median_from_counts(counts, total)
        if abs(cur_med - ref_med) <= budget:
            answer += 1

    return answer


def gen_small(rng):
    cases = [
        ([], [], [], 0),
        ([], [5], [('+', 3)], 0),
        ([7], [7], [], 0),
        ([7], [7], [('+', 7)], 0),
        ([1, 2], [2], [], 0),
        ([1, 2], [2], [('+', 3)], 1),
        ([1, 2], [10], [('+', 3)], 7),
        ([5, 5, 5, 5], [5], [('-', 5)], 0),
        ([0, 10], [5], [('+', 5)], 0),
        ([0, 10], [5], [('+', 0)], 5),
        ([0, 10], [5], [('+', 0)], 4),
        ([3, 3, 3, 3, 3], [3], [('-', 3), ('-', 3)], 0),
        ([9], [9], [('+', 9), ('+', 9), ('-', 9)], 0),
        ([2, 4, 6], [4], [('-', 4)], 1),
        ([2, 4, 6], [4], [('-', 4)], 2),
        ([1, 2, 3, 4], [2], [('-', 4)], 0),
        ([1, 2, 3, 4], [3], [('-', 1)], 0),
        ([8, 8, 1], [8], [('+', 1)], 7),
        ([8, 8, 1], [8], [('+', 1)], 6),
        ([5], [5], [('-', 5)], 0),
        ([5], [5], [('-', 5), ('+', 5)], 0),
        ([0], [1000], [('+', 1000)], 1000),
        ([1000], [0], [('+', 0)], 999),
        ([4, 4, 4, 4, 4, 4], [4], [('-', 4), ('-', 4), ('-', 4)], 0),
        ([1, 2, 3], [1, 2, 3, 4], [('+', 4)], 0),
        ([1, 2, 3], [1, 2, 3, 4], [('-', 1)], 0),
    ]

    for _ in range(30):
        initial = [rng.randint(0, 5) for _ in range(rng.randint(0, 4))]
        reference = [rng.randint(0, 5) for _ in range(rng.randint(0, 4))]
        counts = {}
        for v in initial:
            counts[v] = counts.get(v, 0) + 1
        total = len(initial)
        operations = []

        for _ in range(rng.randint(0, 6)):
            if total == 0:
                v = rng.randint(0, 5)
                operations.append(('+', v))
                counts[v] = counts.get(v, 0) + 1
                total += 1
                continue

            if rng.random() < 0.5 and counts:
                v = rng.choice(list(counts.keys()))
                operations.append(('-', v))
                counts[v] -= 1
                if counts[v] == 0:
                    del counts[v]
                total -= 1
            else:
                v = rng.randint(0, 5)
                operations.append(('+', v))
                counts[v] = counts.get(v, 0) + 1
                total += 1

        budget = rng.randint(0, 4)
        cases.append((initial, reference, operations, budget))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        initial = [rng.randint(0, 1000) for _ in range(1000)]
        reference = [rng.randint(0, 1000) for _ in range(1000)]
        counts = {}
        for v in initial:
            counts[v] = counts.get(v, 0) + 1
        total = len(initial)
        operations = []

        for _ in range(100000):
            if total > 1200:
                kind = '-'
            elif total < 800:
                kind = '+'
            else:
                kind = '+' if rng.random() < 0.5 else '-'

            v = rng.randint(0, 1000)
            if kind == '-' and counts.get(v, 0) <= 0:
                kind = '+'

            if kind == '+':
                counts[v] = counts.get(v, 0) + 1
                total += 1
            else:
                counts[v] -= 1
                if counts[v] == 0:
                    del counts[v]
                total -= 1

            operations.append((kind, v))

        budget = rng.choice([0, 1, 2, 3])
        cases.append((initial, reference, operations, budget))

    return cases
