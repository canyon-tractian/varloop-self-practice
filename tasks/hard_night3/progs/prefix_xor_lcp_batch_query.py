import functools

SPEC = '''
prefix_xor_lcp_batch_query(strings, queries)

Given a list of strings and a list of queries, return a list of integers.

For each string s, compute xor_value(s) as the bitwise XOR of ord(c) for every character c in s. The XOR of an empty string is 0.

Each query is a pair (prefix, target_xor). Consider only strings s in strings whose xor_value(s) equals target_xor. Return the maximum length of the common prefix between prefix and s. If no such string exists, return -1.

Return value: a list of ints, one per query, in the same order as queries.

Limits:
- strings: at most 5000 strings, each at most 1000 characters, total length of all strings at most 200000.
- queries: at most 5000 queries, each prefix at most 1000 characters, total length of all prefixes at most 200000.
- target_xor is a nonnegative integer.
- Strings consist of lowercase ASCII letters.
- The solution must handle the largest sizes in about a second.

Worked example:
strings = ["abc", "abd"]
queries = [("ab", 96), ("ab", 103), ("ac", 96)]
xor_value("abc") = 96 and xor_value("abd") = 103.
Return [2, 2, 1].
'''

ENTRY = "prefix_xor_lcp_batch_query"

def brute(strings, queries):
    answers = []
    for prefix, target_xor in queries:
        best = -1
        found = False
        for s in strings:
            value = 0
            for ch in s:
                value ^= ord(ch)
            if value != target_xor:
                continue
            found = True
            length = 0
            for a, b in zip(prefix, s):
                if a != b:
                    break
                length += 1
            if length > best:
                best = length
        answers.append(best if found else -1)
    return answers

def gen_small(rng):
    cases = []
    cases.append(([], []))
    cases.append(([], [("abc", 0)]))
    cases.append(([""], [("", 0)]))
    cases.append((["abc"], [("abc", functools.reduce(lambda a, b: a ^ b, map(ord, "abc"), 0))]))
    cases.append((["abc"], [("abd", functools.reduce(lambda a, b: a ^ b, map(ord, "abc"), 0))]))
    cases.append((["abc", "abd"], [("ab", functools.reduce(lambda a, b: a ^ b, map(ord, "abc"), 0))]))
    cases.append((["abc", "abd"], [("ab", functools.reduce(lambda a, b: a ^ b, map(ord, "abd"), 0))]))
    cases.append((["ab", "ba"], [("a", functools.reduce(lambda a, b: a ^ b, map(ord, "ab"), 0))]))
    cases.append((["ab", "ab"], [("ab", functools.reduce(lambda a, b: a ^ b, map(ord, "ab"), 0))]))
    cases.append((["aa"], [("a", 0)]))
    cases.append((["aa"], [("a", 1)]))
    cases.append((["abc"], [("abc", 255)]))
    for _ in range(18):
        n = rng.randint(0, 4)
        strings = [
            "".join(rng.choice("abc") for _ in range(rng.randint(0, 5)))
            for _ in range(n)
        ]
        m = rng.randint(0, 4)
        queries = []
        for _ in range(m):
            prefix = "".join(rng.choice("abc") for _ in range(rng.randint(0, 5)))
            if strings and rng.random() < 0.7:
                s = rng.choice(strings)
                target = functools.reduce(lambda a, b: a ^ b, map(ord, s), 0)
            else:
                target = rng.randint(0, 255)
            queries.append((prefix, target))
        cases.append((strings, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        strings = [
            "".join(rng.choice("abc") for _ in range(40))
            for _ in range(5000)
        ]
        queries = [
            (
                "".join(rng.choice("abc") for _ in range(40)),
                rng.randint(0, 255),
            )
            for _ in range(5000)
        ]
        cases.append((strings, queries))
    return cases
