import itertools

SPEC = '''
Count length-n strings over a small alphabet that avoid forbidden substrings while staying lexicographically below a given limit.

Function signature:
count_strings_avoiding_automaton_lex_limit(n, alphabet, forbidden, limit)

Inputs:
- n: integer, 0 <= n <= 2000.
- alphabet: list of distinct single-character strings, length 1 <= |alphabet| <= 4. The list order defines lexicographic order.
- forbidden: list of distinct nonempty strings over alphabet, length <= 8. Each forbidden string has length 1 <= len(f) <= 4.
- limit: string of length n over alphabet.

Return value:
- integer count of strings s of length n over alphabet such that:
  1. no forbidden string occurs as a contiguous substring of s; and
  2. s is lexicographically smaller than limit according to alphabet order.

Lexicographic comparison uses alphabet order and compares position by position. For n = 0, the only candidate is the empty string and it is not strictly below an equal-length limit.

Input size limits: n up to 2000, |alphabet| up to 4, |forbidden| up to 8, forbidden length up to 4. A correct solution must handle the largest sizes in about one second.

Worked example:
count_strings_avoiding_automaton_lex_limit(2, ['a', 'b'], ['aa'], 'ba') == 1
Only 'ab' avoids 'aa' and is lexicographically below 'ba'.
'''

ENTRY = "count_strings_avoiding_automaton_lex_limit"

def brute(n, alphabet, forbidden, limit):
    order = {ch: i for i, ch in enumerate(alphabet)}
    total = 0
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
        for i in range(n):
            if order[s[i]] != order[limit[i]]:
                less = order[s[i]] < order[limit[i]]
                break
        if less:
            total += 1
    return total

def gen_small(rng):
    tuples = [
        (0, ['a'], [], ''),
        (1, ['a'], [], 'a'),
        (1, ['a', 'b'], [], 'b'),
        (1, ['a', 'b'], [], 'a'),
        (1, ['a', 'b'], ['a'], 'b'),
        (2, ['a', 'b'], ['aa'], 'ba'),
        (2, ['a', 'b'], ['aa'], 'aa'),
        (2, ['a', 'b'], ['aa'], 'bb'),
        (2, ['a', 'b'], ['ab'], 'ba'),
        (2, ['a', 'b'], ['ba'], 'bb'),
        (3, ['a', 'b'], ['aa', 'bb'], 'bab'),
        (3, ['a', 'b', 'c'], [], 'cab'),
        (2, ['a'], ['a'], 'aa'),
        (2, ['a'], [], 'aa'),
        (1, ['a', 'b', 'c'], ['b'], 'c'),
        (1, ['a', 'b', 'c'], ['a', 'b'], 'c'),
        (2, ['a', 'b', 'c'], ['ac'], 'bc'),
        (3, ['a', 'b'], ['aba'], 'bab'),
        (0, ['a', 'b'], ['a'], ''),
        (1, ['a', 'b'], ['a', 'b'], 'a'),
        (2, ['a', 'b', 'c'], ['aa', 'bb', 'cc'], 'cba'),
        (4, ['a', 'b'], ['aa'], 'bbba'),
        (4, ['a', 'b'], ['aa', 'bb'], 'abba'),
        (3, ['a', 'b', 'c'], ['abc'], 'cba'),
    ]
    for _ in range(12):
        alpha_size = rng.choice([1, 2, 3])
        alphabet = [chr(ord('a') + i) for i in range(alpha_size)]
        n = rng.choice([0, 1, 2, 3])
        forbidden = []
        for _ in range(rng.choice([0, 1, 2])):
            f = ''.join(rng.choice(alphabet) for _ in range(rng.choice([1, 2])))
            if f not in forbidden:
                forbidden.append(f)
        limit = ''.join(rng.choice(alphabet) for _ in range(n))
        tuples.append((n, alphabet, forbidden, limit))
    return tuples

def gen_large(rng):
    return [
        (2000, ['a', 'b', 'c'], ['aa', 'bb', 'cc'], 'c' * 2000),
        (2000, ['a', 'b', 'c', 'd'], ['ab', 'ba', 'cd'], 'd' * 2000),
        (2000, ['a', 'b'], ['aa', 'bb', 'ab'], 'b' * 1999 + 'a'),
    ]
