SPEC = '''
binary_trie_kth_successor_under_xor_budget(words, query, k, budget)

You are given a binary trie represented by the list `words`. Every string in `words` has the same length `L` as `query`, and every string consists only of '0' and '1'.

For two equal-length binary strings, lexicographic order is the same as unsigned numeric order when the strings are read as binary integers. The xor budget between `s` and `query` is the integer XOR `int(s, 2) ^ int(query, 2)`.

A successor of `query` is a string `s` from `words` such that `s` is lexicographically greater than `query` and `int(s, 2) ^ int(query, 2) <= budget`.

Return the kth successor in lexicographic order, or `None` if fewer than `k` successors exist.

Limits: `1 <= L <= 64`, `0 <= len(words) <= 100000`, `1 <= k <= 1000`, and `0 <= budget <= 2**L - 1`. The solution must handle the largest sizes in about a second.

Worked example:
words = ['001', '010', '011', '100']
query = '000'
k = 2
budget = 7
returns '010'
'''

ENTRY = "binary_trie_kth_successor_under_xor_budget"

def brute(words, query, k, budget):
    if k <= 0:
        return None
    L = len(query)
    word_set = set(words)
    q = int(query, 2)
    count = 0
    for x in range(1 << L):
        s = format(x, '0{}b'.format(L))
        if s in word_set and x > q and ((x ^ q) <= budget):
            count += 1
            if count == k:
                return s
    return None

def gen_small(rng):
    return [
        ([], '0', 1, 0),
        (['1'], '0', 1, 1),
        (['1'], '1', 1, 0),
        (['01', '10'], '00', 1, 3),
        (['01', '10'], '00', 2, 3),
        (['01', '10'], '00', 3, 3),
        (['11'], '00', 1, 2),
        (['11'], '00', 1, 3),
        (['01', '11'], '00', 1, 1),
        (['01', '11'], '00', 2, 1),
        (['10', '11'], '01', 1, 3),
        (['10', '11'], '01', 2, 3),
        (['10', '11'], '01', 2, 1),
        (['001', '010', '011', '100'], '000', 2, 7),
        (['001', '010', '011', '100'], '000', 4, 7),
        (['001', '010', '011', '100'], '000', 5, 7),
        (['101'], '100', 1, 1),
        (['101'], '100', 1, 0),
        (['111'], '110', 1, 1),
        (['110'], '111', 1, 7),
        (['000'], '000', 1, 0),
        (['000', '001'], '000', 1, 0),
        (['000', '001'], '000', 1, 1),
        (['010', '011'], '001', 1, 2),
        (['010', '011'], '001', 1, 3),
        (['110', '111'], '101', 1, 2),
        (['110', '111'], '101', 1, 3),
        (['001', '010', '011', '100', '101', '110', '111'], '000', 7, 7),
        (['001', '010', '011', '100', '101', '110', '111'], '000', 8, 7),
        (['1111'], '0000', 1, 15),
        (['1111'], '0000', 1, 14),
    ]

def gen_large(rng):
    L = 64
    tuples = []
    for _ in range(3):
        words = [''.join(rng.choice('01') for _ in range(L)) for _ in range(100000)]
        query = ''.join(rng.choice('01') for _ in range(L))
        k = 3
        budget = (1 << L) - 1
        tuples.append((words, query, k, budget))
    return tuples
