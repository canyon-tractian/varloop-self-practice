import random

SPEC = '''
binary_trie_rank_batch_with_cuts(keys, operations, queries)

You are given:
- keys: a list of distinct binary strings, all of the same length L.
- operations: a list of operations, each a tuple ("toggle", prefix), where prefix is a nonempty binary string of length at most L.
- queries: a list of binary strings of length L.

An operation ("toggle", prefix) toggles the presence of every key whose first len(prefix) bits equal prefix. A key is present iff the number of operations whose prefix matches it is even; otherwise it is absent.

Return a list of integers, one per query, in the same order as queries. For a query q:
- if q is not in keys, or q is absent, return 0;
- otherwise return q's 1-based rank among the present keys, sorted in lexicographic binary order.

Input limits: 1 <= L <= 24; |keys|, |operations|, and |queries| are at most 10000. All keys are distinct and have length L. The solution must handle the largest sizes in about a second.

Worked example:
keys = ["00", "01", "10", "11"]
operations = [("toggle", "0")]
queries = ["00", "01", "10", "11"]

The keys "00" and "01" are toggled absent by prefix "0". The present keys are ["10", "11"]. Thus the returned list is [0, 0, 1, 2].
'''

ENTRY = "binary_trie_rank_batch_with_cuts"

def brute(keys, operations, queries):
    present = []
    for key in keys:
        parity = 0
        for op in operations:
            kind, prefix = op
            if kind == "toggle" and key.startswith(prefix):
                parity ^= 1
        if parity == 0:
            present.append(key)
    present.sort()
    rank = {key: i + 1 for i, key in enumerate(present)}
    return [rank.get(q, 0) for q in queries]

def gen_small(rng):
    tuples = [
        ([], [], []),
        (["0"], [], ["0"]),
        (["0", "1"], [], ["0", "1", "0"]),
        (["00", "01", "10", "11"], [("toggle", "0")], ["00", "01", "10", "11"]),
        (["00", "01", "10", "11"], [("toggle", "00")], ["00", "01", "10", "11"]),
        (["00", "01", "10", "11"], [("toggle", "0"), ("toggle", "00")], ["00", "01", "10", "11"]),
        (["000", "001", "010", "011", "100", "101", "110", "111"], [("toggle", "0"), ("toggle", "00"), ("000")], ["000", "001", "010", "011", "100", "101", "110", "111"]),
        (["0", "1"], [("toggle", "0"), ("toggle", "1")], ["0", "1"]),
        (["00", "01"], [("toggle", "0"), ("toggle", "00"), ("01")], ["00", "01", "10"]),
        (["10", "11"], [("toggle", "1")], ["10", "11", "00"]),
        (["00"], [("toggle", "00")], ["00"]),
        (["00"], [("toggle", "0"), ("toggle", "00")], ["00"]),
    ]
    while len(tuples) < 30:
        L = rng.choice([1, 2, 3, 4])
        n_keys = rng.randint(0, 6)
        keys = []
        seen = set()
        while len(keys) < n_keys:
            s = format(rng.getrandbits(L), "0{}b".format(L))
            if s not in seen:
                seen.add(s)
                keys.append(s)
        ops = []
        for _ in range(rng.randint(0, 5)):
            plen = rng.randint(1, L)
            prefix = format(rng.getrandbits(plen), "0{}b".format(plen))
            ops.append(("toggle", prefix))
        queries = []
        for _ in range(rng.randint(0, 6)):
            if keys and rng.random() < 0.5:
                queries.append(rng.choice(keys))
            else:
                queries.append(format(rng.getrandbits(L), "0{}b".format(L)))
        tuples.append((keys, ops, queries))
    return tuples

def gen_large(rng):
    L = 24
    count = 10000

    def make_tuple():
        keys = []
        seen = set()
        while len(keys) < count:
            s = format(rng.getrandbits(L), "0{}b".format(L))
            if s not in seen:
                seen.add(s)
                keys.append(s)
        ops = []
        for _ in range(count):
            plen = rng.randint(1, L)
            prefix = format(rng.getrandbits(plen), "0{}b".format(plen))
            ops.append(("toggle", prefix))
        queries = []
        for _ in range(count):
            if rng.random() < 0.5:
                queries.append(rng.choice(keys))
            else:
                queries.append(format(rng.getrandbits(L), "0{}b".format(L)))
        return keys, ops, queries

    return [make_tuple(), make_tuple(), make_tuple()]
