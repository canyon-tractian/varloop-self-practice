```python
SPEC = '''
staircase_energy_lexicographic_cover_count(weights, energies, budget)

You are given n leaves indexed 0, 1, ..., n-1. Leaf i has positive integer weight weights[i] (1..3) and nonnegative integer energy energies[i] (0..1). A cover is a subset S of leaves whose weights sum exactly to budget. If budget is 0, the empty subset is a cover.

For a cover S define:
- energy(S) = sum of energies[i] for i in S
- size(S) = |S|
- index_sum(S) = sum of i for i in S

The lexicographic optimum is the smallest triple (energy(S), size(S), index_sum(S)) among all covers, compared componentwise. Return the number of covers S that attain the lexicographic optimum. If no cover exists, return 0.

Limits: 0 <= n <= 28; 0 <= budget <= 40; weights[i] in {1, 2, 3}; energies[i] in {0, 1}. The solution must handle n = 28 in about one second.

Worked example: weights = [1, 2, 2, 3], energies = [0, 0, 0, 0], budget = 4. The covers are {0, 3} and {1, 2}; both have (energy, size, index_sum) = (0, 2, 3), which is minimal. Return 2.
'''

ENTRY = "staircase_energy_lexicographic_cover_count"

def brute(weights, energies, budget):
    n = len(weights)
    best = None
    count = 0
    for mask in range(1 << n):
        total_weight = 0
        total_energy = 0
        size = 0
        index_sum = 0
        for i in range(n):
            if (mask >> i) & 1:
                total_weight += weights[i]
                total_energy += energies[i]
                size += 1
                index_sum += i
        if total_weight != budget:
            continue
        key = (total_energy, size, index_sum)
        if best is None or key < best:
            best = key
            count = 1
        elif key == best:
            count += 1
    return count

def gen_small(rng):
    cases = [
        ([], [], 0),
        ([], [], 1),
        ([1], [0], 0),
        ([1], [0], 1),
        ([1], [0], 2),
        ([2], [1], 2),
        ([1, 1], [0, 0], 2),
        ([1, 1], [0, 1], 2),
        ([1, 2, 2, 3], [0, 0, 0, 0], 4),
        ([1, 2, 2, 3], [0, 0, 0, 1], 4),
        ([1, 1, 1, 1], [0, 0, 0, 1], 2),
        ([1, 1, 1, 1], [0, 0, 0, 0], 2),
        ([2, 2, 2], [1, 0, 1], 4),
        ([1, 2, 3], [1, 0, 1], 6),
        ([1, 2, 3], [1, 0, 1], 3),
        ([3, 1, 2], [0, 1, 0], 4),
        ([1, 1, 2], [0, 1, 0], 2),
        ([1, 1, 1, 1, 1], [0, 0, 0, 0, 1], 4),
        ([1, 1, 1, 1, 1], [1, 1, 1, 1, 1], 3),
        ([2, 2, 1, 1], [0, 1, 0, 1], 4),
        ([1, 2, 2, 1], [0, 0, 0, 0], 3),
        ([1, 1, 2, 2], [0, 1, 0, 1], 4),
        ([1, 2, 1, 2], [0, 0, 1, 1], 4),
        ([2, 1, 2, 1], [1, 0, 1, 0], 4),
        ([1, 1, 1, 2, 2], [0, 0, 1, 0, 1], 5),
        ([2, 2, 2, 2], [0, 0, 1, 1], 6),
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        weights = [rng.randint(1, 3) for _ in range(n)]
        energies = [rng.randint(0, 1) for _ in range(n)]
        budget = rng.randint(0, sum(weights) + 1)
        cases.append((weights, energies, budget))
    return cases

def gen_large(rng):
    n = 28
    weights1 = [1] * n
    energies1 = [0] * 20 + [1] * 8
    budget1 = 20

    weights2 = [2] * n
    energies2 = [0] * 15 + [1] * 13
    budget2 = 40

    weights3 = [1] * n
    energies3 = [0] * n
    budget3 = 14

    return [
        (weights1, energies1, budget1),
        (weights2, energies2, budget2),
        (weights3, energies3, budget3),
   