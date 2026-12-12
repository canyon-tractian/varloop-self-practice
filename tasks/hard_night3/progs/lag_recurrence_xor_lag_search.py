import random

SPEC = '''
lag_recurrence_xor_lag_search(initial, lags, target_parity, limit)

Given a binary linear recurrence over GF(2), find the smallest index whose
prefix XOR parity matches a requested parity.

Definitions:
- initial is a nonempty list of 0/1 values of length L.
- lags is a nonempty list of integers, each between 1 and L.
- The sequence x is defined by x[i] = initial[i] for 0 <= i < L, and for
  n >= L:
      x[n] = XOR of x[n - lag] for every lag in lags.
- The prefix parity at n is P[n] = XOR of x[0], x[1], ..., x[n].
- target_parity is 0 or 1.
- limit is an integer between 0 and 10**18.

Return the smallest n with 0 <= n <= limit such that P[n] == target_parity.
If no such n exists, return -1.

Input size limits:
- 1 <= L <= 20
- 1 <= len(lags) <= L
- 1 <= lag <= L for every lag in lags
- 0 <= limit <= 10**18
- target_parity in {0, 1}

The solution must handle the largest allowed inputs in about one second.

Worked example:
initial = [1, 0, 1]
lags = [1, 2]
target_parity = 0
limit = 10

The sequence begins:
x = [1, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, ...]
P = [1, 1, 0, 1, 1, 0, 1, 1, 0, 1, 1, ...]

The smallest n with P[n] == 0 is n = 2, so the function returns 2.
'''

ENTRY = "lag_recurrence_xor_lag_search"


def brute(initial, lags, target_parity, limit):
    a = list(initial)
    L = len(a)
    p = 0
    for n in range(limit + 1):
        if n < L:
            x = a[n]
        else:
            x = 0
            for lag in lags:
                x ^= a[n - lag]
            a.append(x)
        p ^= x
        if p == target_parity:
            return n
    return -1


def gen_small(rng):
    edge_cases = [
        ([0], [1], 0, 0),
        ([1], [1], 1, 0),
        ([1], [1], 0, 0),
        ([0, 0], [1, 2], 1, 5),
        ([1, 0], [1], 1, 5),
        ([1, 0], [2], 0, 5),
        ([1, 1], [1, 2], 0, 8),
        ([0, 1], [1, 2], 1, 6),
        ([1, 1, 1], [1, 2, 3], 1, 10),
        ([0, 0, 1], [3], 0, 4),
        ([1, 0, 0], [2, 3], 1, 6),
        ([1, 1, 0], [1, 3], 0, 7),
        ([0, 1, 1], [2, 3], 1, 8),
        ([1, 0, 1, 0], [1, 4], 0, 9),
        ([0, 0, 0, 1], [4], 1, 7),
        ([1, 1, 1, 1], [2, 4], 0, 8),
        ([1, 0, 0, 0], [2, 3, 4], 1, 5),
        ([0, 1, 0, 1], [1, 2, 3, 4], 0, 6),
    ]
    cases = list(edge_cases)
    for _ in range(22):
        L = rng.randint(1, 4)
        initial = [rng.randint(0, 1) for _ in range(L)]
        lags = [rng.randint(1, L) for _ in range(rng.randint(1, L))]
        target_parity = rng.randint(0, 1)
        limit = rng.randint(0, 12)
        cases.append((initial, lags, target_parity, limit))
    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        L = 20
        initial = [rng.randint(0, 1) for _ in range(L)]
        lags = [1, 20]
        target_parity = rng.randint(0, 1)
        limit = 10 ** 18
        cases.append((initial, lags, target_parity, limit))
    return cases
