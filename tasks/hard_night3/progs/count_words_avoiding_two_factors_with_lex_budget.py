import itertools

SPEC = '''
count_words_avoiding_two_factors_with_lex_budget(n, alphabet, forbidden, limit)

Return the number of strings s of length n over alphabet such that:
- s avoids both strings in forbidden as contiguous factors;
- s is lexicographically strictly smaller than limit.

Lexicographic order uses the order of alphabet: compare positions from left to right, and at the first differing position the string whose alphabet character comes earlier is smaller. All strings have length n.

Input limits:
- 0 <= n <= 20000;
- 2 <= len(alphabet) <= 4, with distinct nonempty string characters? No: alphabet is a list of distinct single-character strings;
- forbidden is a list of exactly two distinct strings over alphabet, each of length 1..4;
- limit is a string of length n over alphabet.

The count can be very large and must be returned as a Python int.

Worked example:
count_words_avoiding_two_factors_with_lex_budget(2, ['a', 'b'], ['aa', 'bb'], 'ba') == 1
Reason: the length-2 strings are aa, ab, ba, bb. aa and bb are forbidden; ba is equal to the limit, not below it; only ab is allowed and below ba.
'''

ENTRY = "count_words_avoiding_two_factors_with_lex_budget"

def brute(n, alphabet, forbidden, limit):
    order = {ch: i for i, ch in enumerate(alphabet)}

    def lex_less(a, b):
        return [order[ch] for ch in a] < [order[ch] for ch in b]

    count = 0
    for tup in itertools.product(alphabet, repeat=n):
        s = ''.join(tup)
        if any(f in s for f in forbidden):
            continue
        if lex_less(s, limit):
            count += 1
    return count

def gen_small(rng):
    A2 = ['a', 'b']
    A3 = ['a', 'b', 'c']
    A4 = ['a', 'b', 'c', 'd']
    return [
        (0, A2, ['aa', 'bb'], ''),
        (1, A2, ['aa', 'bb'], 'a'),
        (1, A2, ['aa', 'bb'], 'b'),
        (1, A3, ['aa', 'bb'], 'a'),
        (1, A3, ['aa', 'bb'], 'c'),
        (2, A2, ['aa', 'bb'], 'aa'),
        (2, A2, ['aa', 'bb'], 'ab'),
        (2, A2, ['aa', 'bb'], 'ba'),
        (2, A2, ['aa', 'bb'], 'bb'),
        (2, A2, ['ab', 'ba'], 'aa'),
        (2, A2, ['ab', 'ba'], 'ab'),
        (2, A2, ['ab', 'ba'], 'ba'),
        (2, A2, ['ab', 'ba'], 'bb'),
        (2, A2, ['a', 'b'], 'aa'),
        (2, A2, ['aaa', 'bbb'], 'aa'),
        (2, A2, ['aaa', 'bbb'], 'bb'),
        (3, A2, ['aaa', 'bbb'], 'aba'),
        (3, A2, ['aaa', 'bbb'], 'bab'),
        (3, A2, ['aaa', 'bbb'], 'aaa'),
        (3, A2, ['aaa', 'bbb'], 'bbb'),
        (3, A3, ['aa', 'bb'], 'abc'),
        (3, A3, ['aa', 'bb'], 'aac'),
        (3, A3, ['aa', 'bb'], 'abc'),
        (4, A2, ['aa', 'bb'], 'abab'),
        (4, A2, ['aa', 'bb'], 'abba'),
        (4, A2, ['aa', 'bb'], 'baab'),
        (4, A2, ['aa', 'bb'], 'abbb'),
        (4, A3, ['aa', 'bb'], 'abca'),
        (4, A3, ['aa', 'bb'], 'abca'),
        (4, A4, ['aa', 'bb'], 'abcd'),
        (4, A2, ['aa', 'bb'], 'aaaa'),
        (4, A2, ['aa', 'bb'], 'bbbb'),
    ]

def gen_large(rng):
    n = 20000

    def rand_factor(alphabet, length):
        return ''.join(rng.choice(alphabet) for _ in range(length))

    def rand_limit(alphabet):
        return ''.join(rng.choice(alphabet) for _ in range(n))

    out = []
    for alphabet in (['a', 'b'], ['a', 'b', 'c'], ['a', 'b', 'c', 'd']):
        f1 = rand_factor(alphabet, 3)
        f2 = rand_factor(alphabet, 4)
        out.append((n, alphabet, [f1, f2], rand_limit(alphabet)))
    return out
