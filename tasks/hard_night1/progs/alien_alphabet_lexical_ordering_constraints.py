SPEC = '''
You are given a set of alien symbols and pairwise lexical-comparison evidence.

Function signature:
alien_alphabet_lexical_ordering_constraints(symbols, comparisons)

Input:
- symbols: a list of unique strings, each length 1..8 over lowercase letters.
- comparisons: a list of triples (a, b, op), where a and b are elements of symbols and op is either "<" or ">".
  - (a, b, "<") means a must come before b in the alien order.
  - (a, b, ">") means a must come after b in the alien order, equivalently b before a.

Return:
- A list of symbols in an alien order consistent with every comparison, or None if the evidence is contradictory.
- Symbols with no evidence between them may appear in any relative order.

Limits:
- 0 <= len(symbols) <= 200.
- 0 <= len(comparisons) <= 600.
- The solution must handle the largest sizes in about a second.

Worked example:
symbols = ["b", "a", "c"]
comparisons = [("a", "b", "<"), ("b", "c", "<")]
returns ["a", "b", "c"]
'''

ENTRY = "alien_alphabet_lexical_ordering_constraints"

def brute(symbols, comparisons):
    import itertools
    for perm in itertools.permutations(symbols):
        pos = {s: idx for idx, s in enumerate(perm)}
        ok = True
        for a, b, op in comparisons:
            if op == "<":
                if not pos[a] < pos[b]:
                    ok = False
                    break
            elif op == ">":
                if not pos[a] > pos[b]:
                    ok = False
                    break
            else:
                ok = False
                break
        if ok:
            return list(perm)
    return None

def gen_small(rng):
    cases = [
        ([], []),
        (["a"], []),
        (["a", "b"], [("a", "b", "<")]),
        (["a", "b"], [("b", "a", "<")]),
        (["a", "b"], [("a", "b", ">")]),
        (["a", "b"], [("a", "b", "<"), ("b", "a", "<")]),
        (["a", "b"], [("a", "b", "<"), ("a", "b", ">")]),
        (["a", "b", "c"], [("a", "b", "<"), ("b", "c", "<")]),
        (["a", "b", "c"], [("c", "b", "<"), ("b", "a", "<")]),
        (["a", "b", "c"], [("a", "b", "<"), ("c", "b", "<")]),
        (["a", "b", "c"], [("a", "b", "<"), ("a", "c", "<"), ("b", "c", "<")]),
        (["a", "b", "c"], [("a", "b", "<"), ("b", "c", "<"), ("c", "a", "<")]),
        (["a", "b", "c"], [("a", "b", "<"), ("c", "b", "<"), ("a", "c", ">")]),
        (["x", "y", "z"], []),
        (["m", "n"], [("m", "n", "<"), ("m", "n", "<")]),
        (["a", "b", "c", "d"], [("a", "b", "<"), ("c", "d", "<"), ("b", "c", "<")]),
        (["a", "b", "c", "d"], [("a", "b", "<"), ("b", "c", "<"), ("c", "d", "<"), ("d", "a", "<")]),
        (["a", "b", "c", "d"], [("a", "d", "<"), ("b", "d", "<"), ("c", "d", "<")]),
        (["a", "b", "c", "d"], [("d", "c", "<"), ("c", "b", "<"), ("b", "a", "<")]),
        (["a", "b", "c", "d"], [("a", "b", "<"), ("c", "d", "<"), ("d", "a", "<"), ("b", "c", "<")]),
        (["a", "b", "c", "d", "e"], [("a", "b", "<"), ("b", "c", "<"), ("c", "d", "<"), ("d", "e", "<")]),
        (["a", "b", "c", "d", "e"], [("a", "c", "<"), ("b", "d", "<"), ("c", "e", "<"), ("d", "e", "<")]),
        (["a", "b", "c", "d", "e"], [("a", "b", "<"), ("b", "a", "<")]),
        (["a", "b", "c", "d", "e"], [("e", "a", "<"), ("a", "b", "<"), ("b", "c", "<"), ("c", "d", "<"), ("d", "e", "<")]),
        (["a", "b", "c", "d", "e"], [("a", "e", "<"), ("b", "e", "<"), ("c", "e", "<"), ("d", "e", "<"), ("e", "a", "<")]),
    ]
    for _ in range(12):
        n = rng.randint(0, 5)
        symbols = [chr(ord("a") + i) for i in range(n)]
        comparisons = []
        for i in range(n):
            for j in range(n):
                if i != j and rng.random() < 0.18:
                    op = "<" if rng.random() < 0.5 else ">"
                    comparisons.append((symbols[i], symbols[j], op))
        cases.append((symbols, comparisons))
    return cases

def gen_large(rng):
    symbols = ["s%03d" % i for i in range(200)]

    pairs1 = []
    seen1 = set()
    while len(pairs1) < 400:
        i = rng.randrange(200)
        j = rng.randrange(200)
        if i == j:
            continue
        if i > j:
            i, j = j, i
        if (i, j) in seen1:
            continue
        seen1.add((i, j))
        pairs1.append((i, j))
    comp1 = [(symbols[i], symbols[j], "<") for i, j in pairs1]

    pairs2 = []
    seen2 = set()
    while len(pairs2) < 600:
        i = rng.randrange(200)
        j = rng.randrange(200)
        if i == j:
            continue
        if i > j:
            i, j = j, i
        if (i, j) in seen2:
            continue
        seen2.add((i, j))
        pairs2.append((i, j))
    comp2 = [(symbols[i], symbols[j], "<") for i, j in pairs2]

    edges3 = [(i, i + 1) for i in range(199)] + [(199, 0)]
    seen3 = set(edges3)
    while len(edges3) < 300:
        i = rng.randrange(200)
        j = rng.randrange(200)
        if i == j:
            continue
        if i > j:
            i, j = j, i
        if (i, j) in seen3:
            continue
        seen3.add((i, j))
        edges3.append((i, j))
    comp3 = [(symbols[i], symbols[j], "<") for i, j in edges3]

    return [(symbols, comp1), (symbols, comp2), (symbols, comp3)]
