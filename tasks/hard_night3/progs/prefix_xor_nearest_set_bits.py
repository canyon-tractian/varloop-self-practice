SPEC = '''
prefix_xor_nearest_set_bits(trie, queries, budget)

trie is a binary trie represented as a nested dict. A node has keys '0' and '1' for children and, optionally, key 'end' with value True. A path from the root to a node with end=True is a suffix string. All suffixes have length at least the length of every query.

queries is a list of binary strings. For each query q, consider the first len(q) bits of every suffix and compute their Hamming distance. Return a list of integers, one per query, containing the minimum such Hamming distance if it is <= budget, otherwise -1. If the trie has no suffixes, return [-1] * len(queries). Ties do not matter; only the distance is returned.

Input size limits: up to 4000 suffixes, up to 4000 queries, all strings up to length 48, and budget is 0, 1, or 2. A correct solution must handle the largest inputs in about a second.

Worked example:
trie = {'1': {'0': {'1': {'end': True}}}, '0': {'0': {'0': {'end': True}, '1': {'1': {'end': True}}}}}
queries = ['100', '111']
budget = 1
returns [0, 1]
'''

ENTRY = "prefix_xor_nearest_set_bits"

def brute(trie, queries, budget):
    suffixes = []

    def walk(node, prefix):
        if node.get('end'):
            suffixes.append(prefix)
        for bit in '01':
            child = node.get(bit)
            if child is not None:
                walk(child, prefix + bit)

    walk(trie, '')
    answer = []
    for q in queries:
        best = None
        for s in suffixes:
            d = 0
            for i in range(len(q)):
                if s[i] != q[i]:
                    d += 1
            if best is None or d < best:
                best = d
        if best is None or best > budget:
            answer.append(-1)
        else:
            answer.append(best)
    return answer

def gen_small(rng):
    cases = []
    cases.append(({'0': {}, '1': {}}, [], 0))
    cases.append(({'0': {}, '1': {}}, ['01', ''], 2))
    cases.append(({'0': {'0': {'0': {'end': True}}}, '1': {}}, ['000'], 0))
    cases.append(({'1': {'0': {'1': {'end': True}}}, '0': {}}, ['101'], 0))
    cases.append(({'0': {'0': {'1': {'end': True}}, '1': {'0': {'end': True}}}, '1': {}}, ['000'], 1))
    cases.append(({'0': {'0': {'0': {'end': True}}, '1': {'1': {'end': True}}}, '1': {}}, ['000'], 2))
    cases.append(({'1': {'1': {'1': {'end': True}}}, '0': {}}, ['000'], 2))
    cases.append(({'1': {'1': {'1': {'end': True}}}, '0': {}}, ['000'], 3))
    cases.append(({'1': {'0': {'1': {'end': True}}}, '0': {}}, [''], 0))
    cases.append(({'0': {'0': {'0': {'end': True}}, '1': {'1': {'end': True}}}, '1': {}}, ['000', '111'], 0))
    cases.append(({'0': {'0': {'1': {'end': True}}, '1': {'0': {'end': True}}}, '1': {}}, ['000'], 0))
    cases.append(({'0': {'0': {'1': {'end': True}}, '1': {'0': {'end': True}}}, '1': {}}, ['000'], 1))

    for _ in range(30):
        n_suffixes = rng.randint(1, 4)
        n_queries = rng.randint(1, 3)
        query_lens = [rng.randint(1, 4) for _ in range(n_queries)]
        max_query = max(query_lens)
        suffixes = [
            ''.join(rng.choice('01') for _ in range(rng.randint(max_query, max_query + 1)))
            for _ in range(n_suffixes)
        ]
        queries = [
            ''.join(rng.choice('01') for _ in range(length))
            for length in query_lens
        ]
        budget = rng.randint(0, 2)
        trie = {'0': {}, '1': {}}
        for s in suffixes:
            node = trie
            for ch in s:
                node = node.setdefault(ch, {})
            node['end'] = True
        cases.append((trie, queries, budget))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        length = 48
        suffixes = [
            ''.join(rng.choice('01') for _ in range(length))
            for _ in range(4000)
        ]
        queries = [
            ''.join(rng.choice('01') for _ in range(length))
            for _ in range(4000)
        ]
        trie = {'0': {}, '1': {}}
        for s in suffixes:
            node = trie
            for ch in s:
                node = node.setdefault(ch, {})
            node['end'] = True
        cases.append((trie, queries, 2))
    return cases
