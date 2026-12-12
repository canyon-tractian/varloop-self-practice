import random

SPEC = '''
suffix_automaton_kth_pattern_lexicographic(T, P, k)

Given T and P, both strings over lowercase letters, and k an integer.

For a substring s of T, define right_contexts(s) as the set of suffixes T[i+len(s):] over all i such that T[i:i+len(s)] == s. Two substrings s and t of T are equivalent iff right_contexts(s) == right_contexts(t). For a substring s of T, minlen(s) and maxlen(s) are the minimum and maximum lengths of substrings t of T equivalent to s.

The pattern trie is the set of distinct nonempty substrings of P; each is a node. For each node x, if x occurs in T, its path value is (maxlen(x), minlen(x), len(x)); otherwise its path value is (-1, -1, len(x)). Sort the nodes by (path value, x) lexicographically. Let x* be the kth node, using 1-based indexing. Return the number of starting indices i in [0, len(T)-len(x*)] such that T[i:i+len(x*)] == x*. If k < 1 or k is greater than the number of distinct nonempty substrings of P, return -1.

Input limits: |T| <= 2000, |P| <= 200, 1 <= k <= 20100, alphabet lowercase letters. A solution must handle the largest sizes in about one second.

Worked example: suffix_automaton_kth_pattern_lexicographic("ababa", "aba", 1) == 3.
'''

ENTRY = "suffix_automaton_kth_pattern_lexicographic"

def brute(T, P, k):
    nodes = set(P[i:j] for i in range(len(P)) for j in range(i + 1, len(P) + 1))
    if k < 1 or k > len(nodes):
        return -1

    sub_T = list({T[i:j] for i in range(len(T)) for j in range(i + 1, len(T) + 1)})

    def right_contexts(s):
        res = set()
        n = len(T)
        m = len(s)
        for i in range(n - m + 1):
            if T.startswith(s, i):
                res.add(T[i + m:])
        return res

    R = {s: right_contexts(s) for s in sub_T}

    def value(x):
        if x not in R:
            return (-1, -1, len(x))
        rx = R[x]
        lengths = [len(y) for y in sub_T if R[y] == rx]
        return (max(lengths), min(lengths), len(x))

    items = [(value(x), x) for x in nodes]
    items.sort(key=lambda item: (item[0], item[1]))
    chosen = items[k - 1][1]

    count = 0
    n = len(T)
    m = len(chosen)
    for i in range(n - m + 1):
        if T.startswith(chosen, i):
            count += 1
    return count

def gen_small(rng):
    return [
        ("", "", 1),
        ("a", "", 1),
        ("", "a", 1),
        ("a", "a", 1),
        ("a", "a", 2),
        ("aa", "a", 1),
        ("aa", "a", 2),
        ("ab", "ab", 1),
        ("ab", "ab", 2),
        ("ab", "ab", 3),
        ("ab", "ab", 4),
        ("aba", "aba", 1),
        ("aba", "aba", 2),
        ("aba", "aba", 3),
        ("aba", "aba", 4),
        ("aba", "aba", 5),
        ("aba", "aba", 6),
        ("ababa", "aba", 1),
        ("ababa", "aba", 2),
        ("ababa", "aba", 3),
        ("ababa", "aba", 4),
        ("ababa", "aba", 5),
        ("ababa", "aba", 6),
        ("aab", "aa", 1),
        ("aab", "aa", 2),
        ("aab", "aa", 3),
        ("abc", "abc", 1),
        ("abc", "abc", 4),
        ("abc", "abc", 6),
        ("ba", "ba", 1),
    ]

def gen_large(rng):
    def rand_str(n):
        return ''.join(rng.choice('ab') for _ in range(n))

    T1 = rand_str(2000)
    P1 = rand_str(200)
    T2 = rand_str(2000)
    P2 = rand_str(200)
    T3 = rand_str(2000)
    P3 = rand_str(200)
    return [
        (T1, P1, 1),
        (T2, P2, 5000),
        (T3, P3, 10000),
    ]
