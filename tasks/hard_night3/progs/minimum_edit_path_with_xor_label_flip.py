SPEC = '''
minimum_edit_path_with_xor_label_flip(s, t, ls, lt)

Given two binary strings s and t of equal length n, and two prefix xor-label arrays ls and lt of length n + 1, find the minimum cost of a monotone path from node (0, 0) to node (n, n) in the product graph of the two strings.

Node (i, j) represents consuming the first i bits of s and the first j bits of t. Its xor label distance is d(i, j) = ls[i] ^ lt[j].

Allowed moves from (i, j):
- Move right: (i, j) -> (i + 1, j), cost d(i + 1, j) = ls[i + 1] ^ lt[j].
- Move down: (i, j) -> (i, j + 1), cost d(i, j + 1) = ls[i] ^ lt[j + 1].
- Move diagonal: (i, j) -> (i + 1, j + 1), cost 0 if s[i] == t[j], otherwise 1 + d(i + 1, j + 1) = 1 + (ls[i + 1] ^ lt[j + 1]).

The path cost is the sum of the move costs. Return the minimum path cost as a nonnegative integer.

Input size limits: 0 <= n <= 2000. Labels are nonnegative integers up to 2^64 - 1. The solution must handle the largest sizes in about a second.

Worked example:
s = "0", t = "1", ls = [0, 5], lt = [0, 3].
d(1, 0) = 5, d(0, 1) = 3, d(1, 1) = 6.
Right then down costs 5 + 6 = 11.
Down then right costs 3 + 6 = 9.
Diagonal costs 1 + 6 = 7.
Return 7.
'''

ENTRY = "minimum_edit_path_with_xor_label_flip"

def brute(s, t, ls, lt):
    n = len(s)
    INF = 10 ** 30

    def rec(i, j, cost):
        if i == n and j == n:
            return cost
        best = INF
        if i < n:
            best = min(best, rec(i + 1, j, cost + (ls[i + 1] ^ lt[j])))
        if j < n:
            best = min(best, rec(i, j + 1, cost + (ls[i] ^ lt[j + 1])))
        if i < n and j < n:
            if s[i] == t[j]:
                c = 0
            else:
                c = 1 + (ls[i + 1] ^ lt[j + 1])
            best = min(best, rec(i + 1, j + 1, cost + c))
        return best

    return rec(0, 0, 0)

def gen_small(rng):
    cases = [
        ("", "", [0], [0]),
        ("0", "0", [0, 0], [0, 0]),
        ("0", "1", [0, 5], [0, 3]),
        ("1", "1", [0, 7], [0, 7]),
        ("01", "01", [0, 1, 3], [0, 1, 3]),
        ("01", "10", [0, 1, 3], [0, 2, 1]),
        ("11", "00", [0, 9, 9], [0, 9, 9]),
        ("00", "11", [0, 0, 0], [0, 0, 0]),
        ("0", "1", [0, 0], [0, 0]),
        ("1", "0", [0, 15], [0, 15]),
        ("101", "101", [0, 1, 2, 3], [0, 1, 2, 3]),
        ("101", "010", [0, 1, 2, 3], [0, 4, 5, 6]),
        ("0", "1", [0, 2 ** 64 - 1], [0, 2 ** 64 - 1]),
        ("1", "0", [0, 2 ** 63], [0, 2 ** 63 - 1]),
    ]
    for _ in range(20):
        n = rng.randint(0, 4)
        s = "".join(rng.choice("01") for _ in range(n))
        t = "".join(rng.choice("01") for _ in range(n))
        ls = [0] + [rng.randint(0, 15) for _ in range(n)]
        lt = [0] + [rng.randint(0, 15) for _ in range(n)]
        cases.append((s, t, ls, lt))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 2000
        s = "".join(rng.choice("01") for _ in range(n))
        t = "".join(rng.choice("01") for _ in range(n))
        ls = [0] + [rng.getrandbits(64) for _ in range(n)]
        lt = [0] + [rng.getrandbits(64) for _ in range(n)]
        cases.append((s, t, ls, lt))
    return cases
