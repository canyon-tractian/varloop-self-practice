SPEC = '''
suffix_value_budget_knn(s, values, queries)

Given a string s of length n, an integer list values of length n, and a list of integer budgets queries, consider every suffix of s. Suffix i starts at index i and has value values[i]. Build the suffix array SA of s: SA[j] is the starting index of the j-th lexicographically smallest suffix. Let rank[i] be the position of suffix i in SA.

For each query budget b, find the attainable value v that minimizes abs(v - b). If several distinct values attain the same minimal absolute difference, choose the smaller value. Among suffixes with the chosen value, choose the suffix with the smaller suffix-array rank; if there is still a tie, choose the smaller original index. Return (v, i), where i is the chosen suffix's original index. Return a list of such tuples, one per query, in query order.

Limits: 0 <= n <= 30000, 0 <= len(queries) <= 30000, values and budgets are integers in [-10^9, 10^9], and s consists of lowercase English letters. A correct solution must handle the largest sizes in about a second.

Worked example:
s = "aa"
values = [4, 4]
queries = [4]
The suffixes are i=0 "aa" and i=1 "a". Lexicographically "a" comes before "aa", so SA = [1, 0] and rank[1] = 0, rank[0] = 1. For budget 4, both suffixes have value 4 and difference 0. Among suffixes with value 4, the smaller suffix-array rank is suffix 1. Return [(4, 1)].
'''

ENTRY = "suffix_value_budget_knn"

def brute(s, values, queries):
    n = len(s)
    sa = sorted(range(n), key=lambda i: s[i:])
    rank = [0] * n
    for r, i in enumerate(sa):
        rank[i] = r
    out = []
    for b in queries:
        best_key = None
        best_value = None
        best_index = None
        for i in range(n):
            v = values[i]
            key = (abs(v - b), v, rank[i], i)
            if best_key is None or key < best_key:
                best_key = key
                best_value = v
                best_index = i
        if best_key is not None:
            out.append((best_value, best_index))
    return out

def gen_small(rng):
    cases = [
        ("", [], []),
        ("a", [7], [0, 7, 100]),
        ("ab", [10, 20], [15, 10, 20]),
        ("aa", [5, 5], [5]),
        ("ba", [3, 9], [6]),
        ("abc", [1, 9, 5], [5, 0, 100]),
        ("abc", [1, 9, 5], [5]),
        ("abc", [1, 9, 5], [5, 5]),
        ("abc", [1, 9, 5], [-100, 100]),
        ("abc", [1, 9, 5], [5]),
        ("abc", [1, 9, 5], [5]),
        ("abc", [1, 9, 5], [5]),
    ]
    for _ in range(15):
        n = rng.randint(0, 6)
        s = "".join(rng.choice("abc") for _ in range(n))
        values = [rng.randint(-20, 20) for _ in range(n)]
        queries = [rng.randint(-30, 30) for _ in range(rng.randint(0, 4))]
        cases.append((s, values, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 30000
        s = "".join(rng.choice("abc") for _ in range(n))
        values = [rng.randint(0, 10 ** 6) for _ in range(n)]
        queries = [rng.randint(0, 10 ** 6) for _ in range(30000)]
        cases.append((s, values, queries))
    return cases
