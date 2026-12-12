import itertools
import random

SPEC = '''
automaton_product_count_budget_bounded_subsequence(dfa1, dfa2, target, budget)

Alphabet is fixed as "01". A DFA is a dict with keys "states" (list of ints), "start" (int), "accept" (list of ints), and "delta" (dict mapping state -> symbol -> state). delta is total for every state and every symbol in "01".

Return the number of strings s over "01" such that:
1. s is accepted by both dfa1 and dfa2, and
2. Levenshtein edit distance d(s, target) <= budget.

Return the count modulo 1000000007.

Input limits: each DFA has at most 30 states; target length at most 800; budget at most 6. For the largest inputs, a correct solution must finish all three large cases in about a second.

Worked example:
dfa1 = {"states": [0, 1], "start": 0, "accept": [1], "delta": {0: {"0": 0, "1": 1}, 1: {"0": 1, "1": 1}}}
dfa2 = {"states": [0, 1], "start": 0, "accept": [1], "delta": {0: {"0": 0, "1": 1}, 1: {"0": 0, "1": 1}}}
target = "01", budget = 1
returns 5

The accepted strings are "1", "01", "11", "101", and "011".
'''

ENTRY = "automaton_product_count_budget_bounded_subsequence"


def brute(dfa1, dfa2, target, budget):
    alphabet = "01"

    def lev(a, b):
        m, n = len(a), len(b)
        dp = list(range(n + 1))
        for i in range(1, m + 1):
            prev = dp[0]
            dp[0] = i
            for j in range(1, n + 1):
                temp = dp[j]
                cost = 0 if a[i - 1] == b[j - 1] else 1
                dp[j] = min(dp[j] + 1, dp[j - 1] + 1, prev + cost)
                prev = temp
        return dp[n]

    def accepted(dfa, s):
        state = dfa["start"]
        for ch in s:
            state = dfa["delta"][state][ch]
        return state in dfa["accept"]

    n = len(target)
    count = 0
    for length in range(max(0, n - budget), n + budget + 1):
        for tup in itertools.product(alphabet, repeat=length):
            s = "".join(tup)
            if lev(s, target) <= budget and accepted(dfa1, s) and accepted(dfa2, s):
                count += 1
    return count % 1000000007


def gen_small(rng):
    def random_dfa(rng, n):
        states = list(range(n))
        accept = [i for i in states if rng.random() < 0.4]
        delta = {i: {"0": rng.randrange(n), "1": rng.randrange(n)} for i in states}
        return {"states": states, "start": 0, "accept": accept, "delta": delta}

    items = [
        (random_dfa(rng, 1), random_dfa(rng, 1), "", 0),
        (random_dfa(rng, 2), random_dfa(rng, 2), "0", 0),
        (random_dfa(rng, 2), random_dfa(rng, 2), "1", 1),
        (random_dfa(rng, 3), random_dfa(rng, 3), "01", 1),
        (random_dfa(rng, 2), random_dfa(rng, 2), "00", 2),
        (random_dfa(rng, 3), random_dfa(rng, 3), "11", 0),
        (random_dfa(rng, 1), random_dfa(rng, 2), "10", 1),
        (random_dfa(rng, 2), random_dfa(rng, 3), "010", 2),
    ]
    while len(items) < 30:
        dfa1 = random_dfa(rng, rng.randint(1, 3))
        dfa2 = random_dfa(rng, rng.randint(1, 3))
        target = "".join(rng.choice("01") for _ in range(rng.randint(0, 4)))
        budget = rng.randint(0, 2)
        items.append((dfa1, dfa2, target, budget))
    return items


def gen_large(rng):
    def random_dfa(rng, n):
        states = list(range(n))
        accept = [i for i in states if rng.random() < 0.4]
        delta = {i: {"0": rng.randrange(n), "1": rng.randrange(n)} for i in states}
        return {"states": states, "start": 0, "accept": accept, "delta": delta}

    items = []
    for _ in range(3):
        dfa1 = random_dfa(rng, 30)
        dfa2 = random_dfa(rng, 30)
        target = "".join(rng.choice("01") for _ in range(800))
        items.append((dfa1, dfa2, target, 6))
    return items
