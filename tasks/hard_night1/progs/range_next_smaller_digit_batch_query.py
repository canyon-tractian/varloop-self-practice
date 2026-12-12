SPEC = '''
range_next_smaller_digit_batch_query(s, queries)

Given a string s of decimal digits, length n, and a list of inclusive queries (l, r), answer one query at a time.

For each query (l, r):
- Consider the window s[l:r+1].
- Let p be the index of the leftmost occurrence of the maximum digit in that window.
- Find the smallest index q > p such that int(s[q]) < int(s[p]).
- If no such q exists, use -1.

Return a list of integers, one per query, in the same order as queries.

Input limits:
- 1 <= n <= 200000.
- 0 <= m <= 200000 queries.
- Each query satisfies 0 <= l <= r < n.
- s contains only characters '0' through '9'.
- The solution must handle the largest sizes in about a second.

Worked example:
s = "31415926"
queries = [(0, 7), (0, 4), (6, 7), (0, 0)]
return [6, 6, -1, 1]
'''

ENTRY = "range_next_smaller_digit_batch_query"

def brute(s, queries):
    n = len(s)
    ans = []
    for l, r in queries:
        max_digit = -1
        p = l
        for i in range(l, r + 1):
            d = ord(s[i]) - ord('0')
            if d > max_digit:
                max_digit = d
                p = i
        q = -1
        for j in range(p + 1, n):
            if ord(s[j]) - ord('0') < max_digit:
                q = j
                break
        ans.append(q)
    return ans

def gen_small(rng):
    return [
        ("5", []),
        ("5", [(0, 0)]),
        ("7", [(0, 0)]),
        ("0", [(0, 0)]),
        ("9", [(0, 0)]),
        ("222", [(0, 2)]),
        ("999", [(0, 2)]),
        ("987", [(0, 2)]),
        ("123", [(0, 2)]),
        ("31415926", [(0, 7), (0, 4), (6, 7), (0, 0)]),
        ("1234567890", [(0, 9)]),
        ("111", [(0, 0), (1, 1), (2, 2)]),
        ("121", [(0, 2)]),
        ("121", [(0, 1), (1, 2)]),
        ("101", [(0, 2)]),
        ("202", [(0, 2)]),
        ("1234", [(0, 3)]),
        ("4321", [(0, 3)]),
        ("1123", [(0, 3)]),
        ("3211", [(0, 3)]),
        ("1001", [(0, 3)]),
        ("1100", [(0, 3)]),
        ("102", [(0, 2)]),
        ("201", [(0, 2)]),
        ("123", [(0, 0), (1, 1), (2, 2)]),
        ("555", [(0, 2), (0, 1), (1, 2)]),
        ("9876543210", [(0, 9)]),
        ("0123456789", [(0, 9)]),
        ("999000111", [(0, 8)]),
        ("1357913579", [(0, 9)]),
    ]

def gen_large(rng):
    n = 200000
    m = 200000
    s = ''.join(str(rng.randrange(10)) for _ in range(n))

    q1 = []
    for _ in range(m):
        l = rng.randrange(n)
        r = rng.randrange(l, n)
        q1.append((l, r))

    q2 = sorted(q1)

    q3 = []
    for _ in range(m):
        l = rng.randrange(n)
        r = rng.randrange(l, n)
        q3.append((l, r))

    return [(s, q1), (s, q2), (s, q3)]
