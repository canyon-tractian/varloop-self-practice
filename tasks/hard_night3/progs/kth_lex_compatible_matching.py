import itertools

SPEC = '''
kth_lex_compatible_matching: find the kth lexicographic binary labeling of n items that avoids xor conflicts in given groups.

Signature:
kth_lex_compatible_matching(n, groups, forbidden, k)

Input:
- n: integer number of items, 0 <= n <= 200.
- groups: list of g groups, 0 <= g <= 16. Each group is a nonempty list of distinct item indices from 0 to n-1.
- forbidden: list of g integers, each 0 or 1.
- k: positive integer rank, 1 <= k.

Meaning:
- Each item is labeled 0 or 1.
- For group j, compute x_j = xor of the labels of the items in group j.
- The labeling is invalid if x_j == forbidden[j] for any j; otherwise it is valid.
- Labelings are ordered lexicographically as lists of 0/1, with 0 before 1.
- Return the kth valid labeling as a list of n integers. If k is not a positive integer, or k exceeds the number of valid labelings, return None.

Limits:
- The solution must handle n = 200 and g = 16 in about a second.
- Brute force over all 2^n labelings is not acceptable for the largest inputs.

Worked example:
kth_lex_compatible_matching(3, [[0, 1, 2]], [0], 2) == [0, 1, 0]
Reason: valid labelings have odd xor; in lexicographic order they begin [0, 0, 1], [0, 1, 0], ..., so the 2nd is [0, 1, 0].
'''

ENTRY = "kth_lex_compatible_matching"

def brute(n, groups, forbidden, k):
    valid = []
    for assignment in itertools.product([0, 1], repeat=n):
        ok = True
        for group, bad in zip(groups, forbidden):
            x = 0
            for idx in group:
                x ^= assignment[idx]
            if x == bad:
                ok = False
                break
        if ok:
            valid.append(list(assignment))
    if k < 1 or k > len(valid):
        return None
    return valid[k - 1]

def gen_small(rng):
    cases = [
        (0, [], [], 1),
        (0, [], [], 2),
        (1, [], [], 1),
        (1, [], [], 2),
        (1, [], [], 3),
        (2, [[0, 1]], [1], 1),
        (2, [[0, 1]], [1], 2),
        (2, [[0, 1]], [1], 3),
        (3, [[0, 1, 2]], [0], 2),
        (3, [[0, 1, 2]], [0], 5),
        (3, [[0, 1, 2]], [1], 1),
        (4, [[0, 1], [2, 3]], [0, 1], 3),
        (4, [[0, 1], [2, 3]], [1, 0], 5),
        (5, [[0, 1, 2], [3, 4]], [1, 0], 4),
        (6, [[0, 1, 2, 3], [4, 5]], [0, 1], 7),
        (7, [[0, 1, 2, 3, 4, 5, 6]], [0], 9),
        (2, [[0], [1]], [0, 1], 2),
        (3, [[0], [1], [2]], [1, 0, 1], 3),
        (4, [[0, 1, 2, 3]], [1], 6),
        (5, [[0, 1], [2, 3, 4]], [1, 1], 8),
        (6, [[0, 2, 4], [1, 3, 5]], [0, 1], 10),
        (7, [[0, 3, 6], [1, 4], [2, 5]], [1, 0, 1], 12),
        (8, [[0, 1, 2, 3, 4, 5, 6, 7]], [0], 17),
        (1, [[0]], [0], 1),
        (1, [[0]], [1], 1),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        g = 0 if n == 0 else rng.randint(0, 3)
        groups = []
        forbidden = []
        for _ in range(g):
            size = rng.randint(1, n)
            groups.append(rng.sample(list(range(n)), size))
            forbidden.append(rng.randint(0, 1))
        k = rng.randint(1, 20)
        cases.append((n, groups, forbidden, k))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200
        g = 16
        groups = []
        forbidden = []
        for _ in range(g):
            size = rng.randint(2, 12)
            groups.append(rng.sample(list(range(n)), size))
            forbidden.append(rng.randint(0, 1))
        cases.append((n, groups, forbidden, 1))
    return cases
