```python
SPEC = '''
exact_weighted_median_under_ties_batch(initial, operations, tie_rule)

initial is a list of [value, weight] pairs. operations is a list of [kind, value, weight], where kind is "add" or "remove". tie_rule is one of "lower", "upper", "average". Values are integers in [-1000000, 1000000]; weights are positive integers from 1 to 100. Operations are valid: a remove never asks for more weight than currently present.

Apply operations in order to the multiset of (value, weight) pairs. After each operation compute the exact weighted median and append it to the answer. Return a list of length len(operations). If the total weight after an operation is 0, append None.

Weighted median: sort distinct values ascending and let cumulative weight be the sum of weights up to each value. Let total be the sum of all weights. If total is odd, the median is the smallest value whose cumulative weight is at least total / 2. If total is even and the cumulative weight reaches exactly total / 2 at a non-last value a, the median is between a and the next distinct value b: "lower" returns a, "upper" returns b, and "average" returns (a + b) / 2 as a float. Otherwise the median is the smallest value whose cumulative weight is at least total / 2. For odd totals and for lower/upper ties, return an int; for average ties, return a float.

Limits: len(initial) <= 3000, len(operations) <= 30000, total weight after any operation <= 4000000. The solution must handle the largest sizes in about a second.

Worked example:
initial = [[1, 1], [2, 1], [3, 1]]
operations = [["add", 1, 1]]
tie_rule = "average"
After the operation, weights are value 1: 2, value 2: 1, value 3: 1; total = 4 and half = 2. Cumulative weight reaches exactly 2 at value 1, which is not last, so the tie is between 1 and 2. Return [1.5]. With "lower" the return would be [1]; with "upper", [2].
'''

ENTRY = "exact_weighted_median_under_ties_batch"


def brute(initial, operations, tie_rule):
    def median(counts):
        items = sorted(counts.items())
        total = sum(weight for _, weight in items)
        if total == 0:
            return None
        half = total / 2
        cumulative = 0
        for index, (value, weight) in enumerate(items):
            cumulative += weight
            if cumulative >= half:
                if total % 2 == 0 and cumulative == half and index != len(items) - 1:
                    if tie_rule == "lower":
                        return value
                    if tie_rule == "upper":
                        return items[index + 1][0]
                    if tie_rule == "average":
                        return (value + items[index + 1][0]) / 2
                return value
        return None

    counts = {}
    for value, weight in initial:
        counts[value] = counts.get(value, 0) + weight

    answers = []
    for operation in operations:
        kind = operation[0]
        value = operation[1]
        weight = operation[2]
        if kind == "add":
            counts[value] = counts.get(value, 0) + weight
        elif kind == "remove":
            counts[value] = counts.get(value, 0) - weight
            if counts[value] == 0:
                del counts[value]
        else:
            raise ValueError("unknown operation")
        answers.append(median(counts))
    return answers


def gen_small(rng):
    cases = [
        ([], [], "lower"),
        ([], [["add", 7, 2]], "lower"),
        ([[5, 1]], [["add", 5, 1]], "lower"),
        ([[5, 2]], [["remove", 5, 1]], "upper"),
        ([[1, 1], [2, 1]], [["add", 3, 1]], "average"),
        ([[1, 1], [2, 1]], [["add", 2, 1]], "lower"),
        ([[1, 1], [2, 1]], [["add", 2, 1]], "upper"),
        ([[1, 1], [2, 1]], [["add", 2, 1]], "average"),
        ([[1, 2], [2, 2]], [["remove", 1, 1]], "lower"),
        ([[1, 1], [2, 1], [3, 1]], [["add", 1, 1]], "average"),
        ([[1, 1], [2, 1], [3, 1]], [["add", 1, 1]], "lower"),
        ([[1, 1], [2, 1], [3, 1]], [["add", 1, 1]], "upper"),
        ([[-10, 1], [10, 1]], [["add", 0, 2]], "average"),
        ([[0, 5]], [["remove", 0, 5]], "lower"),
        ([[5, 3]], [["remove", 5, 3]], "lower"),
        ([[1, 1], [2, 1]], [["remove", 1, 1], ["remove", 2, 1]], "lower"),
        ([[1, 1], [2, 1], [3, 1], [4, 1]], [["add", 2, 1]], "average"),
        ([[1, 1], [2, 1], [3, 1], [4, 1]], [["add", 1, 1]], "average"),
        ([[1, 1], [2, 1], [3, 1], [4, 1]], [["add", 1, 2]], "average"),
        ([[1, 1], [2, 1], [3, 1], [4, 1]], [["add", 1, 2]], "lower"),
        ([[1, 1], [2, 1], [3, 1], [4, 1]], [["add", 1, 2]], "upper"),
        ([[-100, 2], [100, 2]], [["add", 0, 4]], "average"),
        ([[1, 1], [2, 1]], [["add", 1, 1], ["add", 2, 1]], "average"),
        ([[1, 1], [2, 1]], [["add", 1, 1], ["add", 2, 1]], "lower"),
        ([[1, 1], [2, 1]], [["add", 1, 1], ["add", 2, 1]], "upper"),
    ]

    for _ in range(30):
        initial = []
        for _ in range(rng.randint(0, 4)):
            initial.append([rng.randint(-5, 5), rng.randint(1, 3)])

        counts = {}
        for value, weight in initial:
            counts[value] = counts.get(value, 0) + weight

        operations = []
        for _ in range(rng.randint(0, 6)):
            if counts and rng.random() < 0.4:
                value = rng.choice(list(counts))
                weight = rng.randint(1, counts[value])
                operations.append(["remove", value, weight])
                counts[value] -= weight
                if counts[value] == 0:
                    del counts[value]
            else:
                value = rng.randint(-5, 5)
                weight = rng.randint(1, 3)
                operations.append(["add", value, weight])
                counts[value] = counts.get(value, 0) + weight

        cases.append((initial, operations, rng.choice(["lower", "upper", "average"])))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        initial = []
        for _ in range(3000):
            initial.append([rng.randint(-1000000, 1000000), rng.randint(1, 100)])

        counts = {}
        for value, weight in initial:
            counts[value] = counts.get(value, 0) + weight

        operations = []
        for _ in range(30000):
            if counts and rng.random() < 0.45:
                value = rng.choice(list(counts))
                weight = rng.randint(1, counts[value])
                operations.