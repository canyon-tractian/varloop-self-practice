import itertools

SPEC = """
lexicographic_interleaving_rank_query(left, right, target, rank_bound) -> int

An interleaving of `left` and `right` is a string formed by repeatedly taking the next character of `left` or the next character of `right`, preserving the order inside each source string. Different choices that produce the same string are different interleavings.

Let `S` be the set of distinct strings obtainable by interleaving `left` and `right`. Sort `S` lexicographically and assign 1-based ranks to its members.

Return the number of interleavings (choice sequences) whose resulting string equals `target`, provided `target` is in `S` and its rank in `S` is at most `rank_bound`. Otherwise return `0`. `rank_bound` is a nonnegative integer; ranks start at `1`.

Input limits: `left` and `right` are lowercase strings over an alphabet of size at most 3; `len(left) <= 60`, `len(right) <= 60`, so `len(target) <= 120`; `0 <= rank_bound <= 10**18`. The solution must handle the largest sizes in about one second.

Worked example:
`lexicographic_interleaving_rank_query("ab", "ba", "abba", 2)` returns `2`, because the distinct interleaving strings are `abab`, `abba`, `baab`, `baba`, so `abba` has rank `2`, and two choice sequences produce `abba`. With `rank_bound=1`, it returns `0`.
"""

ENTRY = "lexicographic_interleaving_rank_query"


def brute(left, right, target, rank_bound):
    n, m = len(left), len(right)
    total = n + m
    distinct = set()
    count_target = 0
    for positions in itertools.combinations(range(total), n):
        pos = set(positions)
        chars = [""] * total
        li = ri = 0
        for i in range(total):
            if i in pos:
                chars[i] = left[li]
                li += 1
            else:
                chars[i] = right[ri]
                ri += 1
        s = "".join(chars)
        distinct.add(s)
        if s == target:
            count_target += 1
    if target not in distinct:
        return 0
    rank = sorted(distinct).index(target) + 1
    if rank <= rank_bound:
        return count_target
    return 0


def _random_target(rng, left, right):
    total = len(left) + len(right)
    if rng.random() < 0.5:
        chars = [""] * total
        li = ri = 0
        for i in range(total):
            take_left = li < len(left) and (ri >= len(right) or rng.random() < 0.5)
            if take_left:
                chars[i] = left[li]
                li += 1
            else:
                chars[i] = right[ri]
                ri += 1
        return "".join(chars)
    return "".join(rng.choice("ab") for _ in range(total))


def gen_small(rng):
    tuples = [
        ("", "", "", 0),
        ("", "", "", 1),
        ("", "abc", "abc", 0),
        ("", "abc", "abc", 1),
        ("abc", "", "abc", 1),
        ("a", "b", "ab", 1),
        ("a", "b", "ab", 0),
        ("a", "b", "ba", 2),
        ("a", "b", "ab", 2),
        ("aa", "aa", "aaaa", 1),
        ("aa", "aa", "aaaa", 0),
        ("ab", "ba", "abba", 2),
        ("ab", "ba", "abba", 1),
        ("ab", "ba", "abab", 1),
        ("ab", "ba", "baab", 3),
        ("ab", "ba", "baba", 4),
        ("ab", "ba", "abba", 4),
        ("abc", "def", "abcdef", 1),
        ("abc", "def", "abcdef", 0),
        ("abc", "def", "acbedf", 10),
        ("a", "a", "aa", 5),
        ("a", "b", "aa", 1),
        ("b", "a", "ba", 1),
        ("b", "a", "ba", 2),
        ("ab", "cd", "abcd", 1),
    ]
    for _ in range(12):
        left = "".join(rng.choice("ab") for _ in range(rng.randint(0, 3)))
        right = "".join(rng.choice("ab") for _ in range(rng.randint(0, 3)))
        target = _random_target(rng, left, right)
        rank_bound = rng.randint(0, 5)
        tuples.append((left, right, target, rank_bound))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        left = "".join(rng.choice("ab") for _ in range(60))
        right = "".join(rng.choice("ab") for _ in range(60))
        total = 120
        positions = set(rng.sample(range(total), 60))
        chars = [""] * total
        li = ri = 0
        for i in range(total):
            if i in positions:
                chars[i] = left[li]
                li += 1
            else:
                chars[i] = right[ri]
                ri += 1
        target = "".join(chars)
        rank_bound = 10 ** 18
        tuples.append((left, right, target, rank_bound))
    return tuples
