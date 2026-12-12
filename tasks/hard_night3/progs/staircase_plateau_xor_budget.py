SPEC = '''
staircase_plateau_xor_budget(a, budget)

Given a list a of n integers and an integer budget, partition a into nonempty consecutive blocks called plateaus. Each plateau must be constant, meaning all elements in it are equal. The values of consecutive plateaus must strictly increase, forming a staircase. For a plateau with value v and length L, its xor is v if L is odd and 0 if L is even. The xor of every plateau must be at most budget. Minimize the number of plateaus. Return the minimum number of plateaus, or -1 if no valid partition exists. The empty sequence returns 0.

Input limits: 0 <= n <= 400; 0 <= a[i] <= 15; 0 <= budget <= 15. A solution must handle n = 400 in about a second.

Worked example: a = [1, 1, 2, 2, 2, 3], budget = 3. A valid partition is [1, 1], [2, 2, 2], [3], with xors 0, 2, and 3, all at most 3. Since the values 1, 2, and 3 must be in separate plateaus, the minimum is 3.
'''

ENTRY = "staircase_plateau_xor_budget"

def brute(a, budget):
    n = len(a)
    best = None

    def rec(i, last_value, count):
        nonlocal best
        if i == n:
            if best is None or count < best:
                best = count
            return
        for j in range(i + 1, n + 1):
            v = a[i]
            ok = True
            for x in a[i:j]:
                if x != v:
                    ok = False
                    break
            if not ok:
                continue
            if last_value is not None and v <= last_value:
                continue
            xor = v if ((j - i) % 2 == 1) else 0
            if xor > budget:
                continue
            rec(j, v, count + 1)

    rec(0, None, 0)
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        ([], 0),
        ([], 3),
        ([5], 5),
        ([5], 4),
        ([0], 0),
        ([3], 3),
        ([1, 1], 0),
        ([1, 1], 1),
        ([2, 2, 2], 1),
        ([2, 2, 2], 2),
        ([1, 2], 1),
        ([1, 2], 2),
        ([2, 1], 3),
        ([1, 1, 2], 2),
        ([1, 2, 2], 2),
        ([1, 2, 3], 3),
        ([1, 2, 3], 2),
        ([3, 2, 1], 3),
        ([0, 0, 1], 0),
        ([1, 0], 1),
        ([2, 2, 1], 2),
        ([1, 2, 2, 3], 3),
        ([1, 1, 2, 2], 2),
        ([1, 2, 2, 2], 2),
        ([1, 2, 3, 4], 4),
        ([4, 3, 2, 1], 4),
    ]
    for _ in range(10):
        n = rng.randint(0, 5)
        a = [rng.randint(0, 3) for _ in range(n)]
        b = rng.randint(0, 3)
        cases.append((a, b))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 400
        a = [rng.randint(0, 15) for _ in range(n)]
        b = rng.randint(0, 15)
        cases.append((a, b))
    return cases
