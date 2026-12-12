import itertools

SPEC = '''
count_string_reindexings_preserving_sort_order(word: str) -> int

Given a word over the lowercase letters a-r, count the reindexings that preserve the relative order of equal characters and strictly increasing subsequence patterns.

Let S be the sorted list of distinct symbols appearing in word. A reindexing is a permutation pi of S, i.e. a bijection from S to S. It is valid if and only if, for every pair of positions i < j in word, whenever word[i] < word[j] alphabetically, we also have pi(word[i]) < pi(word[j]) alphabetically. Equal characters remain equal, so their relative order is preserved.

Return the number of valid permutations pi.

Input limits: word may be empty; it has length at most 200 and at most 18 distinct symbols. The largest cases must be handled in about a second.

Worked example: word = "acb". S = ["a", "b", "c"]. The constraints are pi("a") < pi("c") and pi("a") < pi("b"); pi("b") and pi("c") are unconstrained relative to each other. Thus pi("a") must be "a", and pi("b"), pi("c") can be assigned in 2 ways. The function returns 2.
'''

ENTRY = "count_string_reindexings_preserving_sort_order"

def brute(word):
    S = sorted(set(word))
    count = 0
    for perm in itertools.permutations(S):
        mapping = dict(zip(S, perm))
        ok = True
        n = len(word)
        for i in range(n):
            wi = word[i]
            for j in range(i + 1, n):
                wj = word[j]
                if wi < wj and not (mapping[wi] < mapping[wj]):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            count += 1
    return count

def gen_small(rng):
    words = [
        "", "a", "aa", "ab", "ba", "abc", "acb", "bac", "bca", "cab",
        "aba", "aab", "abb", "abcba", "abca", "abcb", "acba", "abac",
        "abdc", "adbc", "adcb", "abcd", "acdb", "bacd", "bcad", "cbad",
        "dabc", "bdca", "cdab", "dcab"
    ]
    return [(w,) for w in words]

def gen_large(rng):
    letters = "abcdefghijklmnopqrstuvwxyz"[:18]
    cases = []
    for _ in range(3):
        word = "".join(rng.sample(letters, 18))
        word += "".join(rng.choice(letters) for _ in range(132))
        cases.append((word,))
    return cases
