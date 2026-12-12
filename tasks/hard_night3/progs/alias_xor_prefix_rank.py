SPEC = '''
alias_xor_prefix_rank(a, p, K)

Given a list a of n nonnegative integers, a nonnegative integer p, and a positive integer K, count ordered pairs (i, j) with 0 <= i <= j < n such that:

- prefix xor equals p: pref[j + 1] == p, where pref[0] = 0 and pref[t] = a[0] XOR a[1] XOR ... XOR a[t - 1] for 1 <= t <= n;
- suffix xor prefix count is below K: odd[j + 1] - odd[i] < K, where odd[t] is the number of odd elements in a[0:t].

Return the number of such pairs as a Python integer.

Input limits: n is at most 200000; a[i] and p are nonnegative integers up to 2**31 - 1; K is a positive integer up to 10**9. The solution must handle the largest sizes in about a second.

Worked example: alias_xor_prefix_rank([1, 2, 3], 0, 2) returns 2.
'''

ENTRY = "alias_xor_prefix_rank"

def brute(a, p, K):
    n = len(a)
    pref = [0] * (n + 1)
    odd = [0] * (n + 1)
    for t in range(n):
        pref[t + 1] = pref[t] ^ a[t]
        odd[t + 1] = odd[t] + (1 if a[t] % 2 else 0)
    count = 0
    for i in range(n):
        for j in range(i, n):
            if pref[j + 1] == p and odd[j + 1] - odd[i] < K:
                count += 1
    return count

def gen_small(rng):
    cases = [
        ([], 0, 1),
        ([], 7, 5),
        ([0], 0, 1),
        ([1], 1, 1),
        ([1], 1, 2),
        ([2], 0, 1),
        ([1, 1], 0, 1),
        ([1, 1], 0, 2),
        ([1, 2, 3], 0, 2),
        ([1, 2, 3], 0, 3),
        ([5, 5, 5], 5, 1),
        ([5, 5, 5], 5, 2),
        ([7, 8, 9, 10], 0, 2),
        ([7, 8, 9, 10], 0, 4),
        ([0, 0, 0], 0, 1),
        ([1, 0, 1, 0], 0, 2),
        ([1, 0, 1, 0], 0, 3),
        ([3, 6, 9], 0, 1),
        ([3, 6, 9], 0, 2),
        ([15, 0, 15], 0, 2),
        ([15, 0, 15], 15, 2),
        ([1, 2, 4, 8], 15, 4),
        ([1, 2, 4, 8], 15, 3),
        ([2**31 - 1, 2**31 - 1], 0, 1),
        ([2**31 - 1, 2**31 - 1], 0, 2),
        ([2**31 - 1, 0], 2**31 - 1, 1),
        ([2**31 - 1, 0], 2**31 - 1, 2),
        ([255, 254, 253], 0, 3),
        ([255, 254, 253], 255, 2),
    ]
    for _ in range(8):
        n = rng.randint(0, 6)
        a = [rng.randint(0, 15) for _ in range(n)]
        p = rng.randint(0, 15)
        K = rng.randint(1, 4)
        cases.append((a, p, K))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        a = [rng.randint(0, 255) for _ in range(n)]
        p = rng.randint(0, 255)
        K = rng.randint(1, 10000)
        cases.append((a, p, K))
    return cases
