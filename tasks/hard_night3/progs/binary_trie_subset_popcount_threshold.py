import random

SPEC = '''binary_trie_subset_popcount_threshold(n, vectors, updates, thresholds)

You are given n bits and a collection of basis vectors. Apply the update list to the initial set of vectors to obtain the final set F. Consider all distinct XOR (subset-sum) vectors of F, including the empty subset (0). Build a binary trie from these length-n bitstrings, most significant bit first. A node's popcount is the number of 1 bits in the prefix path from the root to that node; the root has popcount 0. For each threshold t in thresholds, return the number of trie nodes, including the root, whose popcount is at most t. Return a list with one integer per threshold, in the same order. Thresholds may contain duplicates.

Rules:
- vectors is a list of distinct integers v with 0 <= v < 2^n.
- updates is a list of operations, each either ('add', v) or ('remove', v). Add inserts v if it is absent; remove deletes v if it is present. Inputs are valid.
- thresholds is a nonempty list of integers t with 0 <= t <= n.
- The final set F is the result of applying updates to vectors.
- Subset sums are XORs of arbitrary subsets of F.
- The trie contains exactly the distinct subset sums as length-n bitstrings.
- Count every trie node, including the root, whose prefix popcount is <= t.

Input size limits:
- 1 <= n <= 20.
- len(vectors) <= 120.
- len(updates) <= 80.
- The final set size is at most 200.
- 1 <= len(thresholds) <= 21.
- A solution must handle the largest cases in about a second.

Worked example:
binary_trie_subset_popcount_threshold(2, [1, 2], [], [0, 1, 2])
returns [3, 6, 7].
The subset sums are 0, 1, 2, 3. The trie has 7 nodes: root, "0", "1", "00", "01", "10", "11". Their popcounts are 0, 0, 1, 0, 1, 1, 2. Thus threshold 0 counts 3 nodes, threshold 1 counts 6 nodes, and threshold 2 counts all 7 nodes.
'''

ENTRY = "binary_trie_subset_popcount_threshold"


def brute(n, vectors, updates, thresholds):
    s = set(vectors)
    for op, v in updates:
        if op == 'add':
            s.add(v)
        elif op == 'remove':
            s.discard(v)

    vec = list(s)
    sums = set()
    for mask in range(1 << len(vec)):
        x = 0
        for i in range(len(vec)):
            if (mask >> i) & 1:
                x ^= vec[i]
        sums.add(x)

    root = {'children': {}, 'pop': 0}
    for x in sums:
        node = root
        for b in range(n - 1, -1, -1):
            bit = (x >> b) & 1
            child = node['children'].get(bit)
            if child is None:
                child = {'children': {}, 'pop': node['pop'] + bit}
                node['children'][bit] = child
            node = child

    counts = {t: 0 for t in thresholds}

    def visit(node):
        p = node['pop']
        for t in thresholds:
            if p <= t:
                counts[t] += 1
        for child in node['children'].values():
            visit(child)

    visit(root)
    return [counts[t] for t in thresholds]


def _random_small_case(rng):
    n = rng.randint(1, 4)
    size = rng.randint(0, 4)
    vectors = rng.sample(list(range(1 << n)), size)
    s = set(vectors)
    updates = []
    for _ in range(rng.randint(0, 4)):
        if s and rng.random() < 0.5:
            v = rng.choice(list(s))
            updates.append(('remove', v))
            s.remove(v)
        else:
            candidates = [v for v in range(1 << n) if v not in s]
            if not candidates:
                continue
            v = rng.choice(candidates)
            updates.append(('add', v))
            s.add(v)
    thresholds = sorted(set(rng.sample(list(range(n + 1)), rng.randint(1, n + 1))))
    return (n, vectors, updates, thresholds)


def gen_small(rng):
    cases = [
        (1, [], [], [0, 1]),
        (1, [1], [], [0, 1]),
        (2, [1, 2], [], [0, 1, 2]),
        (2, [1, 2], [('remove', 2)], [0, 1, 2]),
        (2, [1], [('add', 2)], [0, 1, 2]),
        (2, [1], [('add', 2), ('remove', 2)], [0, 1, 2]),
        (2, [3], [], [0, 1, 2]),
        (3, [1, 2, 4], [], [0, 1, 2, 3]),
        (3, [5, 6], [], [0, 1, 2, 3]),
        (4, [1, 2, 4, 8], [], [0, 4]),
        (1, [1], [], [1, 1]),
        (2, [1, 2], [], [2, 2, 0]),
        (3, [7], [], [0, 3]),
        (4, [15], [], [0, 4]),
    ]
    while len(cases) < 25:
        cases.append(_random_small_case(rng))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20
        vectors = rng.sample(list(range(1 << n)), 120)
        s = set(vectors)
        updates = []
        for _ in range(80):
            if s and rng.random() < 0.45:
                v = rng.choice(list(s))
                updates.append(('remove', v))
                s.remove(v)
            else:
                candidates = [v for v in range(1 << n) if v not in s]
                if not candidates:
                    continue
                v = rng.choice(candidates)
                updates.append(('add', v))
                s.add(v)
        thresholds = list(range(n + 1))
        cases.append((n, vectors, updates, thresholds))
    return cases
