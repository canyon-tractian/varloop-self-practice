import math

SPEC = '''
kth_interleaving_merge_query(lists, k)

You are given `lists`, a list of `m` sorted nondecreasing lists of integers. Elements from different lists are pairwise distinct; a list may contain repeated values. An interleaving is a sequence of integers produced by repeatedly taking the next element from one nonempty list, preserving the order inside each list. Interleavings are ordered lexicographically by their integer sequences. Return the kth interleaving (1-based) as a list of integers. If k is not a positive integer or k is greater than the number of interleavings, return None.

Limits: 1 <= m <= 4; each list length is 0..12; values are integers in [-10^9, 10^9]; k is an integer. The number of interleavings can exceed 10^18. A correct solution must handle the largest inputs in about one second.

Example: lists = [[1, 2], [3, 4]], k = 2. The interleavings in lexicographic order begin [1, 2, 3, 4], [1, 3, 2, 4], ..., so the function returns [1, 3, 2, 4].
'''

ENTRY = "kth_interleaving_merge_query"

def brute(lists, k):
    if not isinstance(k, int) or isinstance(k, bool):
        return None
    if k < 1:
        return None
    lists = [list(map(int, l)) for l in lists]

    def gen(current, remaining):
        if not any(remaining):
            yield tuple(current)
            return
        heads = [(l[0], i) for i, l in enumerate(remaining) if l]
        minv = min(h[0] for h in heads)
        for v, i in heads:
            if v != minv:
                continue
            new_remaining = [l[1:] if j == i else l for j, l in enumerate(remaining)]
            yield from gen(current + [v], new_remaining)

    count = 0
    for seq in gen([], lists):
        count += 1
        if count == k:
            return list(seq)
    return None

def gen_small(rng):
    tuples = [
        ([], 1),
        ([], 2),
        ([[]], 1),
        ([[]], 2),
        ([[7]], 1),
        ([[7]], 2),
        ([[5, 5, 9]], 1),
        ([[5, 5, 9]], 2),
        ([[1, 2], [3, 4]], 1),
        ([[1, 2], [3, 4]], 6),
        ([[1, 2], [3, 4]], 7),
        ([[10, 20], [30, 40], [50, 60]], 1),
        ([[10, 20], [30, 40], [50, 60]], 20),
        ([[10, 20], [30, 40], [50, 60]], 91),
        ([[100, 200], [300, 400]], 3),
        ([[100, 200], [300, 400]], 7),
    ]
    while len(tuples) < 30:
        m = rng.choice([1, 2, 3])
        lengths = [rng.randint(0, 2) for _ in range(m)]
        if sum(lengths) == 0:
            tuples.append(([[] for _ in range(m)], 1))
            continue
        values = list(range(1, 40))
        rng.shuffle(values)
        lists = []
        pos = 0
        for L in lengths:
            if L == 0:
                lists.append([])
                continue
            if L >= 2 and rng.random() < 0.3:
                v = values[pos]
                pos += 1
                lists.append([v] * L)
            else:
                lists.append(sorted(values[pos:pos + L]))
                pos += L
        total = sum(lengths)
        denom = 1
        for L in lengths:
            denom *= math.factorial(L)
        num = math.factorial(total) // denom
        k = rng.randint(1, num + 1)
        tuples.append((lists, k))
    return tuples

def gen_large(rng):
    lists3 = [list(range(1, 13)), list(range(100, 112)), list(range(200, 212))]
    total3 = math.factorial(36)
    for L in [12, 12, 12]:
        total3 //= math.factorial(L)

    lists4 = [list(range(1000 + 100 * i, 1000 + 100 * i + 8)) for i in range(4)]
    total4 = math.factorial(32)
    for L in [8, 8, 8, 8]:
        total4 //= math.factorial(L)

    return [
        (lists3, 1),
        (lists3, total3 - 1),
        (lists4, total4 // 2),
    ]
