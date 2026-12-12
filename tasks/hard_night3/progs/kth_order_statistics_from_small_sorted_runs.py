SPEC = '''
kth_order_statistics_from_small_sorted_runs(runs, queries)

You are given many short sorted runs. Each run is a nondecreasing list of integers. The runs may overlap in value, and elements may repeat across runs.

Return a list of integers: for each k in queries, the kth smallest element among all elements from all runs, counting duplicates with multiplicity. k is 1-based.

Rules:
- runs is a list of lists of integers. Each inner list is sorted ascending.
- queries is a list of integers. Every k satisfies 1 <= k <= N, where N is the total number of elements across all runs.
- The returned list has the same length as queries.
- Values are integers.
- Input size limits: at most 1000 runs; total elements N <= 200000; at most 1000 queries; k in [1, N].
- The solution must handle the largest allowed inputs in about one second.

Worked example:
runs = [[1, 4, 8], [2, 5], [3, 6, 7]]
queries = [1, 4, 7]
All elements sorted are [1, 2, 3, 4, 5, 6, 7, 8], so the return value is [1, 4, 7].
'''

ENTRY = "kth_order_statistics_from_small_sorted_runs"

def brute(runs, queries):
    all_elements = [x for run in runs for x in run]
    answers = []
    for k in queries:
        answers.append(sorted(all_elements)[k - 1])
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([[5]], [1]),
        ([[1, 2, 2, 3]], [1, 2, 3, 4]),
        ([[1, 1, 1], [1, 2]], [1, 2, 3, 4]),
        ([[-100], [100]], [1, 2]),
        ([[0, 0, 0], [0, 0]], [1, 2, 3, 4, 5]),
        ([[10, 20], [30, 40], [50, 60]], [1, 6]),
        ([[10 ** 9, 10 ** 9 + 1], [0, 10 ** 9]], [1, 2, 3, 4]),
        ([[7], [7], [7], [7]], [1, 2, 3, 4]),
        ([[3, 1]] if False else [[1, 3], [2, 4]], [1, 2, 3, 4]),
    ]
    while len(cases) < 25:
        runs = []
        for _ in range(rng.randint(0, 4)):
            n = rng.randint(1, 5)
            runs.append(sorted(rng.randint(0, 20) for _ in range(n)))
        total = sum(len(run) for run in runs)
        if total == 0:
            cases.append((runs, []))
            continue
        q = rng.randint(1, min(4, total))
        queries = [rng.randint(1, total) for _ in range(q)]
        cases.append((runs, queries))
    return cases

def gen_large(rng):
    cases = []
    for t in range(3):
        runs = []
        base = t * 1000000
        for i in range(1000):
            runs.append(list(range(base + i * 200, base + i * 200 + 200)))
        total = 200000
        queries = [rng.randint(1, total) for _ in range(1000)]
        cases.append((runs, queries))
    return cases
