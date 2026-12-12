SPEC = '''
persistent_trie_range_clear_lazy_batch(n, initial, ops)

Keys are integers from 0 to 2^n - 1, represented by n-bit binary strings. A state is a set of present keys. Version 0 starts with exactly the keys in `initial` present; all other keys are absent.

`ops` is a list of operations applied in order. Each operation is a tuple:
- ("clear", l, r): in the current version, make every key k with l <= k <= r absent. This creates a new version; the old version remains available.
- ("query", ver, key): ask whether `key` is present in version `ver`. `ver` may be any version from 0 through the current version.

The function returns a list of integers, one for each query operation, in the order the queries appear: 1 if the key is present in the requested version, otherwise 0. It does not return versions, node counts, or anything else.

Rules:
- Keys are integers, not strings.
- `initial` contains distinct keys in [0, 2^n - 1].
- A clear operation only removes presence; it does not add keys.
- A query does not create a new version.
- Old versions remain unchanged after later clear operations.

Input size limits:
- 1 <= n <= 22.
- 0 <= len(initial) <= 2000.
- 1 <= len(ops) <= 100000.
- At most 50000 clear operations and at most 50000 query operations.
- For clear, 0 <= l <= r < 2^n.
- For query, 0 <= ver <= current version and 0 <= key < 2^n.
- The largest allowed inputs must be processed in about a second.

Worked example:
persistent_trie_range_clear_lazy_batch(3, [1, 5, 6], [("clear", 4, 6), ("query", 0, 5), ("query", 1, 5), ("query", 1, 6), ("query", 1, 7)])
returns [1, 0, 0, 0].
'''

ENTRY = "persistent_trie_range_clear_lazy_batch"

def brute(n, initial, ops):
    size = 1 << n
    cur = [0] * size
    for k in initial:
        cur[k] = 1
    versions = [cur]
    answers = []
    for op in ops:
        if op[0] == "clear":
            _, l, r = op
            new = cur.copy()
            for k in range(l, r + 1):
                new[k] = 0
            cur = new
            versions.append(cur)
        elif op[0] == "query":
            _, ver, key = op
            answers.append(versions[ver][key])
        else:
            raise ValueError("unknown operation")
    return answers

def gen_small(rng):
    cases = []
    cases.append((1, [], [("query", 0, 0), ("query", 0, 1)]))
    cases.append((1, [0, 1], [("clear", 0, 1), ("query", 1, 0), ("query", 1, 1), ("query", 0, 0), ("query", 0, 1)]))
    cases.append((2, [2], [("clear", 2, 2), ("query", 1, 2), ("query", 0, 2)]))
    cases.append((2, [0, 3], [("clear", 0, 3), ("query", 1, 0), ("query", 1, 1), ("query", 1, 2), ("query", 1, 3)]))
    cases.append((3, [1, 5, 6], [("clear", 4, 6), ("query", 0, 5), ("query", 1, 5), ("query", 1, 6), ("query", 1, 7)]))
    cases.append((3, [0, 7], [("clear", 0, 7), ("query", 1, 0), ("query", 1, 7), ("query", 0, 0), ("query", 0, 7)]))
    cases.append((4, [5, 10, 13], [("clear", 4, 8), ("clear", 8, 12), ("query", 2, 5), ("query", 2, 10), ("query", 2, 13), ("query", 1, 10)]))
    cases.append((4, [0], [("query", 0, 0), ("clear", 1, 15), ("query", 1, 0), ("query", 1, 1)]))
    cases.append((5, list(range(0, 32, 2)), [("clear", 0, 31), ("query", 1, 0), ("query", 1, 30), ("query", 0, 0), ("query", 0, 30)]))
    cases.append((6, [1, 2, 4, 8, 16, 31], [("clear", 1, 16), ("query", 1, 1), ("query", 1, 2), ("query", 1, 4), ("query", 1, 8), ("query", 1, 16), ("query", 1, 17), ("query", 1, 31)]))
    cases.append((7, [3, 4, 5, 6, 7], [("clear", 3, 7), ("query", 1, 2), ("query", 1, 3), ("query", 1, 7), ("query", 1, 8)]))
    cases.append((8, [0, 255], [("clear", 0, 255), ("query", 1, 0), ("query", 1, 255)]))
    for _ in range(30):
        n = rng.randint(1, 8)
        size = 1 << n
        initial = sorted(rng.sample(range(size), rng.randint(0, min(size, 12))))
        ops = []
        ver = 0
        for _ in range(rng.randint(1, 60)):
            if rng.random() < 0.45:
                l = rng.randint(0, size - 1)
                r = rng.randint(l, size - 1)
                ops.append(("clear", l, r))
                ver += 1
            else:
                qv = rng.randint(0, ver)
                key = rng.randint(0, size - 1)
                ops.append(("query", qv, key))
        cases.append((n, initial, ops))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 22
        size = 1 << n
        initial = sorted(rng.sample(range(size), 2000))
        ops = []
        ver = 0
        clear_count = 0
        query_count = 0
        while len(ops) < 100000:
            if clear_count < 50000 and (query_count >= 50000 or rng.random() < 0.5):
                l = rng.randint(0, size - 1)
                r = rng.randint(l, size - 1)
                ops.append(("clear", l, r))
                ver += 1
                clear_count += 1
            else:
                qv = rng.randint(0, ver)
                key = rng.randint(0, size - 1)
                ops.append(("query", qv, key))
                query_count += 1
        cases.append((n, initial, ops))
    return cases
