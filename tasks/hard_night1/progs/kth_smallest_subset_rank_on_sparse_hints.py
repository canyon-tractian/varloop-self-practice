import itertools

SPEC = '''
kth_smallest_subset_rank_on_sparse_hints(n, weights, adj, hints, budget, k)

You are given n items labeled 0..n-1. Item i has integer weight weights[i]. The adjacency relation adj is a list of length n; adj[i] contains labels j such that item i must appear before item j in any valid ordering. A subset S is realizable iff:
- popcount(S) <= budget, where popcount counts set bits in the bitmask of S;
- for every hint (mask, label) in hints, if mask == S then label equals the sum of weights[i] for i in S.

For a realizable nonempty subset S, consider every linear extension of S under the adjacency relation restricted to S: an ordering of S is valid iff whenever j is in adj[i] and both i and j are in S, then i comes before j. If the restricted adjacency graph has a cycle, S has no valid ordering and contributes nothing. For each valid ordering, compute the nonempty prefix sums of weights in that order. The realizable prefix sums are the set of distinct values produced by all realizable subsets and all valid orderings.

Return the kth smallest distinct realizable prefix sum, with k starting at 1. k is guaranteed to be valid. The empty subset contributes nothing.

Input limits: 1 <= n <= 80; 1 <= weights[i] <= 9; adj is a list of length n with entries 0 <= j < n and no self loops; hints has at most 8 entries [mask, label], where mask is an integer bitmask over n bits and label is an integer; 1 <= budget <= 3; k is between 1 and the number of distinct realizable prefix sums. The largest cases must be handled in about a second.

Worked example:
kth_smallest_subset_rank_on_sparse_hints(3, [2, 1, 3], [[1], [], []], [], 2, 2)
The realizable prefix sums are {1, 2, 3, 4, 5}; the 2nd smallest is 2.
'''

ENTRY = "kth_smallest_subset_rank_on_sparse_hints"

def brute(n, weights, adj, hints, budget, k):
    hint_map = {}
    for mask, label in hints:
        hint_map[mask] = label

    values = set()
    for mask in range(1, 1 << n):
        if bin(mask).count('1') > budget:
            continue
        items = [i for i in range(n) if ((mask >> i) & 1)]
        total = sum(weights[i] for i in items)
        if mask in hint_map and hint_map[mask] != total:
            continue

        for perm in itertools.permutations(items):
            pos = {item: idx for idx, item in enumerate(perm)}
            ok = True
            for i in items:
                for j in adj[i]:
                    if j in pos and pos[i] >= pos[j]:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                continue

            acc = 0
            for item in perm:
                acc += weights[item]
                values.add(acc)

    return sorted(values)[k - 1]

def gen_small(rng):
    cases = [
        (1, [5], [[]], [], 1, 1),
        (2, [1, 2], [[1], []], [], 1, 1),
        (2, [2, 1], [[], []], [], 2, 1),
        (3, [1, 1, 2], [[], [], []], [], 2, 1),
        (3, [9, 9, 9], [[], [], []], [], 2, 1),
        (2, [1, 2], [[], []], [[3, 100]], 2, 1),
        (2, [1, 2], [[], []], [[3, 3]], 2, 1),
        (2, [5, 1], [[1], []], [], 2, 1),
        (2, [5, 1], [[1], [0]], [], 2, 1),
        (3, [1, 2, 3], [[1], [2], []], [], 2, 1),
        (3, [4, 4, 4], [[1], [2], []], [], 3, 1),
        (4, [1, 2, 3, 4], [[], [], [], []], [], 3, 1),
        (2, [7, 7], [[], []], [[3, 14]], 2, 1),
        (3, [2, 2, 2], [[], [], []], [[7, 6]], 3, 1),
        (3, [2, 2, 2], [[], [], []], [[7, 5]], 3, 1),
        (2, [3, 3], [[1], []], [], 2, 1),
    ]
    for _ in range(18):
        n = rng.randint(1, 4)
        weights = [rng.randint(1, 4) for _ in range(n)]
        adj = [
            [j for j in range(n) if j != i and rng.random() < 0.25]
            for i in range(n)
        ]
        hints = []
        for _ in range(rng.randint(0, 2)):
            mask = rng.randint(1, (1 << n) - 1)
            label = rng.randint(1, 20)
            hints.append([mask, label])
        budget = rng.randint(1, 2)
        cases.append((n, weights, adj, hints, budget, 1))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 80
        weights = [rng.randint(1, 9) for _ in range(n)]
        adj = [[i + 1] if i < n - 1 else [] for i in range(n)]
        hints = [[15, rng.randint(1, 100)]]
        budget = 3

        hint_map = {mask: label for mask, label in hints}
        values = set()
        for size in (1, 2, 3):
            for combo in itertools.combinations(range(n), size):
                mask = 0
                total = 0
                for i in combo:
                    mask |= 1 << i
                    total += weights[i]
                if mask in hint_map and hint_map[mask] != total:
                    continue
                acc = 0
                for i in combo:
                    acc += weights[i]
                    values.add(acc)

        k = rng.randint(1, len(values))
        cases.append((n, weights, adj, hints, budget, k))
    return cases
