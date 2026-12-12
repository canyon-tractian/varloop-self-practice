SPEC = '''
metric_digit_xor_count(N, target)

Count integers n with 1 <= n <= N such that:
- n is written in decimal without leading zeros as digits d_1 d_2 ... d_k.
- positions are 1-based from the left.
- set d_0 = -1.
- position i is "rising" if d_i > d_{i-1}.
- let L be the set of rising positions.
- let X(n) be the XOR of the positions in L.
- let D(n) be sum_{i=2..k} |d_i - d_{i-1}|.
- n is counted iff X(n) == target and D(n) % 2 == 0.

Return the count as an int.

Input limits:
- N is an integer with 0 <= N <= 10**18.
- target is an integer with 0 <= target <= 31.
- The solution must handle the largest N in about one second.

Worked example:
- metric_digit_xor_count(10, 1) == 9
  (numbers 1 through 9 have L = {1}, X = 1, D = 0; number 10 has X = 1 but D = 1, so it is not counted).
'''

ENTRY = "metric_digit_xor_count"

def brute(N, target):
    count = 0
    for n in range(1, N + 1):
        digits = [int(ch) for ch in str(n)]
        d = [-1] + digits
        L = []
        for i in range(1, len(digits) + 1):
            if digits[i - 1] > d[i - 1]:
                L.append(i)
        X = 0
        for p in L:
            X ^= p
        D = 0
        for i in range(2, len(digits) + 1):
            D += abs(digits[i - 1] - digits[i - 2])
        if X == target and D % 2 == 0:
            count += 1
    return count

def gen_small(rng):
    tuples = [
        (0, 0), (1, 0), (1, 1), (2, 0), (9, 0), (9, 1),
        (10, 0), (10, 1), (11, 0), (12, 3), (19, 0), (20, 1),
        (99, 0), (99, 31), (100, 0), (100, 1), (123, 5),
        (255, 7), (500, 31), (999, 0),
    ]
    for _ in range(20):
        tuples.append((rng.randint(0, 300), rng.randint(0, 31)))
    return tuples

def gen_large(rng):
    return [
        (10 ** 18, 0),
        (10 ** 18 - 1, 31),
        (123456789012345678, 7),
    ]
