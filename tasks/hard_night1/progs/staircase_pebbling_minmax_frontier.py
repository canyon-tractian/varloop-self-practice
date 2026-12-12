SPEC = '''staircase_pebbling_minmax_frontier(h, k)

You are given a staircase-like row of n stacks. Stack i has initial pile height h[i], where 0 <= i < n. A move chooses an index i with h[i] >= 2, removes 2 tokens from stack i, and adds 1 token to stack (i + 1) % n. For n == 1, the target is the same stack, so a move reduces h[0] by 1.

The function must perform exactly k moves. Return the minimum possible value of max(h) after those k moves. If no sequence of k legal moves exists, return None. If n == 0, return 0 when k == 0 and None otherwise.

Input limits: 0 <= n <= 200; 0 <= h[i] <= 1000000000; 0 <= k <= 100000. The largest tests must be solvable in about one second.

Worked example: staircase_pebbling_minmax_frontier([4, 4], 2) returns 3. One optimal sequence is move at index 0 then move at index 1: [4, 4] -> [2, 5] -> [3, 3].'''

ENTRY = "staircase_pebbling_minmax_frontier"

def brute(h, k):
    h = list(h)
    if len(h) == 0:
        return 0 if k == 0 else None

    best = None

    def rec(cur, moves_left):
        nonlocal best
        if moves_left == 0:
            m = max(cur)
            if best is None or m < best:
                best = m
            return
        n = len(cur)
        for i in range(n):
            if cur[i] >= 2:
                nxt = cur.copy()
                nxt[i] -= 2
                j = (i + 1) % n
                nxt[j] += 1
                rec(nxt, moves_left - 1)

    rec(h, k)
    return best

def gen_small(rng):
    tuples = [
        ([], 0),
        ([], 1),
        ([0], 0),
        ([0], 1),
        ([1], 0),
        ([1], 1),
        ([2], 1),
        ([3], 2),
        ([5], 3),
        ([2, 0], 1),
        ([2, 0], 2),
        ([4, 0], 2),
        ([4, 4], 1),
        ([4, 4], 2),
        ([6, 0, 0], 2),
        ([6, 0, 0], 3),
        ([0, 2, 0], 1),
        ([0, 2, 0], 2),
        ([2, 2], 1),
        ([2, 2], 2),
        ([1, 1, 1], 0),
        ([0, 0, 0], 0),
        ([10, 0, 0, 0], 4),
        ([3, 3], 1),
        ([7, 1, 0], 2),
    ]
    while len(tuples) < 30:
        n = rng.randint(1, 4)
        h = [rng.randint(0, 5) for _ in range(n)]
        k = rng.randint(0, 3)
        tuples.append((h, k))
    return tuples

def gen_large(rng):
    return [
        ([200005] + [0] * 199, 100000),
        ([199999] + [0] * 199, 99999),
        ([100005] + [0] * 199, 50000),
    ]
