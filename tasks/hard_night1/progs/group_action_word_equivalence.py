import math

SPEC = '''
group_action_word_equivalence

Signature: group_action_word_equivalence(p, w, v) -> bool

p is a list of length n representing a permutation of 0..n-1: p[i] is the image of i under a generator. Let p^0 be the identity permutation and p^t be the t-th iterate of p. Words w and v are lists of length n with entries in {0, 1, 2}.

Return True if and only if there exists an integer t >= 0 such that, for every index i, v[i] == w[p^t(i)]. Otherwise return False. Only t modulo the order of p matters.

Rules: n may be 0; p must be a valid permutation; the alphabet size is at most 3; the largest tested n is 963, obtained as the sum of the first 24 primes, and the order of p can be enormous. A correct solution must handle the three largest test cases in about a second.

Worked example: p = [1, 2, 0], w = [0, 1, 2], v = [1, 2, 0]. The generator cycles 0 -> 1 -> 2 -> 0. Taking t = 1 gives p^1(0) = 1, p^1(1) = 2, p^1(2) = 0, so v[i] = w[p^1(i)] yields v = [w[1], w[2], w[0]] = [1, 2, 0]. Return True.
'''

ENTRY = "group_action_word_equivalence"

def brute(p, w, v):
    n = len(p)
    seen = [False] * n
    order = 1
    for i in range(n):
        if seen[i]:
            continue
        j = i
        length = 0
        while not seen[j]:
            seen[j] = True
            j = p[j]
            length += 1
        order = order * length // math.gcd(order, length)
    for t in range(order):
        q = list(range(n))
        for _ in range(t):
            q = [p[x] for x in q]
        if all(v[i] == w[q[i]] for i in range(n)):
            return True
    return False

def gen_small(rng):
    fixed = [
        ([], [], []),
        ([0], [0], [0]),
        ([0], [0], [1]),
        ([0], [2], [2]),
        ([1, 0], [0, 1], [1, 0]),
        ([1, 0], [0, 1], [2, 2]),
        ([1, 2, 0], [0, 1, 2], [1, 2, 0]),
        ([1, 2, 0], [0, 1, 2], [2, 0, 1]),
        ([1, 2, 0], [0, 1, 2], [0, 1, 2]),
        ([1, 2, 0], [0, 1, 2], [1, 0, 2]),
        ([2, 0, 1], [0, 1, 2], [2, 0, 1]),
        ([1, 0], [1, 2], [2, 1]),
        ([1, 0], [1, 2], [1, 2]),
        ([1, 0], [1, 2], [2, 2]),
        ([2, 1, 0], [0, 1, 2], [2, 1, 0]),
        ([2, 1, 0], [0, 1, 2], [0, 1, 2]),
        ([2, 1, 0], [0, 1, 2], [2, 2, 0]),
        ([1, 2, 3 - 1], [0, 1, 2], [1, 2, 0]),
        ([2, 0, 1], [2, 2, 2], [2, 2, 2]),
        ([1, 0], [2, 2], [2, 2]),
        ([1, 2, 0], [1, 1, 1], [1, 1, 1]),
        ([1, 2, 0], [0, 0, 1], [1, 0, 0]),
        ([1, 2, 0], [0, 0, 1], [0, 1, 0]),
        ([1, 2, 0], [0, 0, 1], [0, 0, 1]),
        ([1, 2, 0], [2, 0, 0], [0, 2, 0]),
    ]
    tuples = list(fixed)
    while len(tuples) < 40:
        n = rng.randrange(0, 6)
        p = list(range(n))
        rng.shuffle(p)
        w = [rng.randrange(3) for _ in range(n)]
        v = [rng.randrange(3) for _ in range(n)]
        tuples.append((p, w, v))
    return tuples

def gen_large(rng):
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29,
              31, 37, 41, 43, 47, 53, 59, 61, 67, 71,
              73, 79, 83, 89]
    n = sum(primes)
    p = list(range(n))
    idx = 0
    for length in primes:
        nodes = list(range(idx, idx + length))
        for j in range(length):
            p[nodes[j]] = nodes[(j + 1) % length]
        idx += length
    cases = []
    for t in (7, 13, 17):
        w = [rng.randrange(3) for _ in range(n)]
        q = list(range(n))
        for _ in range(t):
            q = [p[x] for x in q]
        v = [w[q[i]] for i in range(n)]
        cases.append((p, w, v))
    return cases
