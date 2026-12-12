SPEC = '''
symmetric_window_xor_budget_count(a, bit_width) -> int

You are given a list `a` of integers and an integer `bit_width`. Every value in `a` is a non-negative integer that fits in `bit_width` bits, i.e. `0 <= a[i] < 2 ** bit_width`.

For a contiguous window `a[l:r+1]`, let:
- `m = r - l + 1` be its length.
- `xor_value = a[l] ^ a[l+1] ^ ... ^ a[r]`.
- `xor_rank(x)` be the number of set bits in the binary representation of `x`.
- `threshold(m) = floor(log2(m))`, equivalently `m.bit_length() - 1`.

A window is symmetric if `a[l + i] == a[r - i]` for every `i` with `0 <= i <= floor((m - 1) / 2)`.

Return the number of symmetric windows whose `xor_rank(xor_value) >= threshold(m)`.

Input size limits:
- `0 <= len(a) <= 5000`
- `1 <= bit_width <= 24`
- `0 <= a[i] < 2 ** bit_width`
- The solution must handle the largest sizes in about one second.

Worked example:
`symmetric_window_xor_budget_count([1, 2, 1], 2) == 4`

The counted windows are `[1]` at index 0, `[1, 2, 1]`, `[2]` at index 1, and `[1]` at index 2.
'''

ENTRY = "symmetric_window_xor_budget_count"

def brute(a, bit_width):
    n = len(a)
    total = 0
    for l in range(n):
        for r in range(l, n):
            m = r - l + 1
            symmetric = True
            for i in range((m + 1) // 2):
                if a[l + i] != a[r - i]:
                    symmetric = False
                    break
            if not symmetric:
                continue
            xor_value = 0
            for i in range(l, r + 1):
                xor_value ^= a[i]
            xor_rank = bin(xor_value).count("1")
            threshold = m.bit_length() - 1
            if xor_rank >= threshold:
                total += 1
    return total

def gen_small(rng):
    return [
        ([], 1),
        ([0], 1),
        ([5], 3),
        ([1, 1], 2),
        ([1, 2], 2),
        ([3, 3, 3], 2),
        ([1, 2, 1], 2),
        ([1, 2, 3, 2, 1], 3),
        ([7, 7, 7, 7], 3),
        ([0, 0, 0, 0, 0], 4),
        ([5, 5, 5], 3),
        ([2, 2, 2, 2, 2], 3),
        ([1, 2, 2, 1], 2),
        ([4, 4, 4, 4], 3),
        ([1, 1, 2, 2], 2),
        ([3, 1, 3], 2),
        ([2, 1, 2], 2),
        ([1, 3, 1], 2),
        ([5, 5, 1, 1, 5, 5], 3),
        ([6, 6, 6, 6, 6], 3),
        ([1, 2, 1, 2, 1], 2),
        ([2, 2, 1, 1, 2, 2], 2),
        ([7, 7, 7, 7, 7, 7], 3),
        ([0, 1, 0, 1, 0], 2),
        ([3, 2, 3, 2, 3], 2),
        ([1, 2, 3, 4, 5], 3),
        ([8, 8, 8], 4),
        ([15, 15, 15], 4),
        ([9, 9, 9, 9], 4),
        ([1, 2, 3, 4, 5, 6], 3),
        ([10, 10, 10, 10], 4),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        bit_width = 20
        a = [rng.randint(0, (1 << bit_width) - 1) for _ in range(5000)]
        cases.append((a, bit_width))
    return cases
