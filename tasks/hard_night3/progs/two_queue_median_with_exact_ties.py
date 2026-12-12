SPEC = '''
Maintain exact weighted medians under insertions and deletions with simultaneous order statistics and tie handling.

Function signature:
two_queue_median_with_exact_ties(initial, operations)

initial: list of [value, weight]; value is an int, weight is a positive int.
operations: list of [op, value, weight]; op is one of 'insert', 'delete', 'median'.
- 'insert' adds weight at value.
- 'delete' removes weight at value; operations are valid.
- 'median' changes nothing.

Return: a list of length len(operations), one entry per operation: the exact weighted median after applying that operation.
If the total weight is 0, the entry is None.
Otherwise, conceptually expand items by multiplicity and sort them.
If the total weight is odd, return the middle value as an int.
If the total weight is even, return (left + right) / 2 as a float, where left and right are the two middle values at 0-based indices total // 2 - 1 and total // 2.
Equal values are adjacent and counted with multiplicity; ties do not change this rule.

Input limits: initial has at most 1500 items, operations has at most 20000 entries, values are at most 10^9 in absolute value, weights are at most 10^9, and total weight can be about 10^18. The solution must handle the largest sizes in about a second.

Worked example:
initial = [[1, 1], [2, 1], [3, 1], [4, 1]]
operations = [['median', 0, 0], ['insert', 5, 1], ['delete', 1, 1], ['median', 0, 0]]
returns [2.5, 3, 3.5, 3.5]
'''

ENTRY = "two_queue_median_with_exact_ties"

def brute(initial, operations):
    counts = {}
    for item in initial:
        value, weight = item
        counts[value] = counts.get(value, 0) + weight

    results = []
    for operation in operations:
        op, value, weight = operation
        if op == 'insert':
            counts[value] = counts.get(value, 0) + weight
        elif op == 'delete':
            if counts.get(value, 0) < weight:
                raise ValueError('invalid delete')
            counts[value] -= weight
            if counts[value] == 0:
                del counts[value]
        elif op == 'median':
            pass
        else:
            raise ValueError('invalid operation')

        total = sum(counts.values())
        if total == 0:
            results.append(None)
            continue

        items = sorted(counts.items())
        if total % 2 == 1:
            target = total // 2
            cum = 0
            median = None
            for v, w in items:
                if cum + w > target:
                    median = v
                    break
                cum += w
            results.append(median)
        else:
            left_index = total // 2 - 1
            right_index = total // 2
            left = None
            right = None
            cum = 0
            for v, w in items:
                if left is None and cum + w > left_index:
                    left = v
                if right is None and cum + w > right_index:
                    right = v
                cum += w
            results.append((left + right) / 2)

    return results

def gen_small(rng):
    cases = [
        ([], [['median', 0, 0]]),
        ([[5, 1]], [['median', 0, 0]]),
        ([[5, 4]], [['median', 0, 0]]),
        ([[1, 1], [2, 1]], [['median', 0, 0]]),
        ([[1, 2], [2, 2]], [['median', 0, 0]]),
        ([[1, 1], [2, 2], [3, 1]], [['median', 0, 0]]),
        ([[1, 1], [2, 1], [3, 1]], [['median', 0, 0]]),
        ([[1, 1], [2, 1], [2, 1], [3, 1]], [['median', 0, 0]]),
        ([[10, 1], [20, 1], [30, 1], [40, 1]], [['median', 0, 0], ['insert', 50, 1], ['delete', 10, 1], ['median', 0, 0]]),
        ([[1, 1], [2, 1], [3, 1], [4, 1]], [['median', 0, 0], ['insert', 5, 1], ['delete', 1, 1], ['median', 0, 0]]),
        ([[7, 2], [8, 2]], [['median', 0, 0], ['insert', 9, 1], ['median', 0, 0]]),
        ([[1, 3], [2, 1]], [['median', 0, 0]]),
        ([[1, 1], [2, 3]], [['median', 0, 0]]),
        ([[5, 1]], [['insert', 5, 2], ['median', 0, 0]]),
        ([[1, 1], [2, 1]], [['insert', 2, 1], ['median', 0, 0]]),
        ([[1, 1], [2, 1]], [['delete', 1, 1], ['median', 0, 0]]),
        ([[1, 1], [2, 1], [3, 1]], [['delete', 2, 1], ['median', 0, 0]]),
        ([[1, 1], [2, 1], [3, 1], [4, 1]], [['delete', 2, 1], ['delete', 3, 1], ['median', 0, 0]]),
        ([[0, 1], [10, 1]], [['median', 0, 0]]),
        ([[-5, 1], [5, 1]], [['median', 0, 0]]),
        ([[1, 1], [1, 1], [2, 1]], [['median', 0, 0]]),
        ([[1, 1], [1, 1], [2, 1], [2, 1]], [['median', 0, 0]]),
        ([[100, 1], [200, 1], [300, 1], [400, 1], [500, 1]], [['median', 0, 0]]),
        ([[1, 1], [2, 1], [3, 1], [4, 1], [5, 1], [6, 1]], [['median', 0, 0]]),
        ([[1, 1], [2, 1], [3, 1], [4, 1], [5, 1], [6, 1], [7, 1]], [['median', 0, 0]]),
    ]

    for _ in range(12):
        initial = []
        for _ in range(rng.randint(0, 4)):
            initial.append([rng.randint(-3, 3), rng.randint(1, 2)])
        operations = []
        for _ in range(rng.randint(1, 5)):
            if rng.random() < 0.7:
                operations.append(['insert', rng.randint(-3, 3), rng.randint(1, 2)])
            else:
                operations.append(['median', 0, 0])
        cases.append((initial, operations))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        initial = []
        counts = {}
        for _ in range(1500):
            value = rng.randint(-10**9, 10**9)
            weight = rng.randint(10**8, 10**9)
            initial.append([value, weight])
            counts[value] = counts.get(value, 0) + weight

        operations = []
        for _ in range(20000):
            r = rng.random()
            if r < 0.45:
                value = rng.randint(-10**9, 10**9)
                weight = rng.randint(1, 10**6)
                operations.append(['insert', value, weight])
                counts[value] = counts.get(value, 0) + weight
            elif r < 0.75:
                keys = [v for v, w in counts.items() if w > 0]
                if not keys:
                    operations.append(['median', 0, 0])
                    continue
                value = rng.choice(keys)
                weight = rng.randint(1, min(counts[value], 10**6))
                operations.append(['delete', value, weight])
                counts[value] -= weight
                if counts[value] == 0:
                    del counts[value]
            else:
                operations.append(['median', 0, 0])

        cases.append((initial, operations))
    return cases
