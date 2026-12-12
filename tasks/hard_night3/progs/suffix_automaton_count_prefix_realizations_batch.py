import random

SPEC = '''
suffix_automaton_count_prefix_realizations_batch(text, queries, budget)

Build the suffix automaton of `text`. Each state has an endpos set: the set of positions in `text` that are the end of some string represented by that state. These positions are endpoints.

For a query string `q`, an endpoint `e` is realized by `q` within `budget` if there is a string `x` represented by some state such that `x` starts with `q`, `len(x) <= budget`, and `x` ends at `e`. Count distinct endpoints `e` for each query.

Return a list of integers, one per query, in the same order.

Rules:
- `text` is a string over lowercase letters, length 0..20000.
- `queries` is a list of strings over lowercase letters, length 0..64; each query length 0..32.
- `budget` is an integer 1..128.
- If `len(q) > budget`, the count for `q` is 0.
- An empty query is a prefix of every nonempty string; for nonempty text and budget >= 1 every position is an endpoint.
- Duplicate queries are counted independently.
- Return list length len(queries).

Input size limits: n <= 20000, len(queries) <= 64, len(q) <= 32, budget <= 128. A correct solution must handle all three largest cases in about a second.

Worked example: suffix_automaton_count_prefix_realizations_batch("aaaa", ["a", "aa", "b"], 2) == [4, 3, 0].
'''

ENTRY = "suffix_automaton_count_prefix_realizations_batch"

def brute(text, queries, budget):
    n = len(text)
    substrings = []
    for i in range(n):
        for j in range(i, n):
            substrings.append((j, text[i:j + 1]))
    answers = []
    for q in queries:
        ends = set()
        for j, x in substrings:
            if len(x) > budget:
                continue
            if x.startswith(q):
                ends.add(j)
        answers.append(len(ends))
    return answers

def gen_small(rng):
    cases = [
        ("", ["a"], 3),
        ("", [""], 1),
        ("abc", [""], 2),
        ("abc", ["ab"], 1),
        ("abc", ["ab"], 2),
        ("abc", ["abc"], 3),
        ("abc", ["abc"], 2),
        ("aaaa", ["a"], 2),
        ("aaaa", ["aa"], 2),
        ("aaaa", ["aa"], 3),
        ("aaaa", ["aaa"], 3),
        ("ab", ["a", "a"], 2),
        ("ab", ["b"], 1),
        ("ab", ["ab"], 2),
        ("ab", ["ba"], 2),
        ("abc", ["c"], 1),
        ("abc", ["bc"], 2),
        ("abc", ["abc"], 1),
        ("aaaa", ["aa"], 4),
        ("aaaa", ["aaaa"], 4),
        ("aaaa", ["aaaaa"], 4),
        ("abc", ["a", "b", "c"], 1),
        ("abc", ["a", "b", "c"], 3),
        ("ab", ["ab", "ba", "a"], 2),
        ("aa", ["a"], 2),
    ]
    for _ in range(30):
        n = rng.randint(0, 6)
        text = "".join(rng.choice("ab") for _ in range(n))
        nq = rng.randint(0, 3)
        queries = [
            "".join(rng.choice("ab") for _ in range(rng.randint(0, 3)))
            for _ in range(nq)
        ]
        budget = rng.randint(1, 4)
        cases.append((text, queries, budget))
    return cases

def gen_large(rng):
    text1 = "a" * 20000
    queries1 = ["a"] * 64
    budget1 = 128

    text2 = "".join(rng.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(20000))
    queries2 = [
        "".join(rng.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(16))
        for _ in range(64)
    ]
    budget2 = 128

    text3 = "ab" * 10000
    queries3 = ["ab"] * 64
    budget3 = 128

    return [
        (text1, queries1, budget1),
        (text2, queries2, budget2),
        (text3, queries3, budget3),
    ]
