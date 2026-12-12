import bisect

SPEC = '''
online_trie_insert_delete_rank_query(operations)

operations is a list of operation tuples:
  ('insert', word)  -- add word as an accepted leaf if absent, otherwise no-op
  ('delete', word)  -- remove word if present, otherwise no-op
  ('query', word)   -- ask about word

word is a binary string of length 0 through 24, using '0' and '1'.

Lexicographic order on binary strings is the usual string order: '0' < '1', and if one string is a prefix of another, the shorter string is smaller.

For an accepted word w, return a tuple (rank, size):
  rank = 1 + number of accepted words v with v < w
  size = number of accepted words v such that v has prefix w, including w itself

For a word w that is not accepted, return None.

The function returns a list containing one result for each query operation, in the order those query operations appear. Insert and delete operations produce no output.

Limits: at most 30000 operations total; word length at most 24; at most 10000 accepted leaves at any time; at most 20000 query operations. The largest allowed inputs must be handled in about one second.

Worked example:
operations = [('insert', '0'), ('insert', '01'), ('insert', '1'),
              ('query', '0'), ('query', '01'), ('query', '1'), ('query', '00')]
Accepted leaves are {'0', '01', '1'}. Lexicographic order is '0' < '01' < '1'.
Return: [(1, 2), (2, 1), (3, 1), None]
'''

ENTRY = "online_trie_insert_delete_rank_query"

def brute(operations):
    accepted = set()
    results = []
    for op in operations:
        kind = op[0]
        word = op[1]
        if kind == 'insert':
            accepted.add(word)
        elif kind == 'delete':
            accepted.discard(word)
        elif kind == 'query':
            if word not in accepted:
                results.append(None)
            else:
                ordered = sorted(accepted)
                rank = bisect.bisect_left(ordered, word) + 1
                size = sum(1 for v in accepted if v.startswith(word))
                results.append((rank, size))
    return results

def gen_small(rng):
    cases = [
        [],
        [('query', '0')],
        [('insert', ''), ('query', '')],
        [('insert', ''), ('insert', '0'), ('query', ''), ('query', '0')],
        [('insert', '0'), ('insert', '01'), ('insert', '1'),
         ('query', '0'), ('query', '01'), ('query', '1'), ('query', '00')],
        [('insert', '0'), ('insert', '0'), ('query', '0')],
        [('delete', '0'), ('query', '0')],
        [('insert', '0'), ('delete', '0'), ('query', '0')],
        [('insert', '0'), ('delete', '0'), ('insert', '0'), ('query', '0')],
        [('insert', '111'), ('query', '111')],
        [('insert', '1'), ('insert', '10'), ('query', '1'), ('query', '10')],
        [('insert', '00'), ('insert', '01'), ('query', '00'), ('query', '01')],
        [('insert', '0'), ('insert', '01'), ('delete', '0'), ('query', '01')],
        [('insert', '0'), ('insert', '1'), ('delete', '0'), ('query', '1')],
        [('insert', ''), ('delete', ''), ('query', '')],
        [('insert', '00'), ('insert', '11'), ('query', '00'), ('query', '11')],
        [('insert', '01'), ('query', '0')],
    ]
    for _ in range(9):
        ops = []
        for _ in range(rng.randint(0, 10)):
            r = rng.random()
            word = ''.join(rng.choice('01') for _ in range(rng.randint(0, 3)))
            if r < 0.45:
                ops.append(('insert', word))
            elif r < 0.70:
                ops.append(('delete', word))
            else:
                ops.append(('query', word))
        cases.append(ops)
    return [(ops,) for ops in cases]

def gen_large(rng):
    cases = []
    for _ in range(3):
        words = set()
        while len(words) < 10000:
            words.add(format(rng.getrandbits(24), '024b'))
        words = list(words)
        query_words = list(words) + [format(rng.getrandbits(24), '024b') for _ in range(10000)]
        ops = [('insert', w) for w in words] + [('query', w) for w in query_words]
        cases.append(ops)
    return [(ops,) for ops in cases]
