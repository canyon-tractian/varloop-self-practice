SPEC = '''
suffix_automaton_prefix_frequency_query(text: str, queries: list[tuple[str, int]]) -> list[int]

Given a string `text` and a list of `queries`, return a list of integers with one entry per query.

Each query is a pair `(pattern, parity)`:
- `pattern` is a nonempty string over lowercase ASCII letters.
- `parity` is 0 for even starting positions and 1 for odd starting positions.

For a query, count occurrences of `pattern` in `text` whose 0-based starting index `i` satisfies `i % 2 == parity`. An occurrence is a slice `text[i:i + len(pattern)] == pattern` with `0 <= i <= len(text) - len(pattern)`. If `pattern` does not occur, the count is 0.

Return a list of the same length as `queries`, in the same order.

Input limits: `0 <= len(text) <= 200000`; `1 <= len(queries) <= 2000`; `1 <= len(pattern) <= 1000`; the sum of `len(pattern)` over all queries is at most 100000; `parity` is always 0 or 1. The solution must handle the largest inputs in about one second.

Worked example:
`suffix_automaton_prefix_frequency_query("ababa", [("aba", 0), ("aba", 1), ("ba", 1), ("a", 0)])` returns `[2, 0, 2, 3]`.
'''

ENTRY = "suffix_automaton_prefix_frequency_query"

def brute(text: str, queries: list[tuple[str, int]]) -> list[int]:
    n = len(text)
    answers = []
    for pattern, parity in queries:
        m = len(pattern)
        count = 0
        if m == 0:
            answers.append(0)
            continue
        for i in range(0, n - m + 1):
            if i % 2 == parity and text[i:i + m] == pattern:
                count += 1
        answers.append(count)
    return answers

def gen_small(rng):
    cases = [
        ("", [("a", 0), ("a", 1)]),
        ("a", [("a", 0), ("a", 1)]),
        ("a", [("aa", 0)]),
        ("aa", [("a", 0), ("a", 1), ("aa", 0), ("aa", 1)]),
        ("ab", [("ab", 0), ("ab", 1), ("ba", 0), ("ba", 1)]),
        ("ababa", [("aba", 0), ("aba", 1), ("ba", 1), ("a", 0)]),
        ("aaaa", [("aa", 0), ("aa", 1), ("a", 0), ("a", 1)]),
        ("abc", [("abc", 0), ("abc", 1), ("bc", 0), ("bc", 1)]),
        ("abcabc", [("abc", 0), ("abc", 1), ("ab", 0), ("ab", 1)]),
        ("aaaaaa", [("aaa", 0), ("aaa", 1), ("aa", 0), ("aa", 1)]),
        ("abba", [("ab", 0), ("ab", 1), ("ba", 0), ("ba", 1), ("bb", 0), ("bb", 1)]),
        ("aa", [("aa", 0), ("aa", 1)]),
        ("ab", [("a", 0), ("a", 1), ("b", 0), ("b", 1)]),
        ("abcba", [("abc", 0), ("abc", 1), ("cba", 0), ("cba", 1)]),
        ("aaaaaaaa", [("aaaa", 0), ("aaaa", 1)]),
        ("aba", [("aba", 0), ("aba", 1), ("bab", 0), ("bab", 1)]),
        ("abcab", [("abc", 0), ("abc", 1), ("bca", 0), ("bca", 1)]),
        ("aaaaaaaaaa", [("aaaaaa", 0), ("aaaaaa", 1)]),
    ]
    for _ in range(12):
        n = rng.randint(0, 7)
        text = ''.join(rng.choice('ab') for _ in range(n))
        queries = []
        for _ in range(rng.randint(1, 4)):
            m = rng.randint(1, 4)
            pattern = ''.join(rng.choice('ab') for _ in range(m))
            queries.append((pattern, rng.randint(0, 1)))
        cases.append((text, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200000
        text = ''.join(rng.choice('abcde') for _ in range(n))
        queries = []
        for i in range(2000):
            if i % 3 == 0:
                start = rng.randint(0, n - 50)
                pattern = text[start:start + 50]
            else:
                pattern = ''.join(rng.choice('abcde') for _ in range(50))
            queries.append((pattern, rng.randint(0, 1)))
        cases.append((text, queries))
    return cases
