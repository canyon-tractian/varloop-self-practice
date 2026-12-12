SPEC = '''
online_union_find_rollback_interval_split(n, operations, queries)

Points are labeled 0 through n-1. Initially all points are in one block.

Operations are applied in order:
- ("merge", l, r): merge every block that contains at least one point in [l, r] into a single block.
- ("split", l, r): make every point in [l, r] a singleton block. Any block that also contains points outside [l, r] keeps the outside points as one block.
- ("rollback",): undo the most recent merge or split operation. Queries and rollback operations are not undone by rollback. If there is no merge/split to undo, it is a no-op.

After all operations are applied, answer each query (i, j) with True if i and j are in different blocks at some time during the online process, including after each operation and after rollbacks, otherwise False. For i == j the answer is always False.

Return a list of booleans in the same order as queries.

Input limits:
- 1 <= n <= 200000
- 0 <= len(operations) <= 200000
- 0 <= len(queries) <= 200000
- 0 <= l <= r < n
- 0 <= i, j < n
- The solution must handle the largest sizes in about one second.

Worked example:
n = 4
operations = [("merge", 0, 3), ("split", 1, 2), ("rollback",)]
queries = [(0, 3), (0, 1), (1, 2)]

After split(1, 2), blocks are {0, 3}, {1}, {2}; after rollback they are all merged again, but the earlier separated state remains. Thus the answers are [False, True, True].
'''

ENTRY = "online_union_find_rollback_interval_split"


def brute(n, operations, queries):
    blocks = [set(range(n))]
    undo = []
    separated = set()

    def update_separated():
        loc = [-1] * n
        for bi, block in enumerate(blocks):
            for p in block:
                loc[p] = bi
        for i in range(n):
            for j in range(i + 1, n):
                if loc[i] != loc[j]:
                    separated.add((i, j))

    update_separated()

    for op in operations:
        kind = op[0]
        if kind == "rollback":
            if undo:
                blocks = undo.pop()
                update_separated()
            continue

        undo.append([set(block) for block in blocks])

        if kind == "merge":
            l, r = op[1], op[2]
            idxs = [
                bi for bi, block in enumerate(blocks)
                if any(l <= p <= r for p in block)
            ]
            merged = set()
            for bi in idxs:
                merged |= blocks[bi]
            blocks = [block for bi, block in enumerate(blocks) if bi not in idxs] + [merged]
        elif kind == "split":
            l, r = op[1], op[2]
            new_blocks = []
            for block in blocks:
                outside = {p for p in block if not (l <= p <= r)}
                inside = [p for p in block if l <= p <= r]
                if outside:
                    new_blocks.append(outside)
                for p in inside:
                    new_blocks.append({p})
            blocks = new_blocks
        else:
            raise ValueError("unknown operation")

        update_separated()

    answers = []
    for i, j in queries:
        if i == j:
            answers.append(False)
            continue
        key = (i, j) if i < j else (j, i)
        answers.append(key in separated)
    return answers


def gen_small(rng):
    cases = [
        (1, [], [(0, 0)]),
        (2, [], [(0, 1)]),
        (2, [("split", 0, 1)], [(0, 1)]),
        (3, [("merge", 0, 2), ("split", 0, 0)], [(0, 1), (1, 2)]),
        (3, [("merge", 0, 1), ("split", 0, 2)], [(0, 2)]),
        (4, [("merge", 0, 3), ("split", 1, 2)], [(0, 1), (1, 2), (2, 3), (0, 3)]),
        (3, [("split", 0, 2), ("rollback",)], [(0, 1)]),
        (3, [("rollback",)], [(0, 1)]),
        (3, [("merge", 0, 1), ("rollback",), ("split", 0, 2)], [(0, 2)]),
        (5, [("merge", 0, 4), ("split", 1, 3), ("merge", 0, 4)], [(0, 1), (0, 4)]),
        (4, [("split", 0, 0), ("split", 3, 3)], [(0, 3), (0, 1)]),
        (6, [("merge", 1, 4), ("split", 2, 3), ("rollback",), ("split", 0, 5)], [(0, 5), (1, 4), (2, 3)]),
        (2, [("merge", 0, 0), ("merge", 1, 1)], [(0, 1)]),
        (3, [("split", 1, 1)], [(0, 1), (1, 2), (0, 2)]),
        (4, [("merge", 0, 1), ("merge", 2, 3), ("split", 0, 3)], [(0, 2), (0, 1)]),
        (5, [("split", 0, 4), ("merge", 0, 4), ("split", 2, 2)], [(0, 2), (1, 3)]),
    ]

    while len(cases) < 28:
        n = rng.randint(1, 6)
        operations = []
        for _ in range(rng.randint(0, 6)):
            t = rng.random()
            if t < 0.35:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                operations.append(("merge", l, r))
            elif t < 0.7:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                operations.append(("split", l, r))
            else:
                operations.append(("rollback",))
        queries = [
            (rng.randint(0, n - 1), rng.randint(0, n - 1))
            for _ in range(rng.randint(0, 3))
        ]
        cases.append((n, operations, queries))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        operations = []
        for _ in range(200000):
            t = rng.random()
            if t < 0.4:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, min(n - 1, l + rng.randint(0, 50)))
                operations.append(("merge", l, r))
            elif t < 0.8:
                l = rng.randint(0, n - 1)
                r = rng.randint(l, min(n - 1, l + rng.randint(0, 50)))
                operations.append(("split", l, r))
            else:
                operations.append(("rollback",))
        queries = [
            (rng.randint(0, n - 1), rng.randint(0, n - 1))
            for _ in range(200000)
        ]
        cases.append((n, operations, queries))
    return cases
