SPEC = '''
Task: prefix_transform_segment_search

Signature:
    prefix_transform_segment_search(a)

Return value:
    An integer k, the minimum integer threshold for which the predicate below is true.
    If a is empty, return 0.

Definitions for nonempty a of length n:
    For integer k, for each i in 0..n-1 define
        prefix_value_i(k) = sum(a[0:i+1]) + k * (i + 1)
        suffix_value_i(k) = sum(a[i:n]) + k * (n - i)
    The predicate P(k) is true exactly when, for every i in 0..n-1,
        prefix_value_i(k) >= 0 or suffix_value_i(k) >= 0.
    Return the minimum integer k for which P(k) is true.

Rules:
    - k is an integer.
    - a is a list of integers.
    - The answer is guaranteed to exist and lie in [-1000000000, 1000000000].
    - Input size limits: 0 <= len(a) <= 200000; each element has absolute value at most 1000000000.
      A solution must handle the largest inputs in about one second.
    - Only plain Python literals are passed and returned.

Worked example:
    prefix_transform_segment_search([2, -1, 3]) == -1
'''

ENTRY = "prefix_transform_segment_search"

def brute(a):
    if not a:
        return 0
    n = len(a)
    pref = [0] * (n + 1)
    for i, x in enumerate(a):
        pref[i + 1] = pref[i] + x
    suff = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        suff[i] = suff[i + 1] + a[i]
    for k in range(-1000, 1001):
        ok = True
        for i in range(n):
            p = pref[i + 1] + k * (i + 1)
            s = suff[i] + k * (n - i)
            if not (p >= 0 or s >= 0):
                ok = False
                break
        if ok:
            return k
    return None

def gen_small(rng):
    tuples = [
        ([],),
        ((0,),),
        ((5,),),
        ((-5,),),
        ((1, 2, 3),),
        ((-1, -2, -3),),
        ((10, -10, 10),),
        ((0, 0, 0, 0),),
        ((100, -100, 100, -100),),
        ((7, 7, 7, 7, 7),),
        ((-3, 4, -5, 6, -7),),
        ((20, -20, 20, -20, 20, -20),),
        ((1, 1, 1, 1, 1, 1),),
        ((-1, -1, -1, -1, -1, -1),),
        ((2, -1, 2, -1, 2, -1),),
        ((5, -1, 5, -1, 5, -1, 5),),
        ((-5, 5, -5, 5, -5, 5),),
        ((3, 3, -3, -3),),
        ((-4, -4, 4, 4),),
        ((8, -8, -8, 8),),
        ((1, -2, 3, -4, 5, -6),),
        ((6, -5, 4, -3, 2, -1),),
        ((-2, -2, 2, 2, -2, 2),),
        ((9, -1, -1, -1, 9),),
        ((-9, 1, 1, 1, -9),),
    ]
    while len(tuples) < 25:
        n = rng.randint(1, 7)
        a = [rng.randint(-20, 20) for _ in range(n)]
        tuples.append((a,))
    return tuples

def gen_large(rng):
    arrays = []
    for _ in range(3):
        n = 200000
        arrays.append([rng.randint(-100, 100) for _ in range(n)])
    return [(a,) for a in arrays]
