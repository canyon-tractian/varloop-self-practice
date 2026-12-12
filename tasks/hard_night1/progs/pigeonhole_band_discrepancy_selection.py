import itertools

SPEC = '''
pigeonhole_band_discrepancy_selection(bins, threshold)

You are given `bins`, a list of disjoint bins. Each bin contains exactly two candidate integers. Choose exactly one candidate from every bin.

Let `chosen[i]` be the candidate chosen from bin `i`. Bins with even 0-based index contribute to the even sum; bins with odd 0-based index contribute to the odd sum. The absolute difference between those two sums must be strictly below `threshold`.

Return the maximum possible score, where score is the sum of the chosen candidates. If no choice satisfies the constraint, return -1.

Rules:
- `bins` is a list of lists; every inner list has length exactly 2.
- Every candidate integer is in the range 0..30.
- `threshold` is an integer in the range 1..25.
- The number of bins is at most 150.
- The largest inputs must be handled in about a second.
- Return an integer.

Worked example:
bins = [[10, 1], [5, 8], [3, 9]]
threshold = 3

The best valid choice is bin 0 -> 1, bin 1 -> 8, bin 2 -> 9.
Even sum = 1 + 9 = 10, odd sum = 8, absolute difference = 2 < 3.
Score = 1 + 8 + 9 = 18.

Return 18.
'''

ENTRY = "pigeonhole_band_discrepancy_selection"


def brute(bins, threshold):
    best = None
    for choice in itertools.product(*[range(2) for _ in bins]):
        chosen = [bins[i][choice[i]] for i in range(len(bins))]
        even_sum = sum(chosen[i] for i in range(len(chosen)) if i % 2 == 0)
        odd_sum = sum(chosen[i] for i in range(len(chosen)) if i % 2 == 1)
        if abs(even_sum - odd_sum) < threshold:
            score = sum(chosen)
            if best is None or score > best:
                best = score
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        ([], 1),
        ([[0, 7]], 1),
        ([[0, 7]], 2),
        ([[3, 4]], 1),
        ([[2, 5], [1, 8]], 2),
        ([[2, 5], [1, 8]], 4),
        ([[1, 2], [2, 1]], 2),
        ([[1, 2], [1, 2]], 1),
        ([[1, 3], [2, 2]], 2),
        ([[0, 30], [0, 30], [0, 30]], 31),
        ([[30, 0], [30, 0], [30, 0]], 1),
        ([[5, 5], [5, 5]], 1),
        ([[0, 10], [10, 0], [0, 10], [10, 0]], 2),
        ([[7, 8], [8, 7], [7, 8]], 2),
        ([[1, 9], [9, 1], [1, 9], [9, 1]], 3),
        ([[4, 4], [4, 4], [4, 4]], 1),
        ([[2, 6], [6, 2]], 5),
        ([[0, 1], [1, 0], [0, 1]], 1),
        ([[9, 0], [0, 9]], 10),
        ([[3, 3], [3, 3], [3, 3], [3, 3]], 1),
    ]
    while len(cases) < 28:
        m = rng.randint(0, 5)
        bins = [[rng.randint(0, 9), rng.randint(0, 9)] for _ in range(m)]
        threshold = rng.randint(1, 6)
        cases.append((bins, threshold))
    return cases


def gen_large(rng):
    cases = []
    for threshold in (1, 12, 25):
        bins = [[rng.randint(0, 30), rng.randint(0, 30)] for _ in range(150)]
        cases.append((bins, threshold))
    return cases
