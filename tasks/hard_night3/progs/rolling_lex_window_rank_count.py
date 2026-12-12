SPEC = '''rolling_lex_window_rank_count(s, w, k, thresholds)

Given a string s over the 26 lowercase letters, a window length w, an integer k, and a list of threshold strings thresholds (each of length w), return a list of integers of the same length as thresholds.

For every contiguous length-w window x in s, define neighbors(x) as all length-w strings y over the same alphabet that differ from x in exactly one position. Let kth_neighbor(x) be the kth smallest element of neighbors(x) in lexicographic order (1-based). For each threshold t, the answer is the number of windows x for which kth_neighbor(x) < t (strict lexicographic comparison).

Rules:
- Lexicographic order is the usual string order.
- If w > len(s), every threshold answer is 0. If thresholds is empty, return [].
- Valid inputs satisfy 1 <= w <= 3, 1 <= k <= 25*w, len(s) <= 100000, len(thresholds) <= 1000, and every threshold has length w.
- The solution must handle the largest sizes in about one second.

Worked example: rolling_lex_window_rank_count("ab", 2, 1, ["aa", "ba", "bb"]) returns [0, 1, 1]. The only window is "ab"; its neighbors include "aa" (change the second character from b to a), so kth_neighbor("ab") = "aa". Thus "aa" is not below "aa", while "aa" is below both "ba" and "bb".'''
ENTRY = "rolling_lex_window_rank_count"

def brute(s, w, k, thresholds):
    alpha = 'abcdefghijklmnopqrstuvwxyz'
    if not isinstance(w, int) or w < 1:
        raise ValueError('w must be positive')
    if not isinstance(k, int) or k < 1:
        raise ValueError('k must be positive')
    max_k = w * (len(alpha) - 1)
    if k > max_k:
        raise ValueError('k too large')
    for t in thresholds:
        if len(t) != w:
            raise ValueError('threshold length mismatch')
    if w > len(s):
        return [0 for _ in thresholds]

    def neighbors(x):
        res = []
        for i in range(w):
            for ch in alpha:
                if ch == x[i]:
                    continue
                y = list(x)
                y[i] = ch
                res.append(''.join(y))
        return res

    def kth_neighbor(x):
        ns = neighbors(x)
        ns.sort()
        return ns[k - 1]

    answers = []
    for t in thresholds:
        count = 0
        for i in range(len(s) - w + 1):
            x = s[i:i + w]
            if kth_neighbor(x) < t:
                count += 1
        answers.append(count)
    return answers

def gen_small(rng):
    alpha = 'abcdefghijklmnopqrstuvwxyz'
    tuples = [
        ('', 1, 1, ['a']),
        ('a', 1, 1, ['a', 'b']),
        ('a', 1, 25, ['z']),
        ('aa', 2, 1, ['aa', 'ab', 'ba']),
        ('ab', 2, 1, ['aa', 'ba', 'bb']),
        ('ab', 2, 50, ['zz']),
        ('abc', 2, 10, []),
        ('abc', 3, 1, ['abc', 'abd']),
        ('abc', 4, 1, ['abcd']),
        ('aaa', 1, 1, ['a', 'b']),
        ('aaa', 1, 25, ['z']),
        ('ab', 2, 25, ['aa', 'ba', 'bb']),
        ('ba', 2, 1, ['aa', 'ba']),
        ('aa', 2, 50, ['zz']),
        ('abc', 2, 50, ['zz']),
    ]
    while len(tuples) < 30:
        w = rng.choice([1, 2])
        n = rng.randint(0, 5)
        s = ''.join(rng.choice(alpha) for _ in range(n))
        k = rng.randint(1, 25 * w)
        m = rng.randint(0, 3)
        thresholds = [''.join(rng.choice(alpha) for _ in range(w)) for _ in range(m)]
        tuples.append((s, w, k, thresholds))
    return tuples

def gen_large(rng):
    alpha = 'abcdefghijklmnopqrstuvwxyz'
    out = []
    for w in (2, 3, 3):
        n = 100000
        s = ''.join(rng.choice(alpha) for _ in range(n))
        k = rng.randint(1, 25 * w)
        m = 1000
        thresholds = [''.join(rng.choice(alpha) for _ in range(w)) for _ in range(m)]
        out.append((s, w, k, thresholds))
    return out
