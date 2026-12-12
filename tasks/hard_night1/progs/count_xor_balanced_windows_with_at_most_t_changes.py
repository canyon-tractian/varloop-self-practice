import random

SPEC = '''
Given a list `a` of n nonnegative integers, a target mask `m`, and an integer `t`, count the nonempty substrings of `a` whose XOR of elements is within Hamming distance `t` of `m`.

For a substring `a[i:j]` with 0-based inclusive indices `i <= j`, compute:

    x = a[i] XOR a[i+1] XOR ... XOR a[j]

The Hamming distance `d(x, m)` is the number of bit positions where `x` and `m` differ. Return the number of nonempty substrings `a[i:j]` such that `d(x, m) <= t`.

Rules:
- `a` may be empty.
- Substrings are nonempty.
- `0 <= n <= 4000`.
- Every `a[i]` and `m` is a nonnegative integer less than `2**32`.
- `0 <= t <= 2`.
- The solution must handle the largest allowed sizes in about a second.

Worked example:
    a = [10, 6]
    m = 12
    t = 1

    The length-1 substrings have XORs `10` and `6`, each at Hamming distance `2` from `12`. The substring `[10, 6]` has XOR `10 XOR 6 = 12`, distance `0`. Therefore the function returns `1`.
'''

ENTRY = "count_xor_balanced_windows_with_at_most_t_changes"

def brute(a, m, t):
    count = 0
    n = len(a)
    for i in range(n):
        for j in range(i, n):
            x = 0
            for k in range(i, j + 1):
                x ^= a[k]
            if bin(x ^ m).count('1') <= t:
                count += 1
    return count

def gen_small(rng):
    cases = [
        ([], 0, 0),
        ([], 5, 2),
        ([0], 0, 0),
        ([0], 1, 0),
        ([1], 1, 0),
        ([1], 0, 1),
        ([0b1010], 0b0011, 2),
        ([0b1010], 0b0011, 1),
        ([1, 1], 0, 0),
        ([1, 1], 1, 1),
        ([1, 1, 1], 1, 0),
        ([0b1111, 0b0011, 0b1100], 0b0101, 1),
        ([0b1111, 0b0011, 0b1100], 0b0101, 2),
        ([0b1111, 0b0011, 0b1100], 0b0101, 3),
        ([0b1111, 0b0011, 0b1100], 0b0101, 4),
        ([0b1111, 0b0011, 0b1100], 0b0000, 0),
        ([0b1111, 0b0011, 0b1100], 0b1111, 2),
        ([7, 5, 3, 6], 4, 1),
        ([7, 5, 3, 6], 4, 2),
        ([7, 5, 3, 6], 4, 3),
        ([0b1010, 0b0101, 0b1111], 0b1111, 2),
        ([0b1010, 0b0101, 0b1111], 0b0000, 1),
        ([0b1010, 0b0101, 0b1111], 0b1111, 3),
        ([0b1010, 0b0101, 0b1111], 0b1010, 0),
        ([0b1010, 0b0101, 0b1111], 0b0101, 0),
        ([1, 1, 1, 1], 0, 0),
    ]
    for _ in range(15):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        m = rng.randint(0, 15)
        t = rng.randint(0, 2)
        cases.append((a, m, t))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 4000
        a = [rng.randint(0, 2**32 - 1) for _ in range(n)]
        m = rng.randint(0, 2**32 - 1)
        t = rng.choice([0, 1, 2])
        cases.append((a, m, t))
    return cases
