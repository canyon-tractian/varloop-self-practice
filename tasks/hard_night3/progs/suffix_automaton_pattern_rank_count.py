SPEC = '''
suffix_automaton_pattern_rank_count(s, ranks)

Build the suffix automaton of string s. A string t is accepted by that automaton iff t is a substring of s. The pattern rank of t is the number of starting positions i in s such that s[i:i + len(t)] == t (overlapping occurrences count). Given a list ranks of nonnegative integers, return the number of distinct accepted strings t whose pattern rank is in ranks.

Input:
- s: string over an alphabet of size at most 3, length at most 2000.
- ranks: list of at most 10 integers, each between 0 and 2000.

Output:
- int: count of distinct substrings t of s such that rank(t) is in ranks.

Limits:
- s length up to 2000.
- alphabet size at most 3.
- ranks length at most 10.
- solution must handle the largest inputs in about one second.

Worked example:
suffix_automaton_pattern_rank_count("ababa", [2]) == 4
The distinct substrings with rank 2 are "b", "ab", "ba", and "aba".
'''

ENTRY = "suffix_automaton_pattern_rank_count"

def brute(s, ranks):
    target = set(ranks)
    n = len(s)
    seen = set()
    answer = 0
    for i in range(n):
        for j in range(i + 1, n + 1):
            t = s[i:j]
            if t in seen:
                continue
            seen.add(t)
            rank = 0
            for start in range(n - len(t) + 1):
                if s.startswith(t, start):
                    rank += 1
            if rank in target:
                answer += 1
    return answer

def gen_small(rng):
    return [
        ("", [1]),
        ("", []),
        ("a", [1]),
        ("a", [0]),
        ("aa", [1, 2]),
        ("ab", [1]),
        ("aba", [1, 2]),
        ("aab", [1, 2]),
        ("abc", [1]),
        ("aaa", [1, 2, 3]),
        ("abab", [1, 2]),
        ("aaaa", [2, 3]),
        ("abcab", [1]),
        ("abcba", [1, 2]),
        ("aaab", [1, 2, 3]),
        ("abca", [1]),
        ("abcabc", [1, 2]),
        ("aaaaaa", [3, 4, 5]),
        ("abcabcabc", [1, 2, 3]),
        ("abcba", [2]),
        ("aaaaaaaa", [4, 5, 6, 7]),
        ("ababab", [2, 3]),
        ("aaaaaaaaaa", [5, 6, 7, 8, 9]),
        ("abcabcabc", [2, 3]),
        ("aaaaaaaaaaaa", [6, 7, 8, 9, 10, 11]),
        ("abcba", [1, 2, 3]),
        ("aaaaaaaaaaaaaa", [7, 8, 9, 10, 11, 12, 13]),
    ]

def gen_large(rng):
    alphabets = ["ab", "abc", "ab"]
    out = []
    for alpha in alphabets:
        s = "".join(rng.choice(alpha) for _ in range(2000))
        ranks = sorted(rng.sample(range(1, 20), 5))
        out.append((s, ranks))
    return out
