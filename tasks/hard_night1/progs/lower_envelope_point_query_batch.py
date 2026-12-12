SPEC = """
lower_envelope_point_query_batch(batches, queries)

batches is a list of batches. Each batch is a list of linear functions, each represented as (slope, intercept), defining y = slope * x + intercept. Batches are added in order. queries is a list of (batch_index, x), where batch_index is a 1-based integer: after the first batch_index batches have been added, query the lower envelope at integer x.

Return a list with one element per query, in the same order. Each element is the minimum value of all functions in the first batch_index batches at x. If no functions are present at that query, return None.

Rules:
- slope, intercept, and x are integers.
- 1 <= len(batches) <= 30.
- The total number of functions across all batches is at most 150000.
- 0 <= len(queries) <= 150000.
- -1000000 <= slope, intercept <= 1000000.
- -1000000000 <= x <= 1000000000.
- batch_index is between 1 and len(batches).
- Return integers or None, not function indices. Ties in value do not matter.
- The large tests are sized so a correct solution finishes all three in about a second.

Worked example:
batches = [[(1, 10), (-1, 0)], [(2, -5)]]
queries = [(1, 0), (1, 100), (2, 0), (2, 100)]
Output: [0, -100, -5, -100]
"""

ENTRY = "lower_envelope_point_query_batch"


def brute(batches, queries):
    answers = []
    for batch_index, x in queries:
        best = None
        for batch in batches[:batch_index]:
            for slope, intercept in batch:
                value = slope * x + intercept
                if best is None or value < best:
                    best = value
        answers.append(best)
    return answers


def gen_small(rng):
    cases = [
        ([], []),
        ([[]], [(1, 7)]),
        ([[(0, 5)]], [(1, 123)]),
        ([[(1, 2)]], [(1, 0)]),
        ([[(1, 0), (-1, 0)]], [(1, 0)]),
        ([[(2, 3), (2, 1)]], [(1, 50)]),
        ([[(-3, 100), (4, -50)]], [(1, -1000), (1, 1000)]),
        ([[(1, 0)], [(-1, 0)]], [(1, 0), (2, 0)]),
        ([[(5, 0), (5, 1), (5, -2)]], [(1, 10)]),
        ([[(0, -100)]], [(1, 999999)]),
    ]
    while len(cases) < 25:
        nb = rng.randint(1, 3)
        batches = []
        for _ in range(nb):
            k = rng.randint(0, 3)
            batches.append([(rng.randint(-3, 3), rng.randint(-5, 5)) for _ in range(k)])
        nq = rng.randint(0, 4)
        queries = [(rng.randint(1, nb), rng.randint(-20, 20)) for _ in range(nq)]
        cases.append((batches, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        functions = [(rng.randint(-1000000, 1000000), rng.randint(-1000000, 1000000)) for _ in range(150000)]
        batches = [functions[i * 5000:(i + 1) * 5000] for i in range(30)]
        queries = [(rng.randint(1, 30), rng.randint(-1000000000, 1000000000)) for _ in range(150000)]
        cases.append((batches, queries))
    return cases
