import itertools

SPEC = '''
alien_word_order_witness_gap(received, canonical)

Build a directed graph on the tokens that appear in either list. For every consecutive pair (u, v) in `received`, add edge u -> v. For every consecutive pair (u, v) in `canonical`, add edge u -> v. An edit deletes one token from `received`, removing that token and any received edges incident to it. The witness gap is the minimum number of edits needed so that the resulting graph is acyclic. Return that integer.

Rules:
- Tokens are nonempty strings of length at most 12.
- Each token appears at most once in `received` and at most once in `canonical`.
- Every token in `received` also appears in `canonical`.
- `canonical` may contain extra tokens not present in `received`.
- 0 <= len(received) <= len(canonical) <= 180.
- The largest inputs have len(canonical) = len(received) = 180 and must be handled in about a second.
- If `received` is empty, return 0.

Worked example:
received = ["b", "a", "c"]
canonical = ["a", "b", "c"]
Received edges: b -> a, a -> c. Canonical edges: a -> b, b -> c.
With no edits, b -> a and a -> b form a cycle. Deleting "b" from received leaves ["a", "c"], whose edges are a -> c, a -> b, b -> c, which is acyclic. Return 1.
'''

ENTRY = "alien_word_order_witness_gap"


def brute(received, canonical):
    nodes = set(canonical) | set(received)
    canon_edges = list(zip(canonical, canonical[1:]))
    n = len(received)

    for k in range(n + 1):
        for idxs in itertools.combinations(range(n), k):
            keep = [tok for i, tok in enumerate(received) if i not in idxs]
            adj = {tok: [] for tok in nodes}
            indeg = {tok: 0 for tok in nodes}

            for u, v in list(zip(keep, keep[1:])) + canon_edges:
                adj[u].append(v)
                indeg[v] += 1

            queue = [tok for tok in nodes if indeg[tok] == 0]
            seen = 0
            head = 0
            while head < len(queue):
                u = queue[head]
                head += 1
                seen += 1
                for v in adj[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        queue.append(v)

            if seen == len(nodes):
                return k

    return n


def gen_small(rng):
    cases = [
        ([], []),
        ([], ["a"]),
        (["a"], ["a"]),
        (["a"], ["a", "b"]),
        (["b"], ["a", "b"]),
        (["a", "b"], ["a", "b"]),
        (["b", "a"], ["a", "b"]),
        (["c", "b", "a"], ["a", "b", "c"]),
        (["a", "c", "b"], ["a", "b", "c"]),
        (["b", "c", "a"], ["a", "b", "c"]),
        (["a", "b", "c", "d"], ["a", "b", "c", "d"]),
        (["d", "c", "b", "a"], ["a", "b", "c", "d"]),
        (["a", "c"], ["a", "b", "c"]),
        (["c", "a"], ["a", "b", "c"]),
        (["b", "a", "c"], ["a", "b", "c"]),
        (["b", "a", "c", "d"], ["a", "b", "c", "d"]),
        (["a", "b", "d", "c"], ["a", "b", "c", "d"]),
        (["d", "a", "b", "c"], ["a", "b", "c", "d"]),
        (["a", "d", "c", "b"], ["a", "b", "c", "d"]),
        (["b", "d", "a", "c"], ["a", "b", "c", "d"]),
        (["c", "a", "b"], ["a", "b", "c"]),
        (["b", "c", "a", "d"], ["a", "b", "c", "d"]),
        (["a", "b", "c", "d", "e"], ["a", "b", "c", "d", "e"]),
        (["e", "d", "c", "b", "a"], ["a", "b", "c", "d", "e"]),
        (["b", "d", "a", "c", "e"], ["a", "b", "c", "d", "e"]),
    ]

    for _ in range(12):
        m = rng.randint(1, 5)
        toks = ["t%d" % i for i in range(m)]
        canon = toks[:]
        rng.shuffle(canon)
        subset = [tok for tok in canon if rng.random() < 0.75]
        if not subset:
            subset = [canon[0]]
        rec = subset[:]
        rng.shuffle(rec)
        cases.append((rec, canon))

    return cases


def gen_large(rng):
    cases = []
    n = 180
    canon = ["tok%03d" % i for i in range(n)]

    rec0 = canon[:]
    cases.append((rec0, canon))

    rec1 = list(reversed(canon))
    cases.append((rec1, canon))

    rec2 = canon[:]
    rng.shuffle(rec2)
    cases.append((rec2, canon))

    return cases
