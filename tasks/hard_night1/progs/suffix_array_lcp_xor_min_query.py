SPEC = '''
suffix_array_lcp_xor_min_query(s, suffix_array, queries)

Given a lowercase string s of length n, a suffix array suffix_array (a permutation of range(n), sorted by the suffixes s[i:]), and a batch of queries, answer each query.

Definitions:
- For j from 1 to n-1, let lcp[j] be the length of the common prefix of s[suffix_array[j-1]:] and s[suffix_array[j]:]. Set lcp[0] = 0.
- The LCP of suffix i is lcp[j] where j is the position of i in suffix_array.
- The suffix-xor prefix of suffix i is xor of ord(s[j]) for all j from i to n-1.
- For a query [v, target], find the smallest integer index i in [0, n-1] such that lcp_of_suffix(i) == v and suffix_xor_prefix(i) == target. If no such index exists, answer -1.

Return a list of integers, one answer per query, in query order.

Input limits:
- 0 <= n <= 50000.
- suffix_array is a valid suffix array for s.
- 0 <= len(queries) <= 5000.
- Each query is [v, target], where 0 <= v <= n-1 when n > 0 and 0 <= target <= 255.
- The solution must handle the largest sizes in about a second.

Worked example:
s = "ab"
suffix_array = [0, 1]
queries = [[0, 3], [0, 98], [1, 3]]
Output: [0, 1, -1]
'''

ENTRY = "suffix_array_lcp_xor_min_query"

def brute(s, suffix_array, queries):
    n = len(s)
    sfx = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        sfx[i] = sfx[i + 1] ^ ord(s[i])

    lcp_of_suffix = [0] * n
    for j in range(1, n):
        a = suffix_array[j - 1]
        b = suffix_array[j]
        k = 0
        while k < n - a and k < n - b and s[a + k] == s[b + k]:
            k += 1
        lcp_of_suffix[suffix_array[j]] = k

    answers = []
    for query in queries:
        v, target = query
        best = -1
        for i in range(n):
            if lcp_of_suffix[i] == v and sfx[i] == target:
                if best == -1 or i < best:
                    best = i
        answers.append(best)
    return answers

def gen_small(rng):
    cases = [
        ("", [], []),
        ("a", [0], [[0, 97], [0, 0]]),
        ("ab", [0, 1], [[0, 3], [0, 98], [1, 3]]),
        ("ba", [1, 0], [[0, 3], [0, 97], [0, 98]]),
        ("aa", [1, 0], [[0, 97], [1, 0], [1, 97]]),
        ("abc", [0, 1, 2], [[0, 96], [0, 1], [0, 99]]),
    ]
    for _ in range(24):
        n = rng.randint(0, 5)
        s = "".join(rng.choice("ab") for _ in range(n))
        sa = sorted(range(n), key=lambda i: s[i:])
        queries = []
        if n > 0:
            for _ in range(rng.randint(0, 4)):
                v = rng.randint(0, n - 1)
                target = rng.randint(0, 255)
                queries.append([v, target])
        cases.append((s, sa, queries))
    return cases

def gen_large(rng):
    n = 50000
    sa = list(range(n - 1, -1, -1))
    cases = []
    for ch, stride in (("a", 13), ("b", 17), ("c", 19)):
        s = ch * n
        code = ord(ch)
        queries = []
        for k in range(4000):
            v = (k * stride) % n
            target = code if k % 2 == 0 else 0
            queries.append([v, target])
        cases.append((s, list(sa), queries))
    return cases
