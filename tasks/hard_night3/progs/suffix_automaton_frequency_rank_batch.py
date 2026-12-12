SPEC = '''
suffix_automaton_frequency_rank_batch(s: str, queries: list[str]) -> list[list[int]]

Given a string s over lowercase ASCII letters and a list of query strings, compute for each query q the pair [freq(q), rank(q)], where:

- freq(q) is the number of starting positions i in s such that s[i:i+len(q)] == q. Overlapping occurrences count.
- rank(q) is the number of nonempty prefixes r of s such that freq(r) >= freq(q). Ties share the same rank.
- The empty string is not a prefix and is not considered.
- Every query is guaranteed to be a nonempty prefix of s. Queries may contain duplicates.
- Return a list of [freq(q), rank(q)] pairs, one for each query, in the same order as queries.

Input size limits: len(s) <= 4000, len(queries) <= 1000. The solution must handle the largest inputs in about one second.

Worked example:
s = "abab"
queries = ["a", "ab", "aba", "abab"]
Output: [[2, 2], [2, 2], [1, 4], [1, 4]]
'''

ENTRY = "suffix_automaton_frequency_rank_batch"

def brute(s, queries):
    prefixes = [s[:i] for i in range(1, len(s) + 1)]

    def count_occ(text, pat):
        if not pat:
            return 0
        return sum(1 for i in range(0, len(text) - len(pat) + 1) if text.startswith(pat, i))

    freq = {p: count_occ(s, p) for p in prefixes}
    out = []
    for q in queries:
        f = count_occ(s, q)
        rank = sum(1 for p in prefixes if freq[p] >= f)
        out.append([f, rank])
    return out

def gen_small(rng):
    s_values = [
        "", "a", "aa", "ab", "ba", "abc", "aba",
        "abab", "aaaa", "abba", "aab", "abca"
    ]
    out = []
    for s in s_values:
        prefixes = [s[:i] for i in range(1, len(s) + 1)]
        out.append((s, prefixes))
        if prefixes:
            out.append((s, [prefixes[0]]))
            out.append((s, [prefixes[-1]]))
            out.append((s, [prefixes[len(prefixes) // 2]]))
    out.append(("", []))
    return out

def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 4000
        s = "".join(rng.choice("abc") for _ in range(n))
        queries = [s[:rng.randint(1, n)] for _ in range(800)]
        tuples.append((s, queries))
    return tuples
