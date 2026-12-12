import random

SPEC = '''
binary_trie_closest_neighbor_kth(trie, query, k)

A binary trie is a nested dictionary. Each node is a dictionary. For a node, the key '0' and/or '1' maps to the child node for that bit, and the key 'end' is present with value True exactly when a binary string ends at that node. The root is the start node. All strings represented by the trie have the same length n = len(query).

query is a string of length n over the alphabet {'0', '1'}. k is a positive integer.

Return the kth nearest string represented by the trie to query, where distance is Hamming distance. If several strings have the same distance, choose the lexicographically smallest string, with '0' < '1'. If k is larger than the number of strings represented by the trie, return None.

Input size limits: 1 <= n <= 24; the trie represents at most 5000 strings; k is a positive integer. The largest cases have n = 24, about 4000 represented strings, and k up to 4000. A correct solution must handle the largest cases in about a second.

Worked example: the trie built from ['00', '01', '10', '11'], query='00', k=2 returns '01'; k=3 returns '10'.
'''

ENTRY = "binary_trie_closest_neighbor_kth"

def brute(trie, query, k):
    n = len(query)

    def in_trie(s):
        node = trie
        for ch in s:
            if not isinstance(node, dict):
                return False
            node = node.get(ch)
            if node is None:
                return False
        return isinstance(node, dict) and node.get('end') is True

    candidates = []
    for mask in range(1 << n):
        s = format(mask, '0{}b'.format(n))
        if in_trie(s):
            d = 0
            for a, b in zip(s, query):
                if a != b:
                    d += 1
            candidates.append((d, s))

    candidates.sort(key=lambda item: (item[0], item[1]))
    if k < 1 or k > len(candidates):
        return None
    return candidates[k - 1][1]

def gen_small(rng):
    def build(strings):
        root = {}
        for s in strings:
            node = root
            for ch in s:
                node = node.setdefault(ch, {})
            node['end'] = True
        return root

    return [
        (build([]), '0', 1),
        (build(['0']), '0', 1),
        (build(['1']), '0', 1),
        (build(['00', '01']), '00', 1),
        (build(['00', '01']), '00', 2),
        (build(['00', '01']), '00', 3),
        (build(['00', '11']), '00', 1),
        (build(['00', '11']), '00', 2),
        (build(['00', '01', '10', '11']), '00', 1),
        (build(['00', '01', '10', '11']), '00', 2),
        (build(['00', '01', '10', '11']), '00', 3),
        (build(['00', '01', '10', '11']), '00', 4),
        (build(['01', '10']), '00', 1),
        (build(['01', '10']), '00', 2),
        (build(['01', '10']), '00', 3),
        (build(['001', '010', '100']), '001', 1),
        (build(['001', '010', '100']), '001', 2),
        (build(['001', '010', '100']), '001', 3),
        (build(['000', '111']), '000', 1),
        (build(['000', '111']), '000', 2),
        (build(['000', '001', '010', '011']), '000', 2),
        (build(['000', '001', '010', '011']), '000', 3),
        (build(['000', '001', '010', '011']), '000', 4),
        (build(['000', '001', '010', '011']), '000', 5),
        (build(['000', '001', '100']), '000', 2),
        (build(['000', '001', '100']), '000', 3),
        (build(['0000', '0001', '0010', '0100']), '0000', 2),
        (build(['0000', '0001', '0010', '0100']), '0000', 3),
        (build(['0000', '0001', '0010', '0100']), '0000', 4),
        (build(['0000', '0001', '0010', '0100']), '0000', 5),
        (build(['1111', '1100']), '1111', 2),
        (build(['1111', '1100']), '0000', 1),
        (build(['1111', '1100']), '0000', 2),
        (build(['1010', '0101']), '0000', 1),
        (build(['1010', '0101']), '0000', 2),
        (build(['0011', '1100']), '0000', 1),
        (build(['0011', '1100']), '0000', 2),
        (build(['0000', '1111']), '0101', 1),
        (build(['0000', '1111']), '0101', 2),
        (build(['0010', '0100']), '0000', 1),
        (build(['0010', '0100']), '0000', 2),
    ]

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 24
        strings = set()
        while len(strings) < 4000:
            s = ''.join(rng.choice('01') for _ in range(n))
            strings.add(s)
        strings = list(strings)

        root = {}
        for s in strings:
            node = root
            for ch in s:
                node = node.setdefault(ch, {})
            node['end'] = True

        query = ''.join(rng.choice('01') for _ in range(n))
        k = rng.randint(1, len(strings))
        cases.append((root, query, k))
    return cases
