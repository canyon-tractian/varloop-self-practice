SPEC = '''sliding_window_xor_zero_subset_count(a, k, mod) -> list[int]

Given a list a of n machine-sized integers, a window size k, and a large prime mod, compute for every prefix length i from 1 to n the number of subsets of the last w = min(k, i) elements a[i-w:i] whose xor is exactly 0, modulo mod. The empty subset is counted once. Return a list of length n, where entry i-1 is that count modulo mod.

Rules:
- 0 <= a[j] < 2^64.
- 1 <= k; k may be larger than n.
- mod is a prime.
- For prefix i, the window is a[max(0, i-k):i].
- The xor of a subset is the bitwise xor of its elements.
- The count is (number of subsets with xor == 0) % mod.
- Input limits: n <= 2000, k <= 10^18, and the solution must handle the largest cases in about a second.

Worked example:
sliding_window_xor_zero_subset_count([5, 5], 10, 1000000007)
returns [1, 2]
because for prefix 1 the window is [5] and only the empty subset has xor 0; for prefix 2 the window is [5, 5] and the empty subset and {5, 5} have xor 0.
'''

ENTRY = "sliding_window_xor_zero_subset_count"

def brute(a, k, mod):
    n = len(a)
    out = []
    for i in range(1, n + 1):
        w = min(k, i)
        window = a[i - w:i]
        count = 0
        for mask in range(1 << w):
            x = 0
            for j in range(w):
                if (mask >> j) & 1:
                    x ^= window[j]
            if x == 0:
                count += 1
        out.append(count % mod)
    return out

def gen_small(rng):
    tuples = [
        ([], 1, 1000000007),
        ([], 5, 1000000007),
        ([0], 1, 1000000007),
        ([0], 10, 1000000007),
        ([1], 1, 1000000007),
        ([1], 2, 1000000007),
        ([3], 1, 1000000007),
        ([5, 5], 2, 1000000007),
        ([5, 5], 1, 1000000007),
        ([7, 7, 7], 3, 1000000007),
        ([1, 2, 3], 3, 1000000007),
        ([1, 2, 3], 2, 1000000007),
        ([0, 0, 0], 3, 1000000007),
        ([2 ** 64 - 1], 1, 1000000007),
        ([2 ** 63, 2 ** 63], 2, 1000000007),
        ([0, 1, 2, 3, 4], 5, 1000000007),
        ([0, 1, 2, 3, 4], 2, 1000000007),
        ([0, 1, 2, 3, 4], 1, 1000000007),
        ([15, 10, 5], 3, 1000000007),
        ([0, 0, 1], 3, 1000000007),
        ([8, 4, 2, 1], 4, 1000000007),
        ([8, 4, 2, 1], 3, 1000000007),
        ([0, 8, 4, 2, 1], 5, 1000000007),
        ([0, 8, 4, 2, 1], 4, 1000000007),
        ([0, 8, 4, 2, 1], 2, 1000000007),
    ]
    while len(tuples) < 30:
        n = rng.randint(0, 6)
        k = rng.randint(1, 7)
        a = [rng.getrandbits(rng.choice([1, 2, 4, 8])) for _ in range(n)]
        tuples.append((a, k, 1000000007))
    return tuples

def gen_large(rng):
    tuples = []
    for idx in range(3):
        n = 2000
        if idx == 0:
            a = [rng.getrandbits(64) for _ in range(n)]
        elif idx == 1:
            a = [0] * 1000 + [rng.getrandbits(64) for _ in range(1000)]
        else:
            a = [rng.getrandbits(1) for _ in range(n)]
        tuples.append((a, 2000, 1000000007))
    return tuples
