SPEC = '''
hierarchical_interval_clique_weight(items)

items is a list of dicts. Each dict has:
- "lo": integer left endpoint of a closed integer interval
- "hi": integer right endpoint of a closed integer interval, with lo <= hi
- "weight": nonnegative integer weight
- "prefix": string prefix

Two items are compatible iff both hold:
1. Their prefixes are comparable: one prefix string is a prefix of the other.
2. Their intervals are disjoint: hi_i < lo_j or hi_j < lo_i.

A clique is a set of pairwise compatible items. Return the maximum total weight of a clique, or 0 if there are no items.

Limits: up to 1500 items, prefix length up to 40, endpoints up to 10^9, weights up to 10^9. The solution must handle the largest inputs in about one second.

Worked example:
items = [
    {"lo": 1, "hi": 2, "weight": 3, "prefix": "a"},
    {"lo": 3, "hi": 4, "weight": 4, "prefix": "a"},
    {"lo": 5, "hi": 6, "weight": 2, "prefix": "a"},
    {"lo": 1, "hi": 6, "weight": 100, "prefix": "b"},
]
Return 9: the three "a" items are pairwise disjoint and have total weight 3 + 4 + 2; the "b" item is incompatible with all "a" items.
'''

ENTRY = "hierarchical_interval_clique_weight"

def brute(items):
    best = 0
    n = len(items)
    for mask in range(1, 1 << n):
        idxs = [i for i in range(n) if (mask >> i) & 1]
        ok = True
        for a in range(len(idxs)):
            ia = items[idxs[a]]
            for b in range(a + 1, len(idxs)):
                ib = items[idxs[b]]
                pa, pb = ia["prefix"], ib["prefix"]
                comparable = pa.startswith(pb) or pb.startswith(pa)
                disjoint = ia["hi"] < ib["lo"] or ib["hi"] < ia["lo"]
                if not (comparable and disjoint):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            total = sum(items[i]["weight"] for i in idxs)
            if total > best:
                best = total
    return best

def gen_small(rng):
    cases = []
    cases.append(([],))
    cases.append(([{"lo": 1, "hi": 2, "weight": 5, "prefix": "a"}],))
    cases.append(([
        {"lo": 1, "hi": 2, "weight": 3, "prefix": "a"},
        {"lo": 3, "hi": 4, "weight": 4, "prefix": "a"},
    ],))
    cases.append(([
        {"lo": 1, "hi": 4, "weight": 5, "prefix": "a"},
        {"lo": 3, "hi": 6, "weight": 7, "prefix": "a"},
    ],))
    cases.append(([
        {"lo": 1, "hi": 2, "weight": 3, "prefix": "a"},
        {"lo": 3, "hi": 4, "weight": 4, "prefix": "b"},
    ],))
    cases.append(([
        {"lo": 1, "hi": 2, "weight": 3, "prefix": "a"},
        {"lo": 3, "hi": 4, "weight": 4, "prefix": "a.b"},
    ],))
    cases.append(([
        {"lo": 1, "hi": 5, "weight": 3, "prefix": "a"},
        {"lo": 2, "hi": 6, "weight": 4, "prefix": "a.b"},
    ],))
    cases.append(([
        {"lo": 1, "hi": 2, "weight": 3, "prefix": "a"},
        {"lo": 2, "hi": 4, "weight": 4, "prefix": "a"},
    ],))
    cases.append(([
        {"lo": 1, "hi": 2, "weight": 1, "prefix": "a"},
        {"lo": 3, "hi": 4, "weight": 2, "prefix": "a"},
        {"lo": 5, "hi": 6, "weight": 3, "prefix": "a"},
    ],))
    cases.append(([
        {"lo": 1, "hi": 6, "weight": 9, "prefix": "a"},
        {"lo": 2, "hi": 3, "weight": 8, "prefix": "a"},
    ],))
    cases.append(([
        {"lo": 1, "hi": 2, "weight": 3, "prefix": ""},
        {"lo": 3, "hi": 4, "weight": 4, "prefix": "a"},
    ],))
    cases.append(([
        {"lo": 1, "hi": 1, "weight": 3, "prefix": "a"},
        {"lo": 2, "hi": 2, "weight": 4, "prefix": "a"},
    ],))
    cases.append(([
        {"lo": 1, "hi": 2, "weight": 3, "prefix": "a.b"},
        {"lo": 3, "hi": 4, "weight": 4, "prefix": "a"},
    ],))
    cases.append(([
        {"lo": 1, "hi": 2, "weight": 3, "prefix": "a"},
        {"lo": 3, "hi": 4, "weight": 3, "prefix": "a"},
    ],))
    cases.append(([
        {"lo": 1, "hi": 2, "weight": 5, "prefix": "a"},
        {"lo": 2, "hi": 3, "weight": 5, "prefix": "a"},
    ],))
    for _ in range(20):
        n = rng.randint(0, 7)
        items = []
        for _ in range(n):
            lo = rng.randint(1, 6)
            hi = rng.randint(1, 6)
            if lo > hi:
                lo, hi = hi, lo
            items.append({
                "lo": lo,
                "hi": hi,
                "weight": rng.randint(1, 9),
                "prefix": rng.choice(["a", "b", "a.b", "a.c", "ab"]),
            })
        cases.append((items,))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        items = []
        for _ in range(1200):
            lo = rng.randint(1, 2400)
            hi = lo + rng.randint(0, 50)
            items.append({
                "lo": lo,
                "hi": hi,
                "weight": rng.randint(1, 100),
                "prefix": rng.choice(["a", "b", "a.b", "a.c", "ab", "ac"]),
            })
        cases.append((items,))
    return cases
