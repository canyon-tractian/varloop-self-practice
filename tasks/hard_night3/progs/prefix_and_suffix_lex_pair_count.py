import random
import string

SPEC = '''
prefix_and_suffix_lex_pair_count(prefixes, suffixes, lower, upper)

You are given two sorted lists of strings, `prefixes` and `suffixes`, and two strings `lower` and `upper`.
Lexicographic order is the usual string order: compare characters left to right; if one string is a prefix of another, the shorter string is smaller.

Count the number of ordered pairs `(p, s)` such that `p` is an element of `prefixes`, `s` is an element of `suffixes`, and the concatenation `p + s` lies strictly inside the open lexicographic interval `(lower, upper)`. That is:

    lower < p + s < upper

If `lower >= upper`, the count is `0`. Empty strings are allowed. Duplicate elements in `prefixes` or `suffixes` are distinct occurrences and each occurrence is counted separately.

Return only an integer.

Input limits: `0 <= len(prefixes), len(suffixes) <= 10000`; every string has length at most `20`; `lower` and `upper` have length at most `20`. The solution must handle the largest inputs in about one second.

Worked example:
    prefixes = ["ab", "b"]
    suffixes = ["c", "d"]
    lower = "b"
    upper = "c"
    returns 2
    because the concatenations are "abc", "abd", "bc", "bd"; only "bc" and "bd" satisfy "b" < x < "c".
'''

ENTRY = "prefix_and_suffix_lex_pair_count"


def brute(prefixes, suffixes, lower, upper):
    if lower >= upper:
        return 0
    count = 0
    for p in prefixes:
        for s in suffixes:
            t = p + s
            if lower < t < upper:
                count += 1
    return count


def gen_small(rng):
    return [
        ([], [], "", "z"),
        ([], ["a"], "", "z"),
        (["a"], [], "", "z"),
        (["a"], ["b"], "", "z"),
        (["a"], ["b"], "a", "z"),
        (["a"], ["b"], "ab", "z"),
        (["a"], ["b"], "", "ab"),
        (["a"], ["b"], "a", "ab"),
        (["a"], ["b"], "a", "ac"),
        (["a", "a"], ["b"], "", "z"),
        (["a"], ["b", "b"], "", "z"),
        (["a", "b"], ["c", "d"], "", "z"),
        (["a", "b"], ["c", "d"], "b", "c"),
        (["a", "b"], ["c", "d"], "b", "bd"),
        (["a", "b"], ["c", "d"], "bc", "bd"),
        (["abc"], ["d"], "ab", "abd"),
        (["ab"], ["cd"], "abc", "abd"),
        (["ab"], ["cd"], "abcd", "abce"),
        (["ab"], ["cd"], "abc", "abcd"),
        (["a"], ["a"], "a", "aa"),
        (["a"], ["a"], "a", "ab"),
        (["a"], ["a"], "aa", "ab"),
        (["z"], ["z"], "", "a"),
        (["a"], ["z"], "b", "c"),
        (["a", "b"], ["a", "b"], "b", "b"),
        (["a", "b"], ["a", "b"], "c", "a"),
        (["aa", "ab"], ["a"], "aa", "ab"),
        (["ab"], ["a"], "a", "b"),
        (["a", "b"], ["a", "b"], "", ""),
        (["a", "b"], ["a", "b"], "", "a"),
    ]


def gen_large(rng):
    alphabet = string.ascii_lowercase

    def make_strings(n):
        xs = []
        for _ in range(n):
            xs.append("".join(rng.choice(alphabet) for _ in range(12)))
        xs.sort()
        return xs

    return [
        (make_strings(10000), make_strings(10000), "", "~"),
        (make_strings(10000), make_strings(10000), "a", "z"),
        (make_strings(10000), make_strings(10000), "m", "n"),
    ]
