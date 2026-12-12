import random

SPEC = '''
prefix_most_common_exceeds_threshold_count(sequence, thresholds)

Given a sequence of symbols and a stream of thresholds, return, for each threshold, the number of prefixes whose most frequent symbol appears at least that many times.

Definitions:
- sequence is a list of strings, length n.
- A prefix is a nonempty prefix of sequence, i.e. sequence[:i] for i = 1, 2, ..., n.
- For a prefix, find the symbol with the greatest frequency in that prefix. Let c_i be that greatest frequency.
- For a threshold t, count how many prefixes have c_i >= t.
- thresholds is a list of positive integers, length m. A threshold may be larger than n; then the answer for it is 0.
- Return a list of m integers, in the same order as thresholds.

Input size limits:
- n <= 150000.
- m <= 2000.
- The number of distinct symbols in sequence is at most 200.
- Thresholds are integers >= 1.
- A solution must handle the largest sizes in about a second.

Worked example:
sequence = ["b", "a", "b", "c", "a", "b"]
thresholds = [1, 2, 3]
The prefix maximum frequencies are [1, 1, 2, 2, 2, 3].
Thus the answers are: threshold 1 -> 6 prefixes, threshold 2 -> 4 prefixes, threshold 3 -> 1 prefix.
Return [6, 4, 1].
'''

ENTRY = "prefix_most_common_exceeds_threshold_count"

def brute(sequence, thresholds):
    prefix_max_freqs = []
    for i in range(1, len(sequence) + 1):
        counts = {}
        for symbol in sequence[:i]:
            counts[symbol] = counts.get(symbol, 0) + 1
        prefix_max_freqs.append(max(counts.values()))
    return [sum(1 for c in prefix_max_freqs if c >= t) for t in thresholds]

def gen_small(rng):
    cases = [
        ([], []),
        ([], [1, 2]),
        (['a'], [1]),
        (['a'], [2]),
        (['a', 'a'], [1, 2, 3]),
        (['a', 'b'], [1, 2]),
        (['a', 'b', 'a'], [1, 2, 3]),
        (['a', 'b', 'c', 'a', 'b'], [1, 2, 3]),
        (['a', 'a', 'b', 'b', 'c', 'c'], [1, 2, 3]),
        (['x', 'y', 'x', 'y', 'x', 'y'], [1, 2, 3, 4]),
        (['a', 'b', 'a', 'b', 'a'], [1, 2, 3]),
        (['a', 'a', 'a', 'b', 'b'], [1, 2, 3, 4]),
        (['a', 'b', 'c', 'd', 'e'], [1, 2]),
        (['a', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i'], [1, 2, 3]),
        (['a', 'b', 'a', 'c', 'b', 'a', 'd', 'c'], [1, 2, 3]),
        (['a', 'a', 'a', 'a'], [1, 2, 3, 4, 5]),
        (['a', 'b', 'a', 'b', 'a', 'b', 'a'], [1, 2, 3, 4]),
        (['a', 'a', 'b', 'a', 'b', 'a'], [1, 2, 3, 4]),
    ]
    for _ in range(12):
        n = rng.randint(0, 8)
        sequence = [rng.choice(['a', 'b', 'c']) for _ in range(n)]
        m = rng.randint(0, 4)
        thresholds = [rng.randint(1, n + 1) for _ in range(m)]
        cases.append((sequence, thresholds))
    return cases

def gen_large(rng):
    cases = []
    n = 150000
    for alphabet_size in (120, 200, 50):
        alphabet = ['s%03d' % i for i in range(alphabet_size)]
        sequence = [rng.choice(alphabet) for _ in range(n)]
        thresholds = [1, 2, 3, 10, 50, 100, 500, 1000, 1500, 2000, 2500, n + 1]
        thresholds += [rng.randint(1, 2500) for _ in range(2000 - len(thresholds))]
        cases.append((sequence, thresholds))
    return cases
