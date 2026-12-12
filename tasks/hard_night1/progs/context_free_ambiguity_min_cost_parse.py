SPEC = '''
context_free_ambiguity_min_cost_parse(s, weights)

You are given a binary string s over {'0', '1'} and a list weights of nonnegative integers.
weights[d] is the cost of an internal node whose backtracking depth is d. The root has depth 0.

There are two context-free grammar choices:

Grammar 0 ("binary"):
    S -> S S | 0 | 1
Parse trees are ordered binary trees whose leaves are the characters of s, in order.

Grammar 1 ("left-leaning"):
    S -> S A | A
    A -> 0 | 1
Parse trees are left-leaning: every internal S node has a left S child and a right A child.

For a parse tree, the cost is the sum of weights[depth(v)] over all internal nodes v.
The cost of a grammar is the minimum cost of any parse of s under that grammar.

Return the minimum cost over both grammar choices.
If s is empty, return 0. If s has length 1, return 0.

Input size limits:
- 0 <= len(s) <= 70.
- weights contains nonnegative integers and is defined for every depth d with 0 <= d <= len(s) - 2 when len(s) >= 2.
- The largest inputs must be handled in about a second.

Worked example:
    s = "0011"
    weights = [100, 1, 100]
Grammar 0 can use a balanced tree: root at depth 0 costs 100, and the two internal nodes at depth 1 cost 1 each, for a cost of 102.
Grammar 1 has internal nodes at depths 0, 1, and 2, for a cost of 100 + 1 + 100 = 201.
Return 102.
'''

ENTRY = "context_free_ambiguity_min_cost_parse"


def brute(s, weights):
    n = len(s)
    if n <= 1:
        return 0

    def min_binary(i, j, depth):
        if j - i == 1:
            return 0
        best = float("inf")
        for k in range(i + 1, j):
            best = min(
                best,
                weights[depth] + min_binary(i, k, depth + 1) + min_binary(k, j, depth + 1),
            )
        return best

    cost_binary = min_binary(0, n, 0)
    cost_left = sum(weights[d] for d in range(n - 1))
    return min(cost_binary, cost_left)


def gen_small(rng):
    return [
        ("", []),
        ("", [4, 5]),
        ("0", [7]),
        ("1", [3]),
        ("01", [10, 1]),
        ("01", [0, 0]),
        ("001", [100, 1, 50]),
        ("0011", [100, 1, 100]),
        ("0000", [5, 5, 5, 5]),
        ("0101", [1, 2, 3, 4]),
        ("1010", [9, 8, 7, 6]),
        ("0011", [0, 0, 0]),
        ("0011", [1000, 0, 1000]),
        ("0000", [1, 1, 1, 1, 1]),
        ("0101", [2, 2, 2, 2]),
        ("0110", [3, 1, 4, 1]),
        ("1001", [4, 3, 2, 1]),
        ("0011", [1, 100, 1]),
        ("0011", [1, 1, 100]),
        ("0001", [2, 2, 2, 2, 2]),
        ("010", [1, 2, 3]),
        ("101", [3, 2, 1]),
        ("001", [0, 0, 0]),
        ("01", [0, 0, 0, 0]),
        ("000", [5, 5, 5]),
        ("0101", [1, 1, 1, 1, 1]),
        ("0011", [10, 20, 30]),
        ("0101", [1, 2, 3, 4, 5]),
        ("1001", [7, 7, 7, 7]),
        ("0011", [50, 10, 50]),
    ]


def gen_large(rng):
    def make_s():
        return "".join(rng.choice("01") for _ in range(70))

    weights_random = [rng.randint(0, 20) for _ in range(71)]
    weights_increasing = list(range(71))
    weights_decreasing = list(range(70, -1, -1))
    return [
        (make_s(), weights_random),
        (make_s(), weights_increasing),
        (make_s(), weights_decreasing),
    ]
