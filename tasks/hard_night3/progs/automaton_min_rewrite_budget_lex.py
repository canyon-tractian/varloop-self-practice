import random
import math
import itertools
import collections
import string
import re
import fractions
import functools
import heapq
import bisect

SPEC = '''
automaton_min_rewrite_budget_lex(automaton, s, budget)

Alphabet: "abc", ordered a < b < c.

The automaton is a deterministic finite automaton represented as a dict:
{
  "states": list of state ids,
  "start": state id,
  "accepts": list of accepting state ids,
  "transitions": {state_id: {symbol: next_state_id}}
}
Every state has a transition for every symbol in "abc".

Edit model: choose any subset of positions of s whose size is at most budget and replace those symbols with any alphabet symbol. All other positions stay unchanged. The edited string has the same length as s.

Return the lexicographically smallest edited string that is accepted by the automaton. Lexicographic order is the usual string order. If no edited string within the budget is accepted, return None.

Limits: |s| <= 500, number of states <= 40, budget <= 3, alphabet size 3. A correct solution must handle the largest cases in about a second.

Worked example:
automaton = {"states": [0, 1], "start": 0, "accepts": [1],
             "transitions": {0: {"a": 0, "b": 1, "c": 0},
                             1: {"a": 1, "b": 1, "c": 1}}}
s = "aaa", budget = 1
returns "aab"
'''

ENTRY = "automaton_min_rewrite_budget_lex"

def brute(automaton, s, budget):
    alphabet = "abc"
    start = automaton["start"]
    accepts = set(automaton["accepts"])
    trans = automaton["transitions"]
    n = len(s)
    cur = [""] * n
    best = None

    def rec(i, used):
        nonlocal best
        if used > budget:
            return
        if i == n:
            t = "".join(cur)
            st = start
            for ch in t:
                st = trans[st][ch]
            if st in accepts:
                if best is None or t < best:
                    best = t
            return
        cur[i] = s[i]
        rec(i + 1, used)
        for ch in alphabet:
            if ch == s[i]:
                continue
            cur[i] = ch
            rec(i + 1, used + 1)

    rec(0, 0)
    return best

def gen_small(rng):
    alphabet = "abc"

    def random_dfa(n_states, start, accepts):
        trans = {i: {ch: rng.randrange(n_states) for ch in alphabet} for i in range(n_states)}
        return {"states": list(range(n_states)), "start": start,
                "accepts": list(accepts), "transitions": trans}

    trans_b = {0: {"a": 0, "b": 1, "c": 0},
               1: {"a": 1, "b": 1, "c": 1}}
    trans_a = {0: {"a": 1, "b": 0, "c": 0},
               1: {"a": 1, "b": 1, "c": 1}}
    accept_all = {i: {ch: i for ch in alphabet} for i in range(2)}
    nonaccept = {0: {ch: 0 for ch in alphabet}}

    cases = [
        ({"states": [0, 1], "start": 0, "accepts": [0, 1], "transitions": accept_all}, "", 0),
        ({"states": [0], "start": 0, "accepts": [], "transitions": nonaccept}, "", 0),
        ({"states": [0, 1], "start": 0, "accepts": [1], "transitions": trans_b}, "a", 0),
        ({"states": [0, 1], "start": 0, "accepts": [1], "transitions": trans_b}, "a", 1),
        ({"states": [0, 1], "start": 0, "accepts": [1], "transitions": trans_b}, "aa", 1),
        ({"states": [0, 1], "start": 0, "accepts": [1], "transitions": trans_b}, "aa", 2),
        ({"states": [0, 1], "start": 0, "accepts": [1], "transitions": trans_b}, "aa", 3),
        ({"states": [0, 1], "start": 0, "accepts": [1], "transitions": trans_a}, "ccc", 1),
        ({"states": [0, 1], "start": 0, "accepts": [1], "transitions": trans_a}, "ccc", 0),
        ({"states": [0, 1], "start": 0, "accepts": [1], "transitions": trans_b}, "b", 0),
        ({"states": [0, 1], "start": 0, "accepts": [1], "transitions": trans_b}, "c", 1),
        ({"states": [0, 1], "start": 0, "accepts": [1], "transitions": trans_b}, "c", 0),
        ({"states": [0, 1], "start": 0, "accepts": [1], "transitions": trans_a}, "aaa", 0),
        ({"states": [0, 1], "start": 0, "accepts": [1], "transitions": trans_a}, "aaa", 1),
        ({"states": [0, 1], "start": 0, "accepts": [1], "transitions": trans_b}, "abc", 0),
        ({"states": [0, 1], "start": 0, "accepts": [1], "transitions": trans_b}, "abc", 1),
        ({"states": [0, 1], "start": 0, "accepts": [1], "transitions": trans_b}, "abc", 2),
        ({"states": [0, 1], "start": 0, "accepts": [1], "transitions": trans_b}, "abc", 3),
        ({"states": [0, 1], "start": 0, "accepts": [1], "transitions": trans_b}, "ccc", 3),
        ({"states": [0, 1], "start": 0, "accepts": [1], "transitions": trans_a}, "ccc", 3),
    ]

    for _ in range(20):
        n_states = rng.choice([1, 2, 3])
        start = 0
        accepts = [rng.randrange(n_states)] if rng.random() < 0.8 else []
        dfa = random_dfa(n_states, start, accepts)
        n = rng.choice([0, 1, 2, 3, 4])
        s = "".join(rng.choice(alphabet) for _ in range(n))
        budget = rng.choice([0, 1, 2])
        cases.append((dfa, s, budget))

    return cases

def gen_large(rng):
    alphabet = "abc"
    trans_b = {0: {"a": 0, "b": 1, "c": 0},
               1: {"a": 1, "b": 1, "c": 1}}
    trans_c = {0: {"a": 0, "b": 0, "c": 1},
               1: {"a": 1, "b": 1, "c": 1}}
    return [
        ({"states": [0, 1], "start": 0, "accepts": [1], "transitions": trans_b}, "a" * 500, 3),
        ({"states": [0, 1], "start": 0, "accepts": [1], "transitions": trans_c}, "a" * 500, 3),
        ({"states": [0, 1], "start": 0, "accepts": [1], "transitions": trans_b}, "c" * 500, 3),
    ]
