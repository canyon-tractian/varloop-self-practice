SPEC = '''
minimum_edit_path_in_binary_trie_with_budget(s: str, pattern: str, budget: int) -> int

A binary trie is the implicit tree whose nodes are binary prefixes. A path is a binary string x: the path from the root to the node labeled x.

Cost of a path x is its Levenshtein edit distance to pattern (insert, delete, or substitute one bit).

The xor edit distance between x and s is defined by padding the shorter string with 0s to length max(len(x), len(s)) and counting positions where the two padded strings differ.

Find a path x of any length whose xor edit distance to s is at most budget, minimizing the Levenshtein edit distance between x and pattern. Return that minimum cost. If no path satisfies the budget, return -1.

Input limits: 0 <= len(s), len(pattern) <= 90, 0 <= budget <= 40. The largest inputs must be handled in about a second.

Worked example:
minimum_edit_path_in_binary_trie_with_budget("111", "000", 1) == 2
Reason: x = "110" has xor edit distance 1 from "111" (only the last bit differs) and Levenshtein distance 2 from "000". No path with cost at most 1 satisfies the budget.
'''

ENTRY = "minimum_edit_path_in_binary_trie_with_budget"

def brute(s, pattern, budget):
    def levenshtein(a, b):
        dp = list(range(len(b) + 1))
        for i in range(1, len(a) + 1):
            prev = dp[0]
            dp[0] = i
            for j in range(1, len(b) + 1):
                old = dp[j]
                cost = 0 if a[i - 1] == b[j - 1] else 1
                dp[j] = min(dp[j] + 1, dp[j - 1] + 1, prev + cost)
                prev = old
        return dp[len(b)]

    def xor_distance(x, y):
        length = max(len(x), len(y))
        x_padded = x + "0" * (length - len(x))
        y_padded = y + "0" * (length - len(y))
        return sum(1 for p, q in zip(x_padded, y_padded) if p != q)

    if budget < 0:
        return -1

    max_len = len(s) + 2 * len(pattern) + 1
    best = None
    for length in range(max_len + 1):
        for mask in range(1 << length):
            x = format(mask, "0{}b".format(length))
            if xor_distance(x, s) <= budget:
                cost = levenshtein(x, pattern)
                if best is None or cost < best:
                    best = cost
    return -1 if best is None else best

def gen_small(rng):
    return [
        ("", "", 0),
        ("", "0", 0),
        ("", "1", 0),
        ("0", "", 0),
        ("1", "", 0),
        ("0", "0", 0),
        ("1", "1", 0),
        ("0", "1", 0),
        ("1", "0", 0),
        ("00", "00", 1),
        ("11", "00", 2),
        ("101", "010", 1),
        ("111", "000", 1),
        ("111", "000", 2),
        ("111", "000", 3),
        ("1010", "0101", 2),
        ("0101", "1010", 4),
        ("0011", "1100", 2),
        ("010", "101", 1),
        ("011", "110", 1),
        ("000", "111", 0),
        ("111", "000", 0),
        ("10", "11", 1),
        ("01", "10", 1),
        ("001", "010", 2),
        ("100", "001", 2),
        ("0101", "0000", 1),
        ("1111", "0000", 3),
        ("0000", "1111", 4),
        ("1010", "1010", 0),
    ]

def gen_large(rng):
    return [
        ("1" * 90, "0" * 80, 35),
        ("0" * 90, "1" * 80, 40),
        (("1010" * 23 + "10"), ("0101" * 20), 25),
    ]
