import random
import itertools

SPEC = '''
lex_limited_xor_automaton_count(alphabet, forbidden, n, parity, limit)

Count length-n words over the ordered alphabet `alphabet` that:
1. avoid every forbidden factor from `forbidden` (no forbidden string may appear as a substring);
2. have xor parity equal to `parity`: let idx(s) be the position of s in `alphabet`; the word's xor parity is (xor of idx(s) for each symbol s in the word) & 1;
3. are lexicographically strictly less than `limit`, using the alphabet order and comparing equal-length words symbol by symbol.

`limit` is always a string of length n over `alphabet`. `parity` is 0 or 1. Return the integer count.

Input limits: alphabet size 1..4, n from 0 to 5000, forbidden factors length 1..3, limit length n. A good solution must handle the largest sizes in about a second.

Worked example:
lex_limited_xor_automaton_count(['a', 'b'], ['aa'], 2, 1, 'ba') == 1
The only qualifying word is 'ab'.
'''

ENTRY = "lex_limited_xor_automaton_count"

def brute(alphabet, forbidden, n, parity, limit):
    idx = {s: i for i, s in enumerate(alphabet)}
    limit_idx = [idx[s] for s in limit]
    count = 0
    for word_tuple in itertools.product(alphabet, repeat=n):
        word = ''.join(word_tuple)
        word_idx = [idx[s] for s in word]
        if word_idx >= limit_idx:
            continue
        if any(f in word for f in forbidden):
            continue
        x = 0
        for v in word_idx:
            x ^= v
        if (x & 1) != parity:
            continue
        count += 1
    return count

def gen_small(rng):
    fixed = [
        (['a'], [], 0, 0, ''),
        (['a'], [], 1, 0, 'a'),
        (['a'], [], 2, 0, 'aa'),
        (['a', 'b'], [], 1, 0, 'b'),
        (['a', 'b'], [], 1, 1, 'b'),
        (['a', 'b'], [], 2, 0, 'ba'),
        (['a', 'b'], ['aa'], 2, 0, 'ba'),
        (['a', 'b'], ['ab'], 2, 1, 'ba'),
        (['a', 'b'], [], 2, 1, 'bb'),
        (['a', 'b'], [], 2, 0, 'bb'),
        (['a', 'b', 'c'], [], 1, 1, 'c'),
        (['a', 'b', 'c'], [], 1, 0, 'c'),
        (['a', 'b', 'c'], ['ab'], 2, 0, 'cb'),
        (['a', 'b'], ['ba'], 2, 1, 'bb'),
        (['a', 'b'], [], 3, 0, 'aaa'),
        (['a', 'b'], [], 3, 1, 'bbb'),
        (['a', 'b'], ['aa', 'bb'], 3, 0, 'bbb'),
        (['a', 'b', 'c'], ['abc'], 3, 0, 'cba'),
    ]
    out = list(fixed)
    while len(out) < 30:
        m = rng.choice([1, 2, 3])
        alphabet = list('abc'[:m])
        n = rng.choice([0, 1, 2, 3, 4])
        limit = ''.join(rng.choice(alphabet) for _ in range(n))
        forbidden = []
        for _ in range(rng.choice([0, 1, 2])):
            f = ''.join(rng.choice(alphabet) for _ in range(rng.choice([1, 2])))
            if f not in forbidden:
                forbidden.append(f)
        parity = rng.choice([0, 1])
        out.append((alphabet, forbidden, n, parity, limit))
    return out

def gen_large(rng):
    return [
        (['a', 'b', 'c'], ['aa', 'bb'], 5000, 0, 'a' * 4999 + 'b'),
        (['x', 'y'], ['xy'], 5000, 1, 'x' * 4999 + 'y'),
        (['p', 'q', 'r', 's'], ['pq', 'qr'], 5000, 0, 'p' * 4999 + 'q'),
    ]
