SPEC = '''
weighted_merge_kth_rank(sequences, multiplicities, k)

You are given several strictly increasing integer sequences and one positive integer multiplicity for each sequence. Sequence i contributes every element repeated multiplicities[i] times. The expanded multiset is the concatenation of these repeated sequences.

Return a tuple (value, total_multiplicity):
- value is the k-th smallest element of the expanded multiset, using 1-based rank.
- total_multiplicity is the total number of copies of value in the expanded multiset, i.e. the sum of multiplicities[i] over all sequences i that contain value.

Rules:
- sequences is a list of m lists of integers.
- 1 <= m <= 30.
- Each sequence is strictly increasing. Empty sequences are allowed.
- The total number of elements across all sequences is between 1 and 30000.
- multiplicities has length m. Each multiplicity is an integer between 1 and 1000.
- Values are integers between -1000000000 and 1000000000.
- k is an integer between 1 and sum(len(sequence) * multiplicity for sequence, multiplicity in zip(sequences, multiplicities)).
- The solution must handle the largest allowed sizes in about a second.

Worked example:
sequences = [[1, 3, 5], [2, 3, 4], [3]]
multiplicities = [2, 3, 4]
k = 7
Expanded multiset sorted: [1, 1, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4, 4, 4, 5, 5]
The 7th element is 3. The value 3 occurs 2 + 3 + 4 = 9 times.
Return (3, 9).
'''

ENTRY = "weighted_merge_kth_rank"

def brute(sequences, multiplicities, k):
    expanded = []
    for seq, mult in zip(sequences, multiplicities):
        for value in seq:
            expanded.extend([value] * mult)
    expanded.sort()
    value = expanded[k - 1]
    return value, expanded.count(value)

def gen_small(rng):
    return [
        ([[7]], [1], 1),
        ([[7]], [5], 3),
        ([[7]], [5], 5),
        ([[1, 2, 3]], [2], 4),
        ([[1, 2, 3]], [3], 9),
        ([[1, 2, 3]], [1], 1),
        ([[1, 2, 3]], [1], 3),
        ([[1, 2, 3], [1, 2, 3]], [2, 3], 1),
        ([[1, 2, 3], [1, 2, 3]], [2, 3], 15),
        ([[1, 2, 3], [1, 2, 3]], [2, 3], 6),
        ([[5], []], [4, 7], 2),
        ([[], [9]], [3, 2], 2),
        ([[1, 100], [1, 50]], [1, 1], 2),
        ([[1, 100], [1, 50]], [1, 1], 4),
        ([[10, 20, 30], [10, 20, 40], [10, 30, 40]], [1, 1, 1], 5),
        ([[-5, 0, 5]], [2], 3),
        ([[-1000000000, 1000000000]], [1], 2),
        ([[1000000000]], [1000], 1000),
        ([[1], [1], [1]], [1, 1, 1], 2),
        ([[1], [1], [1]], [2, 3, 4], 5),
        ([[2, 4, 6]], [1], 2),
        ([[1, 2], [2, 3], [3, 4]], [1, 1, 1], 4),
        ([[1, 2, 3, 4], [2, 3, 4, 5]], [3, 2], 10),
        ([[1, 2, 3, 4, 5]], [10], 50),
        ([[1, 2, 3, 4, 5]], [10], 1),
        ([[3, 6, 9], [3, 6, 9]], [5, 5], 10),
        ([[1, 2, 3], [2, 3, 4], [3, 4, 5]], [2, 2, 2], 7),
        ([[1, 2, 3, 4, 5, 6]], [7], 42),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        sequences = []
        for _ in range(30):
            values = rng.sample(range(1, 1000000001), 1000)
            values.sort()
            sequences.append(values)
        multiplicities = [1000] * 30
        total = sum(len(seq) * mult for seq, mult in zip(sequences, multiplicities))
        k = rng.randint(1, total)
        cases.append((sequences, multiplicities, k))
    return cases
