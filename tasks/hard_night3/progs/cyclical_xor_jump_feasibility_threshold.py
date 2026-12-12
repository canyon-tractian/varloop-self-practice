import random

SPEC = '''
cyclical_xor_jump_feasibility_threshold(n, jumps, limits, start, target, max_steps)

Nodes are 0..n-1 on a circle. Node i has weight w[i] = (i + jumps[i]) % n, using Python modulo.
A step from i to j is allowed iff (w[i] XOR w[j]) <= limits[i].
A path is a list p_0,...,p_L such that p_0 = start, p_L = target, L <= max_steps, and every consecutive pair (p_k, p_{k+1}) is an allowed step.
Return (True, path) for any shortest path, or (False, None) if no path exists. If start == target, the path [start] is valid.
Input limits: 1 <= n <= 1800; -10^9 <= jumps[i] <= 10^9; 0 <= limits[i] <= 2^31-1; 0 <= start,target < n; 0 <= max_steps <= 4.
The largest inputs are far too large for brute-force path enumeration, but a good solution finishes all three largest cases in about a second.

Worked example:
n=3, jumps=[0,1,-1], limits=[1,1,1], start=0, target=2, max_steps=2.
w = [0, 2, 1]. From 0 to 2: w[0] XOR w[2] = 0 XOR 1 = 1 <= limits[0] = 1, so the shortest path is [0, 2].
Returns (True, [0, 2]).
'''

ENTRY = "cyclical_xor_jump_feasibility_threshold"

def brute(n, jumps, limits, start, target, max_steps):
    w = [(i + jumps[i]) % n for i in range(n)]

    def allowed(i, j):
        return ((w[i] ^ w[j]) <= limits[i])

    for length in range(0, max_steps + 1):
        stack = [(start, [start])]
        while stack:
            node, path = stack.pop()
            if len(path) - 1 == length:
                if node == target:
                    return (True, path)
                continue
            for j in range(n):
                if allowed(node, j):
                    stack.append((j, path + [j]))
    return (False, None)

def gen_small(rng):
    cases = [
        (1, [0], [0], 0, 0, 0),
        (1, [5], [10], 0, 0, 2),
        (1, [-3], [0], 0, 0, 0),
        (2, [0, 0], [0, 0], 0, 1, 0),
        (2, [1, -1], [3, 3], 0, 1, 1),
        (3, [0, 1, -1], [1, 1, 1], 0, 2, 2),
        (3, [0, 0, 0], [0, 0, 0], 0, 1, 1),
        (4, [0, 0, 0, 0], [1, 1, 1, 1], 0, 2, 2),
        (4, [10, -10, 5, -5], [0, 0, 0, 0], 0, 3, 2),
        (5, [2, -2, 1, -1, 3], [4, 4, 4, 4, 4], 0, 4, 2),
        (5, [0, 0, 0, 0, 0], [0, 0, 0, 0, 0], 2, 2, 3),
        (6, [7, -7, 3, -3, 1, -1], [2, 2, 2, 2, 2, 2], 0, 5, 3),
    ]
    for _ in range(22):
        n = rng.randint(1, 5)
        jumps = [rng.randint(-5, 5) for _ in range(n)]
        limits = [rng.randint(0, 7) for _ in range(n)]
        start = rng.randint(0, n - 1)
        target = rng.randint(0, n - 1)
        max_steps = rng.randint(0, 2)
        cases.append((n, jumps, limits, start, target, max_steps))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 1800
        jumps = [rng.randint(-n, n) for _ in range(n)]
        limits = [rng.randint(0, n - 1) for _ in range(n)]
        start = 0
        target = n - 1
        max_steps = 4
        cases.append((n, jumps, limits, start, target, max_steps))
    return cases
