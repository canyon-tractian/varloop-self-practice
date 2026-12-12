import itertools

SPEC = '''
minimum_swap_to_xor_balanced_array(arr, T)

Given a list arr of n nonnegative integers and an integer T, find the minimum number of arbitrary swaps (interchanging any two elements) needed so that every adjacent XOR in the resulting list equals T.

Rules:
- The resulting list must contain the same multiset of values as arr.
- For every adjacent pair (result[i], result[i + 1]), result[i] XOR result[i + 1] == T.
- Arbitrary swaps may be performed any number of times.
- Return the minimum number of swaps, or -1 if no arrangement of the multiset can satisfy the condition.
- n may be 0, 1, or up to 100000. Values and T are nonnegative integers up to 2^31 - 1.
- The solution must handle n = 100000 in about one second.

Worked example:
minimum_swap_to_xor_balanced_array([1, 3, 1, 3], 2) -> 0
Explanation: 1 XOR 3 = 2, so the array already satisfies every adjacent XOR.
'''

ENTRY = "minimum_swap_to_xor_balanced_array"

def brute(arr, T):
    def cycle_count(perm):
        seen = [False] * len(perm)
        cycles = 0
        for start in range(len(perm)):
            if seen[start]:
                continue
            cycles += 1
            j = start
            while not seen[j]:
                seen[j] = True
                j = perm[j]
        return cycles

    def min_swaps_between(A, B):
        n = len(A)
        if n == 0:
            return 0
        best_cycles = -1
        for pi in itertools.permutations(range(n)):
            ok = True
            for i in range(n):
                if A[i] != B[pi[i]]:
                    ok = False
                    break
            if ok:
                c = cycle_count(pi)
                if c > best_cycles:
                    best_cycles = c
        return n - best_cycles

    best = None
    for perm in itertools.permutations(range(len(arr))):
        B = [arr[i] for i in perm]
        ok = True
        for i in range(len(B) - 1):
            if (B[i] ^ B[i + 1]) != T:
                ok = False
                break
        if ok:
            swaps = min_swaps_between(arr, B)
            if best is None or swaps < best:
                best = swaps
    return -1 if best is None else best

def gen_small(rng):
    cases = [
        ([], 0),
        ([5], 3),
        ([5], 5),
        ([1, 3], 2),
        ([1, 3, 1], 2),
        ([1, 3, 1, 3], 2),
        ([0, 0, 0], 0),
        ([7, 7, 7, 7], 0),
        ([1, 2, 3, 4], 1),
        ([5, 5, 5, 5, 5], 5),
        ([2 ** 31 - 1, 2 ** 31 - 1], 0),
        ([0, 2 ** 31 - 1], 2 ** 31 - 1),
        ([2 ** 31 - 1], 2 ** 31 - 1),
        ([3, 3, 3, 3, 3, 3], 0),
        ([9, 9, 9, 9, 9, 9, 9][:6], 9),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        arr = [rng.randint(0, 7) for _ in range(n)]
        T = rng.randint(0, 7)
        cases.append((arr, T))
    return cases

def gen_large(rng):
    cases = []
    for n in (100000, 99999, 100000):
        p = rng.getrandbits(31)
        q = rng.getrandbits(31)
        while q == p:
            q = rng.getrandbits(31)
        T = p ^ q
        even = (n + 1) // 2
        odd = n // 2
        arr = [p] * even + [q] * odd
        rng.shuffle(arr)
        cases.append((arr, T))
    return cases
