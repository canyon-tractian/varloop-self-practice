SPEC = '''
cyclic_xor_cycle_count(a, target, modulus)

Given a circular integer array `a` of length `n`, count cyclic subarrays whose XOR equals `target` and whose length is divisible by `modulus`.

Definitions:
- A cyclic subarray is an arc of length `k`, where `1 <= k <= n`, starting at index `i` with `0 <= i < n`.
- Its elements are `a[(i + j) % n]` for `j = 0, ..., k - 1`.
- For `k < n`, each pair `(i, k)` is a distinct cyclic subarray.
- For `k = n`, the whole circle is counted once, not `n` times.
- The XOR of the arc is the bitwise XOR of its elements.
- Count pairs `(i, k)` such that `XOR(arc) == target` and `k % modulus == 0`.
- Return the count as an integer.

Input limits:
- `0 <= n <= 200000`.
- `a[i]` and `target` are nonnegative integers less than `2^64`.
- `modulus >= 1`.
- The solution must handle the largest sizes in about one second.

Worked example:
`cyclic_xor_cycle_count([1, 2, 3], 0, 1) == 1`
because only the full-circle arc has length `3`, XOR `1 ^ 2 ^ 3 == 0`, and `3 % 1 == 0`.
'''

ENTRY = "cyclic_xor_cycle_count"

def brute(a, target, modulus):
    n = len(a)
    if n == 0:
        return 0
    total = 0
    for k in range(1, n + 1):
        if k % modulus != 0:
            continue
        if k == n:
            x = 0
            for v in a:
                x ^= v
            if x == target:
                total += 1
            continue
        for i in range(n):
            x = 0
            for j in range(k):
                x ^= a[(i + j) % n]
            if x == target:
                total += 1
    return total

def gen_small(rng):
    return [
        ([], 0, 1),
        ([], 123, 5),
        ([7], 7, 1),
        ([7], 0, 1),
        ([7], 7, 2),
        ([1, 2], 3, 1),
        ([1, 2], 3, 2),
        ([1, 2], 3, 3),
        ([5, 5], 0, 2),
        ([5, 5], 0, 1),
        ([1, 2, 3], 0, 1),
        ([1, 2, 3], 3, 2),
        ([1, 2, 3], 0, 3),
        ([1, 2, 3], 0, 2),
        ([9, 9, 9, 9], 0, 2),
        ([9, 9, 9, 9], 9, 2),
        ([1, 1, 1, 1], 0, 2),
        ([1, 1, 1, 1], 1, 1),
        ([0, 0, 0], 0, 1),
        ([8, 4, 2, 1], 15, 1),
        ([8, 4, 2, 1], 15, 4),
        ([8, 4, 2, 1], 15, 2),
        ([3, 6, 5], 6, 1),
        ([3, 6, 5], 6, 2),
        ([2, 3, 1], 0, 1),
        ([2, 3, 1], 1, 2),
        ([2, 3, 1], 2, 1),
        ([4, 4, 4, 4, 4], 0, 5),
    ]

def gen_large(rng):
    n = 200000
    out = []
    for _ in range(3):
        a = [rng.getrandbits(64) for _ in range(n)]
        target = rng.getrandbits(64)
        out.append((a, target, 2))
    return out
