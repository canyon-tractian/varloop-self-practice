import itertools

SPEC = '''
Count subsequences of allowed length formed by one increase followed by one decrease plus at most k extra turns.

Signature:
count_bitonic_subsequences_within_turn_limit(a, allowed_lengths, k)

Input:
- a: list of n integers, -10^9 <= a[i] <= 10^9, 0 <= n <= 300.
- allowed_lengths: list of positive integers, length at most 5; each value is between 1 and 300. Duplicates are ignored. A subsequence of length m is eligible only if m is in allowed_lengths.
- k: integer, 0 <= k <= 2.

A subsequence is chosen by indices i_1 < ... < i_m. Let b_j = a[i_j]. For each adjacent pair compute the sign of b_{j+1} - b_j: +1 for an increase, -1 for a decrease, and 0 for equality. Ignore zero signs and keep only the nonzero signs in order; call this sequence s. A turn is a position j where s_j != s_{j+1}.

The subsequence is valid iff:
1. m is in allowed_lengths.
2. s is nonempty, s_1 = +1, and s contains at least one -1.
3. the number of turns in s is at most k + 1.

Return the number of valid subsequences, i.e. the number of index choices. Do not multiply by the number of ways to choose k.

Equal adjacent values in the subsequence do not create turns and do not affect s_1.

Input size limits: n <= 300, k <= 2, len(allowed_lengths) <= 5. The three largest generated cases must be solved in about one second total.

Worked example:
a = [1, 2, 1, 2], allowed_lengths = [4], k = 1.
The only subsequence of length 4 is the whole array. Nonzero signs are [+1, -1, +1]. It starts with +1, contains -1, and has 2 turns. Since k + 1 = 2, it is valid. Return 1.
'''

ENTRY = "count_bitonic_subsequences_within_turn_limit"


def brute(a, allowed_lengths, k):
    allowed = set(allowed_lengths)
    n = len(a)
    total = 0
    for m in allowed:
        if m < 3 or m > n:
            continue
        for idxs in itertools.combinations(range(n), m):
            signs = []
            prev = a[idxs[0]]
            for idx in idxs[1:]:
                d = a[idx] - prev
                if d > 0:
                    signs.append(1)
                elif d < 0:
                    signs.append(-1)
                prev = a[idx]
            if not signs:
                continue
            if signs[0] != 1:
                continue
            turns = 0
            for j in range(1, len(signs)):
                if signs[j] != signs[j - 1]:
                    turns += 1
            if turns < 1:
                continue
            if turns <= k + 1:
                total += 1
    return total


def gen_small(rng):
    tuples = [
        ([], [3], 0),
        ([], [1, 2, 3], 2),
        ([7], [1], 0),
        ([7], [2], 1),
        ([1, 2], [2], 0),
        ([2, 1], [2], 0),
        ([1, 2, 1], [3], 0),
        ([1, 2, 1], [3], 2),
        ([1, 2, 1], [2, 3], 0),
        ([1, 2, 2, 1], [4], 0),
        ([1, 2, 1, 2], [4], 0),
        ([1, 2, 1, 2], [4], 1),
        ([1, 2, 1, 2, 1], [5], 1),
        ([1, 2, 1, 2, 1], [5], 2),
        ([1, 1, 1], [3], 2),
        ([2, 2, 1], [3], 0),
        ([1, 1, 2], [3], 0),
        ([2, 1, 2], [3], 2),
        ([1, 2, 1, 1, 2], [5], 1),
        ([1, 2, 1, 2, 1], [5], 2),
        ([1, 2, 1, 2, 1], [5], 1),
        ([5, 5, 5, 5], [4], 2),
        ([1, 2, 3, 2, 1], [5], 0),
        ([1, 2, 3, 2, 1, 2], [6], 1),
        ([1, 2, 3, 2, 1, 2, 1], [7], 2),
    ]
    for _ in range(10):
        n = rng.randint(0, 6)
        a = [rng.randint(-2, 2) for _ in range(n)]
        k = rng.randint(0, 2)
        allowed = []
        for m in range(1, min(n, 4) + 1):
            if rng.random() < 0.5:
                allowed.append(m)
        allowed = [m for m in allowed if 1 <= m <= n]
        if not allowed:
            allowed = [1]
        tuples.append((a, allowed, k))
    assert len(tuples) >= 25
    return tuples


def gen_large(rng):
    tuples = []
    for allowed in ([150], [149, 150], [150, 151]):
        n = 300
        a = [rng.randint(-10 ** 9, 10 ** 9) for _ in range(n)]
        k = 2
        tuples.append((a, allowed, k))
    return tuples
