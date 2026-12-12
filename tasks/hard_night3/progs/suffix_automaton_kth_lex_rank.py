SPEC = '''
suffix_automaton_kth_lex_rank(text, max_len, bounds)

Return a list of integers, one for each bound in `bounds`, where the i-th integer is the number of distinct substrings of `text` whose length is at most `max_len` and that are lexicographically smaller than `bounds[i]`.

Lexicographic order is the usual string order: compare characters by Unicode code point; if one string is a prefix of the other, the shorter string is smaller. Bounds are strings over lowercase letters and satisfy len(bound) <= max_len.

Input limits: |text| <= 30000, 0 <= max_len <= |text|, len(bounds) <= 10, each bound length <= max_len, alphabet size <= 26. A correct solution must handle the largest inputs in about a second.

Worked example:
suffix_automaton_kth_lex_rank("ab", 2, ["a", "ab", "b", "ba"])
returns [0, 1, 2, 3]
because the distinct substrings of length at most 2 are "a", "ab", and "b", in lexicographic order "a" < "ab" < "b".
'''

ENTRY = "suffix_automaton_kth_lex_rank"

def brute(text, max_len, bounds):
    n = len(text)
    substrings = set()
    for i in range(n):
        limit = min(n, i + max_len)
        for j in range(i + 1, limit + 1):
            substrings.add(text[i:j])
    return [sum(1 for s in substrings if s < b) for b in bounds]

def gen_small(rng):
    fixed = [
        ("", 0, []),
        ("", 0, [""]),
        ("a", 0, [""]),
        ("a", 1, ["a"]),
        ("a", 1, ["b"]),
        ("ab", 2, ["a", "ab", "b", "ba"]),
        ("aa", 2, ["a", "aa", "b"]),
        ("abc", 3, ["ab", "abc", "b", "ac"]),
        ("ab", 1, ["a", "b"]),
        ("ab", 2, ["a", "ab"]),
        ("ba", 2, ["a", "b", "ba"]),
        ("abc", 1, ["a", "b", "c"]),
        ("abc", 2, ["ab", "bc", "ac"]),
    ]
    tuples = list(fixed)
    while len(tuples) < 30:
        n = rng.randint(0, 4)
        text = "".join(rng.choice("ab") for _ in range(n))
        max_len = rng.randint(0, n) if n > 0 else 0
        bounds = []
        for _ in range(rng.randint(0, 3)):
            bl = rng.randint(0, max_len)
            bounds.append("".join(rng.choice("ab") for _ in range(bl)))
        tuples.append((text, max_len, bounds))
    return tuples

def gen_large(rng):
    def rand_text(n):
        return "".join(rng.choice("abc") for _ in range(n))

    t1 = rand_text(30000)
    t2 = rand_text(30000)
    t3 = rand_text(30000)
    return [
        (t1, 30000, [t1, t1[::-1], "a" * 30000]),
        (t2, 30000, [t2, "b" * 30000, t2[::-1]]),
        (t3, 30000, [t3, t3[::-1], "c" * 30000]),
    ]
