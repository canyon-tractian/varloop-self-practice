SPEC = '''
prefix_xor_rolling_median_count_batch(a, k, thresholds)

Given a circular array a of length n, a window size k, and a list of thresholds,
for every starting index i in [0, n), consider the circular window
W_i = [a[(i + j) % n] for j in range(k)].

Sort W_i ascending as b. Define the median xor as:
- b[k // 2] if k is odd;
- b[k // 2 - 1] ^ b[k // 2] if k is even.

For each threshold t in thresholds, count windows whose median xor is
below t, equal to t, or above t.

Return a list of [below, equal, above] lists, one for each threshold,
in the same order as thresholds.

Rules:
- n = len(a); 0 <= n <= 100000.
- 1 <= k <= n and k <= 200.
- 0 <= a[i] <= 10**9.
- thresholds is a list of length 0..50; each threshold is an integer 0..10**9.
- If n == 0 or k is invalid, return [[0, 0, 0] for each threshold].
- If thresholds is empty, return [].
- Return only plain Python lists of ints.
- The solution must handle the largest allowed sizes in about a second.

Worked example:
a = [1, 2, 3, 4]
k = 2
thresholds = [3, 4]

Windows and median xors:
start 0: [1, 2] -> 1 ^ 2 = 3
start 1: [2, 3] -> 2 ^ 3 = 1
start 2: [3, 4] -> 3 ^ 4 = 7
start 3: [4, 1] -> 1 ^ 4 = 5

For threshold 3: below=1, equal=1, above=2 -> [1, 1, 2]
For threshold 4: below=2, equal=0, above=2 -> [2, 0, 2]

Return: [[1, 1, 2], [2, 0, 2]]
'''

ENTRY = "prefix_xor_rolling_median_count_batch"

def brute(a, k, thresholds):
    n = len(a)
    if n == 0 or k < 1 or k > n:
        return [[0, 0, 0] for _ in thresholds]
    counts = [[0, 0, 0] for _ in thresholds]
    for start in range(n):
        w = [a[(start + j) % n] for j in range(k)]
        b = sorted(w)
        if k % 2 == 1:
            med = b[k // 2]
        else:
            med = b[k // 2 - 1] ^ b[k // 2]
        for idx, t in enumerate(thresholds):
            if med < t:
                counts[idx][0] += 1
            elif med == t:
                counts[idx][1] += 1
            else:
                counts[idx][2] += 1
    return counts

def gen_small(rng):
    cases = [
        ([], 1, [0]),
        ([], 1, []),
        ([5], 1, [5]),
        ([5], 1, [4, 5, 6]),
        ([1, 2], 2, [3]),
        ([1, 2], 2, [2]),
        ([1, 2], 2, [4]),
        ([7, 7, 7], 3, [7]),
        ([0, 10**9], 2, [10**9]),
        ([10**9, 0], 2, [10**9]),
        ([1, 2, 3, 4], 2, [3, 4]),
        ([3, 1, 2], 3, [2]),
        ([2, 2, 2, 2], 4, [0]),
        ([9, 8, 7, 6, 5], 5, [7]),
        ([1, 3, 5, 7, 9], 5, [5]),
        ([4, 4, 1, 1], 2, [5]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        a = [rng.randint(0, 20) for _ in range(n)]
        if n == 0:
            k = 1
        else:
            k = rng.randint(1, min(3, n))
        thresholds = [rng.randint(0, 20) for _ in range(rng.randint(0, 3))]
        cases.append((a, k, thresholds))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 100000
        a = [rng.randint(0, 10**9) for _ in range(n)]
        k = 200
        thresholds = [rng.randint(0, 10**9) for _ in range(50)]
        cases.append((a, k, thresholds))
    return cases
