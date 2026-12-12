import itertools

SPEC = '''
Construct the kth lexicographic digit string satisfying local carry limits, forbidden blocks, and a digit weight budget.

Function signature:
lex_kth_valid_string_under_carry_limit_budget(n, k, budget, carry_limit, weights, forbidden)

Inputs:
- n: integer length of the string, 0 <= n <= 200.
- k: 1-based index of the desired string, 1 <= k <= 10^18.
- budget: nonnegative integer maximum allowed sum of digit weights, 0 <= budget <= 200.
- carry_limit: nonnegative integer, 0 <= carry_limit <= 2.
- weights: list of exactly 10 nonnegative integers, weights[d] is the weight of digit d.
- forbidden: list of nonempty strings over digits 0-9, each of length 2 or 3.

Return:
- The kth lexicographic string of length n over digits 0-9 satisfying all rules, or None if fewer than k valid strings exist.
- Lexicographic order compares digit strings left to right by digit value.

Rules:
1. Digit weight budget: sum(weights[int(ch)] for ch in s) <= budget.
2. Local carry limits: for each adjacent pair (s_i, s_{i+1}), compute carry bit c_i = 1 if s_i + s_{i+1} >= 10 else 0. The longest run of consecutive c_i equal to 1 must have length at most carry_limit.
3. Forbidden blocks: no forbidden string may occur as a substring of s.

Input limits: n up to 200, budget up to 200, carry_limit up to 2, weights up to 9, forbidden list length up to 5. The largest inputs must be handled in about a second.

Worked example:
lex_kth_valid_string_under_carry_limit_budget(2, 2, 1, 0, [0,1,1,1,1,1,1,1,1,1], [])
returns "01".
'''

ENTRY = "lex_kth_valid_string_under_carry_limit_budget"

def brute(n, k, budget, carry_limit, weights, forbidden):
    count = 0
    for tup in itertools.product(range(10), repeat=n):
        s = ''.join(str(d) for d in tup)
        if sum(weights[d] for d in tup) > budget:
            continue
        bits = [1 if tup[i] + tup[i + 1] >= 10 else 0 for i in range(n - 1)]
        run = 0
        max_run = 0
        for bit in bits:
            if bit:
                run += 1
                if run > max_run:
                    max_run = run
            else:
                run = 0
        if max_run > carry_limit:
            continue
        ok = True
        for f in forbidden:
            if f in s:
                ok = False
                break
        if not ok:
            continue
        count += 1
        if count == k:
            return s
    return None

def gen_small(rng):
    w1 = [0, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    w2 = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    w3 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 9]
    w4 = [2, 1, 2, 1, 2, 1, 2, 1, 2, 1]
    w0 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
    return [
        (0, 1, 0, 0, w1, []),
        (0, 2, 0, 0, w1, []),
        (1, 1, 0, 0, w1, []),
        (1, 2, 0, 0, w1, []),
        (1, 2, 1, 0, w1, []),
        (2, 1, 0, 0, w1, []),
        (2, 2, 1, 0, w1, []),
        (2, 2, 1, 0, w1, ["01"]),
        (2, 3, 1, 0, w1, []),
        (2, 1, 0, 0, w2, []),
        (2, 2, 1, 0, w2, []),
        (2, 20, 1, 0, w2, []),
        (3, 1, 0, 0, w1, []),
        (3, 2, 1, 0, w1, []),
        (3, 2, 1, 0, w1, ["001"]),
        (2, 1, 5, 0, w1, ["12"]),
        (2, 1, 5, 0, w1, ["00"]),
        (2, 1, 5, 1, w1, []),
        (2, 11, 0, 0, w0, []),
        (2, 12, 0, 0, w0, []),
        (2, 56, 0, 0, w0, []),
        (3, 1, 0, 1, w0, []),
        (3, 2, 0, 0, w0, []),
        (3, 2, 0, 0, w0, ["001"]),
        (4, 1, 0, 2, w0, []),
        (2, 1, 0, 0, w3, []),
        (2, 100, 0, 0, w3, []),
        (2, 2, 2, 0, w4, []),
        (3, 3, 2, 0, w4, []),
        (2, 5, 3, 1, w2, ["11"]),
    ]

def gen_large(rng):
    weights = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    return [
        (200, 1, 200, 1, weights, ["99"]),
        (200, 2, 200, 1, weights, ["99"]),
        (200, 3, 200, 1, weights, ["99"]),
    ]
