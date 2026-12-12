SPEC = '''xor_prefix_majority_window_count(a, k)

Given a binary list a of length n (each element is 0 or 1) and a positive integer window size k, count the number of fixed-size windows a[i:i+k], for i = 0, 1, ..., n-k, whose majority bit agrees with the xor of the window.

Definitions:
- ones = number of 1s in the window; zeros = k - ones.
- majority bit: 1 if ones > zeros, 0 if zeros > ones, and 0 if ones == zeros (tie-break to 0).
- xor of the window: ones % 2.
- A window "agrees" when majority bit == xor of the window.

Return the count as an int. If k <= 0 or k > n, return 0.

Limits: 0 <= n <= 500000, 1 <= k <= n (larger k returns 0). The solution must handle n = 500000 with k around 250000-400000 in about one second.

Worked example:
a = [1, 1, 0, 0], k = 2
windows: [1,1], [1,0], [0,0]
[1,1]: majority 1, xor 0 -> no
[1,0]: tie, majority 0, xor 1 -> no
[0,0]: majority 0, xor 0 -> yes
return 1
'''

ENTRY = "xor_prefix_majority_window_count"

def brute(a, k):
    n = len(a)
    if k <= 0 or k > n:
        return 0
    count = 0
    for i in range(0, n - k + 1):
        window = a[i:i + k]
        ones = sum(window)
        zeros = k - ones
        if ones > zeros:
            majority = 1
        else:
            majority = 0
        xor = ones % 2
        if majority == xor:
            count += 1
    return count

def gen_small(rng):
    tuples = [
        ([], 1),
        ([0], 1),
        ([1], 1),
        ([0, 1], 2),
        ([0, 0], 2),
        ([1, 1], 2),
        ([1, 0, 1, 0], 2),
        ([0, 0, 1, 1], 2),
        ([0, 1, 1, 0], 2),
        ([1, 1, 0, 0], 2),
        ([0, 0, 0, 1], 4),
        ([1, 1, 1, 0], 4),
        ([1, 1, 0, 0], 4),
        ([1, 0, 1, 0, 1], 3),
        ([0, 0, 1, 1, 1], 3),
        ([1, 1, 1, 1], 4),
        ([0, 1, 0, 1, 0, 1], 3),
        ([1, 0, 0, 1, 1, 0], 3),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 8)
        a = [rng.randint(0, 1) for _ in range(n)]
        k = rng.randint(1, n) if n > 0 else 1
        tuples.append((a, k))
    return tuples

def gen_large(rng):
    n = 500000
    a = [rng.randint(0, 1) for _ in range(n)]
    return [(a, 250000), (a, 300000), (a, 400000)]
