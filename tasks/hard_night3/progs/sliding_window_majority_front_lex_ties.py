import random
from collections import Counter

SPEC = '''
sliding_window_majority_front_lex_ties(items: list[str], k: int) -> list[tuple[str, int]]

Given a list `items` of strings and an integer window size `k`, consider every contiguous window of length `k` in `items`.

For each window:
- Count occurrences of each value.
- Let `max_count` be the largest frequency in that window.
- Let `tied` be the set of values whose frequency equals `max_count`.
- Output a tuple `(lexicographically smallest value in tied, number of values in tied)`.

Return the list of these tuples for windows starting at index 0 through `len(items) - k`, in increasing start-index order.

Rules:
- `k >= 1`. If `k > len(items)`, return `[]`.
- All values come from an alphabet of at most 4 distinct strings, each of length at most 8.
- Lexicographic order is ordinary Python string order.
- Input size limits: `len(items)` up to 200000, `k` up to 100000. A correct solution must handle the largest sizes in about a second.

Worked example:
items = ["b", "a", "b", "a", "c"]
k = 3
Windows:
["b", "a", "b"] -> counts b=2, a=1 -> ("b", 1)
["a", "b", "a"] -> counts a=2, b=1 -> ("a", 1)
["b", "a", "c"] -> counts a=1, b=1, c=1 -> ("a", 3)
Return: [("b", 1), ("a", 1), ("a", 3)]
'''

ENTRY = "sliding_window_majority_front_lex_ties"


def brute(items, k):
    if k < 1:
        return []
    n = len(items)
    if k > n:
        return []
    result = []
    for start in range(0, n - k + 1):
        counts = Counter(items[start:start + k])
        max_count = max(counts.values())
        tied = [value for value, count in counts.items() if count == max_count]
        result.append((min(tied), len(tied)))
    return result


def gen_small(rng):
    cases = [
        ([], 1),
        (["a"], 1),
        (["a"], 2),
        (["a", "b"], 1),
        (["a", "b"], 2),
        (["b", "a"], 2),
        (["a", "a", "b"], 3),
        (["a", "b", "c"], 3),
        (["c", "b", "a"], 3),
        (["a", "b", "a", "b"], 2),
        (["a", "b", "a", "b"], 3),
        (["a", "a", "b", "b"], 4),
        (["a", "b", "c", "d"], 4),
        (["d", "c", "b", "a"], 4),
        (["a", "b", "a", "b", "a"], 5),
        (["a", "b", "a", "b", "c"], 5),
        (["a", "b", "a", "b", "a", "b"], 3),
        (["a", "b", "a", "b", "a", "b"], 6),
    ]
    for _ in range(12):
        n = rng.randint(0, 5)
        k = rng.randint(1, n + 1)
        items = [rng.choice(["a", "b", "c"]) for _ in range(n)]
        cases.append((items, k))
    return cases


def gen_large(rng):
    alphabet = ["a", "b", "c", "d"]
    cases = []
    for _ in range(3):
        n = 200000
        k = 100000
        items = [rng.choice(alphabet) for _ in range(n)]
        cases.append((items, k))
    return cases
