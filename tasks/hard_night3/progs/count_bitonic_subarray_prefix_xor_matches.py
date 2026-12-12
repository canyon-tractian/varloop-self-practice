SPEC = '''
count_bitonic_subarray_prefix_xor_matches(a, pattern)

Given a circular array a of length n and a binary pattern of length m, count all subarrays of length l (1 <= l <= m), where a subarray is a contiguous arc of the circular array and may wrap around.

For a subarray b_0 ... b_{l-1}, define its prefix xor parity sequence as p_j = (b_0 xor b_1 xor ... xor b_{j-1}) & 1 for j = 1..l. The subarray is valid iff p_j == pattern[j-1] for every j = 1..l, and the values b_0 ... b_{l-1} are bitonic: there exists k such that b_0 <= ... <= b_k >= ... >= b_{l-1}. Equal values are allowed.

Return the number of valid subarrays over all starting positions i in [0, n) and all lengths l in [1, m].

Input limits: 0 <= n <= 2500, 0 <= m <= n, 0 <= a[i] < 2**31, pattern[i] in {0, 1}. The solution must handle the largest sizes in about a second.

Worked example:
a = [1, 2, 3]
pattern = [1, 1, 0]
returns 4
'''

ENTRY = "count_bitonic_subarray_prefix_xor_matches"

def brute(a, pattern):
    n = len(a)
    m = len(pattern)
    total = 0
    for i in range(n):
        vals = []
        pref = 0
        for l in range(1, m + 1):
            vals.append(a[(i + l - 1) % n])
            pref ^= vals[-1]
            if (pref & 1) != pattern[l - 1]:
                break
            ok = True
            state = 0  # 0 unknown, 1 increasing, 2 decreasing
            for j in range(l - 1):
                d = vals[j + 1] - vals[j]
                if d > 0:
                    s = 1
                elif d < 0:
                    s = -1
                else:
                    s = 0
                if s == 0:
                    continue
                if state == 0:
                    state = s
                elif state == 1 and s == -1:
                    state = 2
                elif state == 2 and s == 1:
                    ok = False
                    break
            if ok:
                total += 1
    return total

def gen_small(rng):
    fixed = [
        ([], []),
        ([0], [0]),
        ([0], [1]),
        ([7], [1]),
        ([7], [0]),
        ([5, 5, 5], [1, 1, 1]),
        ([2, 2, 2], [0, 0, 0]),
        ([0, 2**31 - 1, 0], [0, 1, 1]),
        ([1, 2, 3], [1, 1, 0]),
        ([3, 2, 1], [1, 0, 0]),
        ([1, 1, 1, 1], [1, 0, 1, 0]),
        ([4, 1, 4], [0, 1, 0]),
        ([9, 8, 7, 6], [1, 0, 1, 0]),
        ([6, 7, 8, 9], [0, 1, 0, 1]),
        ([3, 3, 1, 1], [1, 0, 1, 0]),
    ]
    out = list(fixed)
    while len(out) < 40:
        n = rng.randint(0, 5)
        m = rng.randint(0, n) if n else 0
        a = [rng.randint(0, 15) for _ in range(n)]
        p = [rng.randint(0, 1) for _ in range(m)]
        out.append((a, p))
    return out

def gen_large(rng):
    n = 2500
    m = 1200
    a1 = [rng.randint(0, 2**31 - 1) for _ in range(n)]
    p1 = [rng.randint(0, 1) for _ in range(m)]
    a2 = list(range(n))
    p2 = [0] * m
    a3 = [0 if i % 2 == 0 else 2**31 - 1 for i in range(n)]
    p3 = [i % 2 for i in range(m)]
    return [(a1, p1), (a2, p2), (a3, p3)]
