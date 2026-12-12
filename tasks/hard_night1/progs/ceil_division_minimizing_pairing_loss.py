SPEC = '''
ceil_division_minimizing_pairing_loss(values)

Given a list `values` of positive integers, partition the list into disjoint pairs.
Every pair must have both elements in the same parity class: both even or both odd.
For a pair (x, y), define its ceiling as ceil((x + y) / 2), and its pairing loss as
ceil((x + y) / 2) - min(x, y).

Return the minimum possible sum of pairing losses over all valid perfect pairings.
If no valid perfect pairing exists, return -1.

Input size limits:
- 0 <= len(values) <= 200.
- Each value is an integer between 1 and 1000000000.
- The solution must handle the largest sizes in about one second.

Return value:
- A single integer: the minimum total pairing loss, or -1 if no valid pairing exists.

Worked example:
values = [4, 2, 6, 8]
All values are even. The best pairing is (2, 4) and (6, 8):
ceil((2 + 4) / 2) - 2 = 3 - 2 = 1
ceil((6 + 8) / 2) - 6 = 7 - 6 = 1
Total pairing loss = 2.
'''

ENTRY = "ceil_division_minimizing_pairing_loss"

def brute(values):
    import math
    n = len(values)
    if n % 2:
        return -1
    even_count = sum(1 for v in values if v % 2 == 0)
    odd_count = n - even_count
    if even_count % 2 or odd_count % 2:
        return -1

    used = [False] * n
    best = [None]

    def rec(pair_count, loss):
        if pair_count == n // 2:
            if best[0] is None or loss < best[0]:
                best[0] = loss
            return
        i = next(i for i in range(n) if not used[i])
        for j in range(i + 1, n):
            if used[j]:
                continue
            a, b = values[i], values[j]
            if a % 2 != b % 2:
                continue
            pair_loss = math.ceil((a + b) / 2) - min(a, b)
            used[i] = True
            used[j] = True
            rec(pair_count + 1, loss + pair_loss)
            used[i] = False
            used[j] = False

    rec(0, 0)
    return best[0] if best[0] is not None else -1

def gen_small(rng):
    fixed = [
        [],
        [7],
        [3, 5],
        [2, 4],
        [1, 2],
        [1, 3, 5],
        [2, 2, 4, 4],
        [1, 1, 2, 2],
        [10 ** 9, 10 ** 9 + 2],
        [1, 10 ** 9],
        [2, 10 ** 9],
        [1, 999999999],
        [5, 5],
        [1, 3, 5, 7],
        [2, 4, 6, 8],
        [9, 1, 7, 3],
        [100, 98, 102, 104],
        [10, 20, 30, 40],
        [1, 2, 3, 4],
        [1, 2, 4, 8],
        [6, 6, 6, 6],
        [3, 9, 5, 7],
        [8, 2, 6, 4],
        [1, 1000000, 3, 1000002],
        [7, 7, 8, 8],
        [4, 6, 2, 8],
    ]
    cases = [(list(v),) for v in fixed]
    for _ in range(6):
        n = rng.choice([0, 2, 4, 6, 8])
        cases.append(([rng.randint(1, 12) for _ in range(n)],))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        evens = [rng.randint(1, 500000000) * 2 for _ in range(100)]
        odds = [rng.randint(0, 499999999) * 2 + 1 for _ in range(100)]
        values = evens + odds
        rng.shuffle(values)
        cases.append((values,))
    return cases
