SPEC = '''
cyclic_word_equivalence_weight_sum(strings, char_weights, position_weights)

You are given a list of strings `strings`. All strings have the same length `n` (possibly `0`).
`char_weights` maps every character used in `strings` to an integer weight.
`position_weights` is a list of `n` integers.

For a string `s` of length `n`, define its positional weight as:

    weight(s) = sum(char_weights[s[i]] * position_weights[i] for i in range(n))

Two strings are equivalent when one is a cyclic rotation of the other. For each equivalence class, find the rotation with the smallest positional weight. Return the sum of those smallest weights over all distinct equivalence classes.

Rules:
- Arguments are plain Python literals: `strings` is a list of strings, `char_weights` is a dict from single-character strings to ints, and `position_weights` is a list of ints.
- All strings in `strings` have the same length `n`.
- `0 <= n <= 4000`, `0 <= len(strings) <= 300`, and the total number of characters across `strings` is at most 1,200,000.
- Character and position weights are integers between -10**9 and 10**9.
- Return an integer.
- Do not assume that cyclic rotation preserves weight; position weights make different rotations have different weights.
- The solution must handle the largest inputs in about one second.

Worked example:
    strings = ["ab", "ba", "ac"]
    char_weights = {"a": 1, "b": 2, "c": 3}
    position_weights = [1, 10]

    The "ab"/"ba" class has rotations "ab" with weight 1*1 + 2*10 = 21 and "ba" with weight 2*1 + 1*10 = 12, so it contributes 12.
    The "ac"/"ca" class has rotations "ac" with weight 1*1 + 3*10 = 31 and "ca" with weight 3*1 + 1*10 = 13, so it contributes 13.
    Return 12 + 13 = 25.
'''

ENTRY = "cyclic_word_equivalence_weight_sum"

def brute(strings, char_weights, position_weights):
    n = len(strings[0]) if strings else 0
    classes = set()
    for s in strings:
        rotations = [s[i:] + s[:i] for i in range(n)]
        classes.add(min(rotations))
    total = 0
    for key in classes:
        best = None
        for i in range(n):
            t = key[i:] + key[:i]
            w = sum(char_weights[ch] * position_weights[j] for j, ch in enumerate(t))
            if best is None or w < best:
                best = w
        total += best
    return total

def gen_small(rng):
    cases = [
        ([], {}, []),
        ([''], {}, []),
        (['a'], {'a': 5}, [10]),
        (['ab'], {'a': 1, 'b': 2}, [1, 10]),
        (['ab', 'ba'], {'a': 1, 'b': 2}, [1, 10]),
        (['aa'], {'a': 3}, [5, 7]),
        (['ab'], {'a': -100, 'b': 100}, [1, 2]),
        (['abc'], {'a': 1, 'b': 2, 'c': 3}, [1, 2, 3]),
        (['abc', 'bca', 'cab'], {'a': 1, 'b': 2, 'c': 3}, [1, 2, 3]),
        (['ab', 'ac'], {'a': 1, 'b': 2, 'c': 3}, [1, 10]),
        (['aab'], {'a': 1, 'b': 2}, [1, 2, 3]),
        (['aba'], {'a': 1, 'b': 2}, [1, 2, 3]),
        (['ab', 'ba', 'ab'], {'a': 4, 'b': -1}, [3, 1]),
        (['aaa'], {'a': -7}, [2, 4, 6]),
        (['abc', 'acb'], {'a': 5, 'b': -2, 'c': 4}, [1, 1, 1]),
        (['ab'], {'a': 0, 'b': 0}, [9, 8]),
        (['ab'], {'a': 10**9, 'b': -10**9}, [1, 1]),
        (['ba'], {'a': 10**9, 'b': -10**9}, [1, 1]),
    ]
    for _ in range(12):
        n = rng.randint(1, 4)
        alphabet = ['a', 'b'] if rng.random() < 0.7 else ['a', 'b', 'c']
        char_weights = {ch: rng.randint(-20, 20) for ch in alphabet}
        position_weights = [rng.randint(-5, 5) for _ in range(n)]
        m = rng.randint(1, 3)
        strings = [''.join(rng.choice(alphabet) for _ in range(n)) for _ in range(m)]
        if strings and rng.random() < 0.5:
            s = strings[0]
            k = rng.randint(0, n - 1)
            strings.append(s[k:] + s[:k])
        cases.append((strings, char_weights, position_weights))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 4000
        m = 250
        alphabet = ['a', 'b', 'c']
        char_weights = {ch: rng.randint(-10**6, 10**6) for ch in alphabet}
        position_weights = [rng.randint(-10**6, 10**6) for _ in range(n)]
        strings = [''.join(rng.choice(alphabet) for _ in range(n)) for _ in range(m)]
        cases.append((strings, char_weights, position_weights))
    return cases
