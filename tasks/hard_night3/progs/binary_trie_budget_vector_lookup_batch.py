import random

SPEC = '''
binary_trie_budget_vector_lookup_batch(vectors, queries, budget)

vectors: list of unique binary strings of equal length n, each character '0' or '1'.
queries: list of binary strings of length n.
budget: integer 0 <= budget <= n.

For each query, find a vector in vectors whose Hamming distance from the query is at most budget.
Return the lexicographically smallest such vector among those achieving the minimal Hamming distance.
If no vector is within budget, return None for that query.

Return a list of the same length as queries; each element is either a binary string from vectors or None.

Input limits: n <= 32, |vectors| <= 4000, |queries| <= 4000, 0 <= budget <= n.
A correct solution must handle the largest cases in about a second.

Worked example:
vectors = ["000", "111", "001"]
queries = ["000", "110"]
budget = 1
Distances for "000": to "000" = 0, to "111" = 3, to "001" = 1, so return "000".
Distances for "110": to "000" = 2, to "111" = 1, to "001" = 3, so return "111".
Return ["000", "111"].
'''

ENTRY = "binary_trie_budget_vector_lookup_batch"

def brute(vectors, queries, budget):
    result = []
    for q in queries:
        best_vector = None
        best_distance = None
        for v in vectors:
            distance = 0
            for a, b in zip(v, q):
                if a != b:
                    distance += 1
            if distance <= budget:
                if (
                    best_distance is None
                    or distance < best_distance
                    or (distance == best_distance and v < best_vector)
                ):
                    best_distance = distance
                    best_vector = v
        result.append(best_vector)
    return result

def gen_small(rng):
    cases = [
        ([], ["0"], 0),
        ([], [], 0),
        ([""], [""], 0),
        (["0"], ["0"], 0),
        (["0"], ["1"], 1),
        (["0"], ["1"], 0),
        (["00", "11"], ["01"], 1),
        (["01", "10"], ["00"], 1),
        (["000"], ["111"], 2),
        (["000"], ["111"], 3),
        (["010", "011", "100"], ["010"], 0),
        (["1", "0"], ["1"], 0),
        (["00", "01", "10", "11"], ["00"], 1),
        (["00", "11"], ["01"], 2),
        (["001", "010", "100"], ["000"], 1),
        (["0", "1"], ["0", "1"], 0),
        (["000", "111"], ["000", "111", "001"], 1),
        (["001", "010", "100"], ["000"], 0),
        (["0000", "1111"], ["0101"], 2),
        (["0000", "1111"], ["0101"], 1),
    ]
    for _ in range(20):
        n = rng.randint(0, 4)
        m = rng.randint(0, 4)
        q = rng.randint(0, 4)
        budget = rng.randint(0, n)
        vectors = list({
            "".join(rng.choice("01") for _ in range(n))
            for _ in range(m)
        })
        queries = [
            "".join(rng.choice("01") for _ in range(n))
            for _ in range(q)
        ]
        cases.append((vectors, queries, budget))
    return cases

def gen_large(rng):
    n = 32
    cases = []
    for _ in range(3):
        vectors = []
        seen = set()
        while len(vectors) < 4000:
            v = "".join(rng.choice("01") for _ in range(n))
            if v not in seen:
                seen.add(v)
                vectors.append(v)
        queries = [
            "".join(rng.choice("01") for _ in range(n))
            for _ in range(4000)
        ]
        cases.append((vectors, queries, 10))
    return cases
