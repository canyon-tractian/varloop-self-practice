import random

SPEC = '''
Task: choose a bracket/assignment maximizing wins while avoiding forbidden matchups and transitive constraints.

Function signature:
    tournament_bracket_max_wins_with_forbidden_matchups(n, forbidden_pairs, transitive)

Arguments:
    n: number of players, labeled 0 through n-1.
    forbidden_pairs: list of unordered pairs (i, j), i != j, that cannot be matched.
    transitive: list of triples (i, j, k). A triple means: if (i, j) and (j, k) are forbidden, then (i, k) is also forbidden. The effective forbidden relation is the transitive closure of forbidden_pairs under these triples.

Return value:
    An integer: the maximum number of disjoint matches that can be scheduled, where no matched pair is in the effective forbidden relation.

Rules:
    - Each player may be in at most one match.
    - A match between i and j is allowed iff (i, j) is not in the transitive closure of forbidden_pairs under transitive.
    - The output is the maximum possible number of matches.
    - Input size limits: 0 <= n <= 200; forbidden_pairs and transitive are valid lists. The solution must handle the largest sizes in about a second.

Worked example:
    tournament_bracket_max_wins_with_forbidden_matchups(4, [(0, 1)], [])
    returns 2
    Explanation: pair (0, 2) and (1, 3); the forbidden pair (0, 1) is never used.
'''

ENTRY = "tournament_bracket_max_wins_with_forbidden_matchups"


def _norm_pair(a, b):
    return (a, b) if a < b else (b, a)


def brute(n, forbidden_pairs, transitive):
    forbidden = set()
    for pair in forbidden_pairs:
        i, j = pair
        forbidden.add(_norm_pair(i, j))

    triples = [tuple(t) for t in transitive]
    changed = True
    while changed:
        changed = False
        for i, j, k in triples:
            if _norm_pair(i, j) in forbidden and _norm_pair(j, k) in forbidden:
                p = _norm_pair(i, k)
                if p not in forbidden:
                    forbidden.add(p)
                    changed = True

    adj = [set() for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if _norm_pair(i, j) not in forbidden:
                adj[i].add(j)
                adj[j].add(i)

    best = 0
    used = [False] * n

    def rec(count):
        nonlocal best
        if count > best:
            best = count
        v = -1
        for i in range(n):
            if not used[i]:
                v = i
                break
        if v == -1:
            return

        used[v] = True
        rec(count)
        used[v] = False

        for u in adj[v]:
            if not used[u]:
                used[v] = True
                used[u] = True
                rec(count + 1)
                used[v] = False
                used[u] = False

    rec(0)
    return best


def gen_small(rng):
    cases = [
        (0, [], []),
        (1, [], []),
        (2, [], []),
        (2, [(0, 1)], []),
        (3, [], []),
        (3, [(0, 1), (1, 2), (0, 2)], []),
        (4, [(0, 1)], []),
        (4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], []),
        (5, [], []),
        (5, [(0, 1), (2, 3), (4, 0)], []),
        (5, [], [(0, 1, 2)]),
        (5, [(0, 1), (1, 2)], [(0, 1, 2)]),
        (6, [], []),
        (6, [(0, 1), (2, 3), (4, 5)], []),
        (6, [(0, 1), (1, 2), (2, 0)], [(0, 1, 2)]),
    ]

    while len(cases) < 30:
        n = rng.randint(0, 5)
        all_pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        forbidden = [p for p in all_pairs if rng.random() < 0.35]
        triples = []
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    if i != j and j != k and i != k and rng.random() < 0.05:
                        triples.append((i, j, k))
        cases.append((n, forbidden, triples))

    return cases


def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 200
        all_pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        forbidden = [all_pairs[idx] for idx in rng.sample(range(len(all_pairs)), 250)]
        cases.append((n, forbidden, []))
    return cases
