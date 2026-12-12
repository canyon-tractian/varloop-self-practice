import random

SPEC = '''
suffix_lcp_range_query_batch(text, updates, queries)

text is a string over lowercase English letters. updates is a list of [index, character] pairs applied to text in the given order. queries is a list of [i, j] pairs. After all updates are applied, return a list of integers containing, for each query in order, the length of the longest common prefix of the two suffixes of the updated text starting at i and j.

Rules:
- Indices are valid after updates: 0 <= i, j < len(text).
- updates may contain repeated indices; later updates overwrite earlier ones.
- If i == j, the answer is len(text) - i.
- The output list has the same length as queries and contains only ints.
- Empty text is allowed; then queries must be empty and the output is [].
- Input size limits: len(text) <= 60000, len(updates) <= 1000, len(queries) <= 20000.
- A solution must handle the largest allowed inputs in about a second.

Worked example:
text = "aaab"
updates = [[3, "a"]]
queries = [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]]
After the update text is "aaaa", so the returned list is [3, 2, 1, 2, 1, 1].
'''

ENTRY = "suffix_lcp_range_query_batch"


def brute(text, updates, queries):
    chars = list(text)
    for pos, ch in updates:
        chars[pos] = ch
    s = ''.join(chars)

    def lcp(i, j):
        k = 0
        while i + k < len(s) and j + k < len(s) and s[i + k] == s[j + k]:
            k += 1
        return k

    return [lcp(i, j) for i, j in queries]


def gen_small(rng):
    cases = [
        ("", [], []),
        ("a", [], [[0, 0]]),
        ("aa", [], [[0, 1], [0, 0], [1, 1]]),
        ("abc", [], [[0, 2], [1, 2], [0, 1]]),
        ("abc", [[1, "x"]], [[0, 1], [1, 2], [0, 2]]),
        ("abcabc", [[3, "x"]], [[0, 3], [0, 0], [1, 4]]),
        ("aaaa", [[1, "b"]], [[0, 2], [0, 3], [1, 3]]),
        ("hello", [[0, "H"], [4, "!"]], [[0, 1], [0, 4], [2, 2]]),
        ("ab", [[0, "a"], [1, "b"]], [[0, 1]]),
        ("ab", [[0, "b"], [1, "a"]], [[0, 1], [0, 0], [1, 1]]),
    ]
    while len(cases) < 30:
        n = rng.randint(0, 6)
        text = ''.join(rng.choice('ab') for _ in range(n))
        updates = []
        for _ in range(rng.randint(0, 3)):
            if n:
                updates.append([rng.randrange(n), rng.choice('ab')])
        queries = []
        for _ in range(rng.randint(0, 4)):
            if n:
                queries.append([rng.randrange(n), rng.randrange(n)])
        cases.append((text, updates, queries))
    return cases[:30]


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 60000
        text = ''.join(rng.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(n))
        updates = [[rng.randrange(n), rng.choice('abcdefghijklmnopqrstuvwxyz')] for _ in range(1000)]
        queries = [[rng.randrange(n), rng.randrange(n)] for _ in range(20000)]
        cases.append((text, updates, queries))
    return cases
