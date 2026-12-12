SPEC = '''
parenthesization_min_absolute_difference_dp(weights) -> int

Given a list of integers `weights`, choose a parenthesization of the sum
`weights[0] + weights[1] + ... + weights[n-1]` that minimizes the maximum
absolute difference between the two child weights at every internal node.

Rules:
- `weights` is a list of integers. Let `n = len(weights)`.
- `0 <= n <= 300`. Each weight is an integer between -10**9 and 10**9 inclusive.
- A parenthesization is a full binary tree whose leaves are the weights in their
  given left-to-right order. Internal nodes combine their left and right
  subtrees by addition.
- For an internal node, let `L` be the sum of the weights in its left subtree
  and `R` be the sum of the weights in its right subtree. The node's
  imbalance is `abs(L - R)`.
- The objective of a parenthesization is the maximum imbalance over all
  internal nodes. If `n <= 1`, the objective is `0`.
- Return the minimum objective over all parenthesizations.
- The solution must handle the largest allowed inputs (`n = 300`) in about a
  second.

Worked example:
- Input: `[1, 2, 3]`
- One optimal parenthesization is `((1 + 2) + 3)`: the left internal node has
  imbalance `abs(1 - 2) = 1`, and the root has imbalance `abs(3 - 3) = 0`, so the
  objective is `1`.
- Output: `1`
'''

ENTRY = "parenthesization_min_absolute_difference_dp"


def brute(weights):
    weights = list(weights)
    n = len(weights)
    if n <= 1:
        return 0

    def rec(lo, hi):
        if hi - lo == 1:
            return 0
        best = None
        for k in range(lo + 1, hi):
            left_sum = sum(weights[lo:k])
            right_sum = sum(weights[k:hi])
            node_imbalance = abs(left_sum - right_sum)
            value = max(node_imbalance, rec(lo, k), rec(k, hi))
            if best is None or value < best:
                best = value
        return best

    return rec(0, n)


def gen_small(rng):
    cases = [
        [],
        [5],
        [0],
        [7, 7],
        [1, 2],
        [1, 2, 3],
        [5, 5, 5, 5],
        [10, -10],
        [3, -1, 4, -1, 5],
        [100, -100, 100, -100],
        [1, 1, 1, 1, 1],
        [-5, -5, -5],
        [2, -3, 4, -5, 6],
        [9, 9, 9, 9, 9, 9],
        [1, -2, 3, -4, 5, -6],
        [0, 0, 0, 0],
        [7, -7, 7, -7, 7],
        [4, 4, 1, 1, 4, 4],
        [-8, 3, -2, 7, -1],
        [6, 6, 6, 6, 6, 6, 6],
        [2, 2, 2, 2, 2, 2, 2, 2][:7],
        [-1, 1, -1, 1, -1, 1, -1],
        [8, -8, -8, 8],
        [3, 3, 3, 3, 3, 3, 3],
    ]
    for _ in range(12):
        n = rng.randint(0, 6)
        cases.append([rng.randint(-5, 5) for _ in range(n)])
    return [(case,) for case in cases]


def gen_large(rng):
    n = 300
    w1 = [rng.randint(-10**9, 10**9) for _ in range(n)]
    w2 = [rng.choice([-10**9, 10**9]) for _ in range(n)]
    w3 = [0 for _ in range(n)]
    return [(w1,), (w2,), (w3,)]
