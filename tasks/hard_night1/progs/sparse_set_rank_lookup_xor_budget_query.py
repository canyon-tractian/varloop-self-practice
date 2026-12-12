SPEC = '''
sparse_set_rank_lookup_xor_budget_query(universe_size, items, queries)

You are given a sparse bitmask diagram over a universe of `universe_size` elements. Each element of `items` is a Python-int bitmask of a subset of the universe. `items` may contain duplicates; queries treat it as a multiset.

`queries` is a list of query tuples. Return one answer per query, in the same order, as a list.

Query forms:
- ("rank", k): return the kth smallest value in `items`, 1-based. Return None if k < 1 or k > len(items).
- ("xor", target, budget): return the smallest value x in `items` such that popcount(x ^ target) <= budget, where popcount is the number of 1 bits. Return None if no such x exists.
- ("interval", lo, hi, k): return the kth smallest value x in `items` with lo <= x <= hi, 1-based. Return None if k < 1 or fewer than k entries fall in [lo, hi].
- ("count_xor", target, budget): return the number of entries in `items`, counting duplicates, such that popcount(x ^ target) <= budget.

Rules:
- universe_size is an integer 0 <= universe_size <= 22.
- Every mask in items, target, lo, and hi satisfies 0 <= mask < 2^universe_size.
- lo <= hi.
- budget is an integer 0 <= budget <= 3.
- len(items) <= 400000 and len(queries) <= 800.
- The largest allowed inputs must be handled in about one second.
- Return values are plain Python literals: int, bool, str, float, None, list, tuple, or dict.

Worked example:
sparse_set_rank_lookup_xor_budget_query(3, [5, 1, 6, 3], [("rank", 2), ("xor", 5, 1), ("interval", 2, 5, 2), ("count_xor", 0, 1)])
returns [3, 1, 5, 1].
'''

ENTRY = "sparse_set_rank_lookup_xor_budget_query"


def brute(universe_size, items, queries):
    values = list(items)
    answers = []
    for q in queries:
        kind = q[0]
        if kind == "rank":
            k = q[1]
            ordered = sorted(values)
            if k < 1 or k > len(ordered):
                answers.append(None)
            else:
                answers.append(ordered[k - 1])
        elif kind == "xor":
            target = q[1]
            budget = q[2]
            best = None
            for x in values:
                if (x ^ target).bit_count() <= budget:
                    if best is None or x < best:
                        best = x
            answers.append(best)
        elif kind == "interval":
            lo = q[1]
            hi = q[2]
            k = q[3]
            selected = sorted(x for x in values if lo <= x <= hi)
            if k < 1 or k > len(selected):
                answers.append(None)
            else:
                answers.append(selected[k - 1])
        elif kind == "count_xor":
            target = q[1]
            budget = q[2]
            answers.append(sum(1 for x in values if (x ^ target).bit_count() <= budget))
        else:
            raise ValueError("unknown query")
    return answers


def gen_small(rng):
    cases = [
        (0, [], [("rank", 1), ("xor", 0, 0), ("interval", 0, 0, 1), ("count_xor", 0, 0)]),
        (1, [0], [("rank", 1), ("xor", 1, 1), ("interval", 0, 1, 1), ("count_xor", 1, 1)]),
        (1, [1], [("rank", 1), ("xor", 0, 0), ("interval", 0, 1, 1), ("count_xor", 0, 0)]),
        (2, [0, 0, 3], [("rank", 1), ("rank", 2), ("rank", 3), ("rank", 4), ("count_xor", 3, 0)]),
        (3, [5, 1, 6, 3], [("rank", 2), ("xor", 5, 1), ("interval", 2, 5, 2), ("count_xor", 0, 1)]),
        (3, [0], [("xor", 7, 3), ("count_xor", 7, 3), ("interval", 0, 7, 1)]),
        (4, [9, 10, 11, 12], [("rank", 2), ("interval", 8, 12, 3), ("xor", 9, 1), ("count_xor", 9, 1)]),
        (5, [31, 0, 16, 1, 2, 4, 8, 15], [("rank", 8), ("interval", 0, 31, 8), ("xor", 31, 0), ("count_xor", 31, 0)]),
    ]
    for _ in range(18):
        n = rng.randint(0, 4)
        size = 1 << n
        items = [rng.randrange(size) for _ in range(rng.randint(0, 8))]
        queries = []
        for _ in range(rng.randint(1, 5)):
            kind = rng.choice(["rank", "xor", "interval", "count_xor"])
            if kind == "rank":
                queries.append(("rank", rng.randint(1, len(items) + 2)))
            elif kind == "xor":
                queries.append(("xor", rng.randrange(size), rng.randint(0, 2)))
            elif kind == "interval":
                lo = rng.randrange(size)
                hi = rng.randrange(size)
                if lo > hi:
                    lo, hi = hi, lo
                queries.append(("interval", lo, hi, rng.randint(1, len(items) + 2)))
            else:
                queries.append(("count_xor", rng.randrange(size), rng.randint(0, 2)))
        cases.append((n, items, queries))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 22
        size = 1 << n
        items = [rng.randrange(size) for _ in range(400000)]
        queries = []
        for _ in range(800):
            kind = rng.choice(["rank", "xor", "interval", "count_xor"])
            if kind == "rank":
                queries.append(("rank", rng.randint(1, len(items) + 5)))
            elif kind == "xor":
                queries.append(("xor", rng.randrange(size), rng.randint(0, 3)))
            elif kind == "interval":
                lo = rng.randrange(size)
                hi = rng.randrange(size)
                if lo > hi:
                    lo, hi = hi, lo
                queries.append(("interval", lo, hi, rng.randint(1, len(items) + 5)))
            else:
                queries.append(("count_xor", rng.randrange(size), rng.randint(0, 3)))
        cases.append((n, items, queries))
    return cases
