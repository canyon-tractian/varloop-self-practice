import math
import itertools

SPEC = '''
prefix_length_lcm_residue_covering_set(a, m, targets, weights)

You are given:
- a: a list of n positive integers.
- m: an integer modulus, 2 <= m <= 1000000007.
- targets: a list of distinct residues r with 0 <= r < m.
- weights: a list of n nonnegative integers.

For a chosen set S of indices i in [0, n), consider every unordered pair i < j in S and compute lcm(a[i], a[j]) % m. The chosen set covers a target r if at least one such pair has residue r.

Return a tuple (total_weight, chosen_indices), where:
- chosen_indices is a sorted list of indices whose pairwise lcm residues cover every target in targets;
- total_weight is the sum of weights[i] for i in chosen_indices;
- among all minimum-weight covering sets, return the one with the lexicographically smallest sorted index list;
- if no such set exists, return (None, []);
- if targets is empty, return (0, []).

Input size limits: 0 <= n <= 3000, 2 <= m <= 1000000007, 0 <= len(targets) <= 3, and weights are nonnegative integers. The solution must handle the largest sizes in about one second.

Worked example:
prefix_length_lcm_residue_covering_set([2, 3, 4], 7, [6, 4], [5, 1, 2])
returns (8, [0, 1, 2]).
Reason: lcm(2, 3) % 7 = 6 and lcm(2, 4) % 7 = 4, so indices 0, 1, and 2 are needed; their weight sum is 5 + 1 + 2 = 8.
'''

ENTRY = "prefix_length_lcm_residue_covering_set"

def brute(a, m, targets, weights):
    n = len(a)
    best = None
    for size in range(0, n + 1):
        for idxs in itertools.combinations(range(n), size):
            residues = set()
            for x in range(size):
                for y in range(x + 1, size):
                    residues.add(math.lcm(a[idxs[x]], a[idxs[y]]) % m)
            if set(targets).issubset(residues):
                weight = sum(weights[i] for i in idxs)
                candidate = (weight, list(idxs))
                if best is None or weight < best[0] or (weight == best[0] and list(idxs) < best[1]):
                    best = candidate
    if best is None:
        return (None, [])
    return best

def gen_small(rng):
    cases = [
        ([], 2, [], []),
        ([], 3, [1], []),
        ([5], 3, [], [7]),
        ([2, 3], 7, [6], [1, 2]),
        ([2, 4], 5, [4], [9, 1]),
        ([6, 10], 5, [0], [4, 5]),
        ([2, 3, 4], 7, [6, 4], [5, 1, 2]),
        ([2, 3, 5], 7, [1, 2], [1, 2, 3]),
        ([2, 4, 8], 7, [4, 1], [3, 1, 2]),
        ([2, 3, 4, 6], 7, [6, 5], [2, 2, 2, 2]),
    ]
    while len(cases) < 25:
        n = rng.randint(0, 6)
        m = rng.randint(2, 9)
        a = [rng.randint(1, 20) for _ in range(n)]
        k = rng.randint(0, min(3, m))
        targets = rng.sample(list(range(m)), k)
        weights = [rng.randint(0, 5) for _ in range(n)]
        cases.append((a, m, targets, weights))
    return cases

def gen_large(rng):
    m = 10 ** 9 + 7
    limit = 30000
    sieve = [True] * (limit + 1)
    sieve[0] = False
    sieve[1] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            for j in range(i * i, limit + 1, i):
                sieve[j] = False
    primes = [i for i, ok in enumerate(sieve) if ok][:3000]
    cases = []
    for _ in range(3):
        a = list(primes)
        targets = []
        for t in range(3):
            i = t * 1000
            targets.append((a[i] * a[i + 1]) % m)
        weights = [rng.randint(0, 100) for _ in range(3000)]
        cases.append((a, m, targets, weights))
    return cases
