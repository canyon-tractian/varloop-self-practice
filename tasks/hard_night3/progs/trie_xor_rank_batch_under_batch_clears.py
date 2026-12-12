import random

SPEC = '''
trie_xor_rank_batch_under_batch_clears(words, clears, queries)

Build a binary trie from `words`. Each word is a nonempty string of '0' and '1'.
Nodes are nonempty prefixes of the words. A node at depth d has popcount equal to
the number of '1' characters along its path. The empty prefix is not a node.

`clears` is a list of binary strings. A clear string c removes every node whose
path equals c or has c as a prefix. Nodes not removed by any clear are surviving.

`queries` is a list of integers t. For each t, return the number of surviving
nodes whose popcount is <= t. If t is negative, the answer is 0. If t is larger
than the maximum possible popcount, the answer is the number of surviving nodes.

Return a list of integers, one answer per query, in the same order as `queries`.

Limits: len(words) <= 20000; each word length <= 30; sum of word lengths <= 600000;
len(clears) <= 5000; each clear length <= 30; len(queries) <= 5000; t is an integer.
A correct solution must handle the largest inputs in about a second.

Worked example:
words = ['01', '011']
clears = ['01']
queries = [0, 1, 2]
Nodes: '0' popcount 0, '01' popcount 1, '011' popcount 2.
Clearing '01' removes '01' and '011'. Only '0' survives.
Return [1, 1, 1].
'''

ENTRY = "trie_xor_rank_batch_under_batch_clears"


def brute(words, clears, queries):
    nodes = {}
    for w in words:
        path = []
        pc = 0
        for ch in w:
            b = 1 if ch == '1' else 0
            path.append(b)
            pc += b
            key = tuple(path)
            if key not in nodes:
                nodes[key] = pc

    clear_keys = [tuple(1 if ch == '1' else 0 for ch in c) for c in clears]

    survivors = []
    for p, pc in nodes.items():
        removed = False
        for c in clear_keys:
            if len(c) <= len(p) and p[:len(c)] == c:
                removed = True
                break
        if not removed:
            survivors.append(pc)

    answers = []
    for t in queries:
        answers.append(sum(1 for pc in survivors if pc <= t))
    return answers


def gen_small(rng):
    cases = [
        ([], [], [0, 5]),
        (['0'], [], [0, 1]),
        (['1'], [], [0, 1]),
        (['01', '10'], [], [0, 1, 2]),
        (['00', '01', '10', '11'], [], [0, 1, 2]),
        (['01', '011'], ['01'], [0, 1, 2]),
        (['01'], ['01'], [0, 1]),
        (['01'], [''], [0, 1]),
        (['01'], ['1'], [0, 1]),
        (['0'], [], [-1, 0]),
        (['0'], [], [100]),
        (['00', '01', '10'], [], [1]),
        (['1'], [], [0, 1]),
        (['111'], [], [0, 3]),
        (['001', '011'], ['01'], [0, 1, 2]),
        (['0', '01'], ['0'], [0, 1]),
        (['01', '01'], [], [1]),
        (['000', '001'], ['00'], [0, 1]),
        (['1'], [], [0]),
        (['1'], [], [2]),
        (['010', '011'], ['01'], [0, 1, 2]),
        (['0', '00', '000'], ['00'], [0, 1]),
    ]
    for _ in range(12):
        n_words = rng.randint(1, 5)
        words = [''.join(rng.choice('01') for _ in range(rng.randint(1, 3))) for _ in range(n_words)]
        clears = [''.join(rng.choice('01') for _ in range(rng.randint(0, 2))) for _ in range(rng.randint(0, 3))]
        queries = [rng.randint(-1, 3) for _ in range(rng.randint(1, 4))]
        cases.append((words, clears, queries))
    return cases


def gen_large(rng):
    def rand_bits(n):
        return ''.join(rng.choice('01') for _ in range(n))

    def make_case():
        words = [rand_bits(30) for _ in range(20000)]
        clears = [rand_bits(rng.randint(0, 30)) for _ in range(5000)]
        queries = [rng.randint(-1, 31) for _ in range(5000)]
        return (words, clears, queries)

    return [make_case(), make_case(), make_case()]
