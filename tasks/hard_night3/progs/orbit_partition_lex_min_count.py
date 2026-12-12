import itertools

SPEC = '''orbit_partition_lex_min_count(n, labels, allowed, deps)

Items are numbered 0 through n-1. labels[i] is the string label of item i.
A block is a nonempty tuple of distinct item indices, stored sorted ascending.
The label of a block is the tuple of labels of its items in ascending item order.
A partition is a list of blocks, with blocks ordered by their first item.
The label of a partition is the tuple of block labels in that block order.
Partitions are compared lexicographically by their labels.

A partition is valid when:
- every item is covered exactly once;
- every block is exactly one tuple from allowed, after sorting that tuple;
- for every dependency (i, j) in deps, the block containing i comes before the block containing j;
  if i and j are in the same block, the dependency is satisfied.

Return the number of valid partitions whose partition label is lexicographically minimum.
Return 0 if no valid partition exists.

Limits: n <= 19; labels has length n; each label is a lowercase string of length 1 to 3;
allowed has at most 80 tuples; deps has at most 80 ordered pairs.
A correct solution must handle the largest inputs in about a second.

Worked example:
orbit_partition_lex_min_count(3, ['a', 'a', 'a'], [(0, 1), (2,), (0, 2), (1,)], []) == 2
The two valid partitions are [(0, 1), (2,)] and [(0, 2), (1,)]; both have label (('a', 'a'), ('a',)).
'''

ENTRY = "orbit_partition_lex_min_count"


def brute(n, labels, allowed, deps):
    allowed_blocks = set()
    for block in allowed:
        b = tuple(sorted(set(block)))
        if b:
            allowed_blocks.add(b)

    dep_set = set(deps)
    best = None
    count = 0
    blocks = []

    def rec(remaining):
        nonlocal best, count
        if not remaining:
            key = tuple(tuple(labels[i] for i in block) for block in blocks)
            pos = {}
            for idx, block in enumerate(blocks):
                for i in block:
                    pos[i] = idx
            ok = True
            for i, j in dep_set:
                if pos[i] >= pos[j]:
                    ok = False
                    break
            if not ok:
                return
            if best is None or key < best:
                best = key
                count = 1
            elif key == best:
                count += 1
            return

        m = min(remaining)
        for block in allowed_blocks:
            if m not in block:
                continue
            if not set(block) <= remaining:
                continue
            blocks.append(block)
            rec(remaining - set(block))
            blocks.pop()

    rec(set(range(n)))
    return count


def gen_small(rng):
    cases = [
        (0, [], [], []),
        (1, ['a'], [(0,)], []),
        (2, ['b', 'a'], [(0,), (1,), (0, 1)], []),
        (3, ['a', 'a', 'a'], [(0, 1), (2,), (0, 2), (1,)], []),
        (3, ['a', 'b', 'a'], [(0,), (1,), (2,), (0, 2)], [(0, 1)]),
        (4, ['z', 'a', 'z', 'a'], [(0,), (1,), (2,), (3,), (0, 2), (1, 3)], [(0, 1), (2, 3)]),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 6)
        labels = [rng.choice(['a', 'b', 'c']) for _ in range(n)]
        allowed = []
        for size in (1, 2):
            for combo in itertools.combinations(range(n), size):
                p = 0.85 if size == 1 else 0.25
                if rng.random() < p:
                    allowed.append(combo)
        if not allowed:
            allowed = [(i,) for i in range(n)]
        deps = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.12:
                    deps.append((i, j))
        cases.append((n, labels, allowed, deps))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 19
        labels = [rng.choice(['a', 'b', 'c']) for _ in range(n)]
        allowed = [(i,) for i in range(n)]
        for combo in itertools.combinations(range(n), 2):
            if rng.random() < 0.05:
                allowed.append(combo)
        for combo in itertools.combinations(range(n), 3):
            if rng.random() < 0.001:
                allowed.append(combo)
        deps = []
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.015:
                    deps.append((i, j))
        cases.append((n, labels, allowed, deps))
    return cases
