import itertools

SPEC = '''
count_strings_automaton_lex_budget_no_factors(alphabet, forbidden, n, budget)

Return the number of strings of length n over the given alphabet that:
1. avoid every nonempty forbidden factor as a contiguous substring, and
2. are lexicographically strictly less than budget.

Lexicographic order is the order of characters in alphabet, not ASCII order.
budget must have length n and use only characters from alphabet.
forbidden is a list of nonempty strings over alphabet.
The empty string is not lexicographically less than itself.

Input size limits:
- alphabet length is at most 3
- n is at most 20000
- forbidden list length is at most 4
- each forbidden factor length is at most 3
- the sum of forbidden factor lengths is at most 9
- budget length equals n
- the answer may be very large and must be returned as a Python int

The largest allowed inputs must be handled in about one second.

Worked example:
count_strings_automaton_lex_budget_no_factors("ab", ["aa"], 2, "ba")
returns 1, because the only valid string below "ba" is "ab".
'''

ENTRY = "count_strings_automaton_lex_budget_no_factors"

def brute(alphabet, forbidden, n, budget):
    rank = {ch: i for i, ch in enumerate(alphabet)}
    count = 0
    for tup in itertools.product(alphabet, repeat=n):
        s = ''.join(tup)
        ok = True
        for f in forbidden:
            if f in s:
                ok = False
                break
        if not ok:
            continue
        less = False
        for a, b in zip(s, budget):
            if rank[a] < rank[b]:
                less = True
                break
            if rank[a] > rank[b]:
                less = False
                break
        if less:
            count += 1
    return count

def gen_small(rng):
    tuples = [
        ("ab", [], 0, ""),
        ("ab", [], 1, "a"),
        ("ab", [], 1, "b"),
        ("ab", [], 2, "aa"),
        ("ab", [], 2, "ab"),
        ("ab", [], 2, "bb"),
        ("ab", ["aa"], 2, "ba"),
        ("ab", ["aa"], 2, "aa"),
        ("ab", ["aa"], 2, "bb"),
        ("ab", ["aa"], 3, "bbb"),
        ("ab", ["aa"], 3, "aaa"),
        ("abc", ["bc"], 2, "ba"),
        ("abc", ["bc"], 2, "ca"),
        ("abc", ["bc"], 2, "aa"),
        ("abc", ["abc"], 3, "abc"),
        ("abc", ["abc"], 3, "abb"),
        ("ab", ["ab"], 2, "ba"),
        ("ab", ["ab"], 2, "aa"),
    ]
    while len(tuples) < 30:
        alphabet = rng.choice(["ab", "abc"])
        n = rng.randint(0, 3) if alphabet == "ab" else rng.randint(0, 2)
        forbidden = []
        for _ in range(rng.randint(0, 2)):
            flen = rng.randint(1, 2)
            f = ''.join(rng.choice(alphabet) for _ in range(flen))
            if f not in forbidden:
                forbidden.append(f)
        budget = ''.join(rng.choice(alphabet) for _ in range(n))
        tuples.append((alphabet, forbidden, n, budget))
    return tuples

def gen_large(rng):
    alphabet = "abc"
    n = 20000
    budget1 = ''.join(rng.choice(alphabet) for _ in range(n))
    budget2 = ''.join(rng.choice(alphabet) for _ in range(n))
    budget3 = ''.join(rng.choice(alphabet) for _ in range(n))
    return [
        (alphabet, ["ab", "bc", "ca"], n, budget1),
        (alphabet, ["aa", "bb", "cc"], n, budget2),
        (alphabet, ["abc", "bca", "cab"], n, budget3),
    ]
