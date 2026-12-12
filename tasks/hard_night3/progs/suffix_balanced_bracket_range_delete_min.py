import random

SPEC = r'''
suffix_balanced_bracket_range_delete_min(s: str, queries: list[tuple[int, int]]) -> list[int]

Given a string s over the six bracket characters '(', '[', '{', ')', ']', '}', and a list of substring queries, return a list of integers. For each query (l, r), consider the substring s[l:r] and return the minimum number of characters that must be deleted so that the remaining string is balanced.

A string is balanced iff it is empty, or it is a concatenation of balanced strings, or it has the form '(' + balanced + ')', '[' + balanced + ']', or '{' + balanced + '}'. Matching pairs are '(' with ')', '[' with ']', and '{' with '}'. Nesting must be proper.

Input limits: 0 <= len(s) <= 400, 0 <= len(queries) <= 400, and every query satisfies 0 <= l <= r <= len(s). The solution must handle the largest inputs in about one second.

Worked example:
s = "([])"
queries = [(0, 4), (0, 2), (1, 3), (0, 0)]
return [0, 2, 0, 0]
'''

ENTRY = "suffix_balanced_bracket_range_delete_min"


def _is_balanced(t):
    pairs = {'(': ')', '[': ']', '{': '}'}
    stack = []
    for ch in t:
        if ch in pairs:
            stack.append(ch)
        else:
            if not stack:
                return False
            opener = stack.pop()
            if pairs[opener] != ch:
                return False
    return not stack


def brute(s, queries):
    answers = []
    for l, r in queries:
        t = s[l:r]
        best = len(t)
        for mask in range(0, 1 << len(t)):
            kept = ''.join(ch for i, ch in enumerate(t) if (mask >> i) & 1)
            if _is_balanced(kept):
                deletions = len(t) - bin(mask).count('1')
                if deletions < best:
                    best = deletions
        answers.append(best)
    return answers


def gen_small(rng):
    return [
        ("", []),
        ("", [(0, 0)]),
        ("(", [(0, 1)]),
        (")", [(0, 1)]),
        ("()", [(0, 2)]),
        ("((", [(0, 2)]),
        ("))", [(0, 2)]),
        ("([])", [(0, 4), (0, 2), (1, 3), (0, 0)]),
        ("([)]", [(0, 4)]),
        ("[(])", [(0, 4)]),
        ("{([])}", [(0, 6)]),
        ("{[(])}", [(0, 6)]),
        ("((()))", [(0, 6)]),
        (")))(((", [(0, 6)]),
        ("([{)]}", [(0, 6)]),
        ("((((((", [(0, 6)]),
        ("))))))", [(0, 6)]),
        ("(())()", [(0, 5)]),
        ("()()", [(0, 4)]),
        ("((())", [(0, 5)]),
        (")))(((", [(0, 6)]),
        ("[[[[", [(0, 4)]),
        ("]]]]", [(0, 4)]),
        ("{{{{", [(0, 4)]),
        ("}}}}", [(0, 4)]),
        ("([{)]}", [(0, 6)]),
        ("([{])}", [(0, 6)]),
        ("(([[))]]", [(0, 8)]),
        ("([)]", [(0, 4), (0, 2), (1, 3)]),
        ("{[(])}", [(0, 6), (1, 5), (2, 4)]),
    ]


def gen_large(rng):
    alphabet = "([{)]}"
    out = []
    for _ in range(3):
        s = ''.join(rng.choice(alphabet) for _ in range(400))
        queries = []
        for _ in range(400):
            l = rng.randrange(0, 401)
            r = rng.randrange(l, 401)
            queries.append((l, r))
        out.append((s, queries))
    return out
