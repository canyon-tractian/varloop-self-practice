import random
import itertools

SPEC = '''
alien_digit_order_kth_string(alphabet, order, weights, length, target_weight, forbidden, k)

Return the kth string, in alien lexicographic order, that has length `length`, uses only symbols from `alphabet`, has total digit weight equal to `target_weight`, and contains none of the strings in `forbidden` as a contiguous substring.

Rules:
- `order` is a permutation of `alphabet`; earlier symbols are smaller in alien lexicographic order.
- Strings are compared by their alien symbol indices.
- `weights` maps each symbol to a nonnegative integer digit weight.
- A candidate is valid iff sum(weights[ch] for ch in candidate) == target_weight and no forbidden string occurs as a contiguous substring.
- `k` is 1-based. Return None if k < 1 or fewer than k valid strings exist.
- Limits: alphabet size at most 10, length at most 80, target_weight at most 10000, forbidden at most 20 blocks of length at most 4, and k at most 10^18. A correct solution must handle the largest sizes in about a second.

Worked example:
alien_digit_order_kth_string(['a', 'b', 'c'], ['a', 'b', 'c'], {'a': 1, 'b': 2, 'c': 3}, 2, 3, ['ab'], 1)
returns 'ba'.
'''

ENTRY = "alien_digit_order_kth_string"

def brute(alphabet, order, weights, length, target_weight, forbidden, k):
    if not isinstance(k, int) or isinstance(k, bool) or k < 1:
        return None
    index = {symbol: i for i, symbol in enumerate(order)}
    strings = [''.join(t) for t in itertools.product(alphabet, repeat=length)]
    strings.sort(key=lambda s: tuple(index[ch] for ch in s))
    count = 0
    for s in strings:
        if sum(weights[ch] for ch in s) != target_weight:
            continue
        if any(block in s for block in forbidden):
            continue
        count += 1
        if count == k:
            return s
    return None

def gen_small(rng):
    small = [
        (['a'], ['a'], {'a': 0}, 0, 0, [], 1),
        (['a'], ['a'], {'a': 5}, 1, 5, [], 1),
        (['a'], ['a'], {'a': 5}, 1, 5, [], 2),
        (['a', 'b'], ['a', 'b'], {'a': 1, 'b': 2}, 2, 3, [], 1),
        (['a', 'b'], ['a', 'b'], {'a': 1, 'b': 2}, 2, 3, [], 2),
        (['a', 'b'], ['a', 'b'], {'a': 1, 'b': 2}, 2, 3, ['ab'], 1),
        (['a', 'b'], ['a', 'b'], {'a': 1, 'b': 2}, 2, 3, ['ab'], 2),
        (['a', 'b'], ['b', 'a'], {'a': 1, 'b': 2}, 2, 3, [], 1),
        (['a', 'b', 'c'], ['c', 'b', 'a'], {'a': 1, 'b': 2, 'c': 3}, 2, 4, [], 1),
        (['a', 'b'], ['a', 'b'], {'a': 10, 'b': 1}, 2, 11, [], 1),
        (['a', 'b'], ['a', 'b'], {'a': 10, 'b': 1}, 2, 2, [], 1),
        (['a', 'b'], ['a', 'b'], {'a': 1, 'b': 2}, 3, 3, [], 1),
        (['a', 'b'], ['a', 'b'], {'a': 1, 'b': 2}, 3, 6, [], 1),
        (['a', 'b'], ['a', 'b'], {'a': 1, 'b': 2}, 3, 4, ['aa'], 1),
        (['a', 'b'], ['a', 'b'], {'a': 1, 'b': 2}, 3, 4, ['aa', 'bb'], 1),
        (['a', 'b'], ['a', 'b'], {'a': 1, 'b': 2}, 3, 5, ['aa'], 1),
        (['a', 'b', 'c'], ['a', 'b', 'c'], {'a': 1, 'b': 2, 'c': 3}, 2, 5, ['bc'], 1),
        (['a', 'b', 'c'], ['a', 'b', 'c'], {'a': 1, 'b': 2, 'c': 3}, 2, 5, ['bc', 'cb'], 1),
        (['a', 'b'], ['a', 'b'], {'a': 1, 'b': 2}, 4, 4, [], 1),
        (['a', 'b'], ['a', 'b'], {'a': 1, 'b': 2}, 4, 8, [], 1),
        (['a', 'b'], ['a', 'b'], {'a': 1, 'b': 2}, 3, 4, ['ab', 'ba'], 1),
        (['a', 'b'], ['a', 'b'], {'a': 1, 'b': 2}, 2, 3, ['a'], 1),
        (['a', 'b'], ['a', 'b'], {'a': 1, 'b': 2}, 2, 3, ['aa'], 1),
        (['a', 'b'], ['a', 'b'], {'a': 1, 'b': 2}, 2, 3, ['bb'], 1),
        (['a', 'b', 'c'], ['a', 'b', 'c'], {'a': 1, 'b': 2, 'c': 3}, 2, 6, [], 1),
    ]
    for _ in range(10):
        alpha = ['a', 'b'] if rng.random() < 0.7 else ['a', 'b', 'c']
        order = list(alpha)
        if rng.random() < 0.3:
            rng.shuffle(order)
        weights = {s: rng.randint(1, 3) for s in alpha}
        length = rng.randint(0, 3)
        max_weight = length * max(weights.values())
        target = rng.randint(0, max_weight)
        forbidden = []
        for _ in range(rng.randint(0, 2)):
            block = ''.join(rng.choice(alpha) for _ in range(rng.randint(1, 2)))
            forbidden.append(block)
        k = rng.randint(1, 5)
        small.append((alpha, order, weights, length, target, forbidden, k))
    return small

def gen_large(rng):
    alpha = list('abcdefghij')
    weights = {s: i + 1 for i, s in enumerate(alpha)}
    alpha9 = list('abcdefghi')
    weights9 = {s: i + 1 for i, s in enumerate(alpha9)}
    return [
        (alpha, list(alpha), weights, 60, 330, ['abc', 'def', 'ghi'], 123456),
        (alpha, list(reversed(alpha)), weights, 50, 275, ['abc', 'bcd'], 999983),
        (alpha9, list(alpha9), weights9, 70, 315, ['abc', 'def', 'ghi'], 777777),
    ]
