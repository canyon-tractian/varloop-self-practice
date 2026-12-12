```python
SPEC = '''
automaton_min_rewrite_budget_count(automaton, target, budget, query_lengths)

The automaton argument is a dict with keys:
- "states": list of ints 0..m-1
- "alphabet": list of distinct single-character strings, size 1..3
- "transitions": dict mapping (state, char) -> state, complete for every state and alphabet char
- "start": initial state int
- "accepts": list of accepting state ints

"target" is a string over the alphabet. "budget" is a nonnegative int. "query_lengths" is a list of nonnegative ints.

Levenshtein edit distance uses unit cost for insertion, deletion, and substitution.

For each n in query_lengths, consider all strings w of length n accepted by the automaton. Let D(n) be the minimum edit distance between target and such a w, or infinity if there are no accepted strings of length n. If D(n) <= budget, return the number of accepted strings w of length n whose edit distance to target equals D(n). Otherwise return 0. Return a list of ints in the same order as query_lengths.

Input limits: 1 <= number of states <= 50, alphabet size 1..3, target length 0..120, query_lengths length 1..6, each query length 0..140, budget 0..5. The solution must handle the largest sizes in about a second.

Worked example:
automaton = {"states": [0, 1], "alphabet": ["a", "b"], "transitions": {(0, "a"): 0, (0, "b"): 1, (1, "a"): 1, (1, "b"): 1}, "start": 0, "accepts": [1]}
target = "aa"
budget = 1
query_lengths = [2, 3]
returns [2, 3]
'''

ENTRY = "automaton_min_rewrite_budget_count"

def brute(automaton, target, budget, query_lengths):
    alphabet = automaton["alphabet"]
    transitions = automaton["transitions"]
    start = automaton["start"]
    accepts = set(automaton["accepts"])

    def edit_distance(a, b):
        dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
        for i in range(len(a) + 1):
            dp[i][0] = i
        for j in range(len(b) + 1):
            dp[0][j] = j
        for i in range(1, len(a) + 1):
            for j in range(1, len(b) + 1):
                cost = 0 if a[i - 1] == b[j - 1] else 1
                dp[i][j] = min(
                    dp[i - 1][j] + 1,
                    dp[i][j - 1] + 1,
                    dp[i - 1][j - 1] + cost,
                )
        return dp[len(a)][len(b)]

    results = []
    for n in query_lengths:
        best = None
        count = 0
        for tup in itertools.product(alphabet, repeat=n):
            w = "".join(tup)
            state = start
            for ch in w:
                state = transitions[(state, ch)]
            if state not in accepts:
                continue
            d = edit_distance(target, w)
            if best is None or d < best:
                best = d
                count = 1
            elif d == best:
                count += 1
        if best is not None and best <= budget:
            results.append(count)
        else:
            results.append(0)
    return results

def gen_small(rng):
    tuples = [
        ({"states": [0], "alphabet": ["a"], "transitions": {(0, "a"): 0}, "start": 0, "accepts": [0]}, "", 0, [0]),
        ({"states": [0], "alphabet": ["a"], "transitions": {(0, "a"): 0}, "start": 0, "accepts": []}, "", 0, [0]),
        ({"states": [0], "alphabet": ["a"], "transitions": {(0, "a"): 0}, "start": 0, "accepts": [0]}, "", 0, [1]),
        ({"states": [0], "alphabet": ["a", "b"], "transitions": {(0, "a"): 0, (0, "b"): 0}, "start": 0, "accepts": [0]}, "aa", 0, [2]),
        ({"states": [0], "alphabet": ["a", "b"], "transitions": {(0, "a"): 0, (0, "b"): 0}, "start": 0, "accepts": [0]}, "aa", 1, [2]),
        ({"states": [0], "alphabet": ["a", "b"], "transitions": {(0, "a"): 0, (0, "b"): 0}, "start": 0, "accepts": [0]}, "aa", 1, [3]),
        ({"states": [0], "alphabet": ["a", "b"], "transitions": {(0, "a"): 0, (0, "b"): 0}, "start": 0, "accepts": [0]}, "aa", 0, [3]),
        ({"states": [0], "alphabet": ["a"], "transitions": {(0, "a"): 0}, "start": 0, "accepts": []}, "a", 5, [1]),
        ({"states": [0], "alphabet": ["a"], "transitions": {(0, "a"): 0}, "start": 0, "accepts": [0]}, "aa", 1, [2]),
        ({"states": [0], "alphabet": ["a"], "transitions": {(0, "a"): 0}, "start": 0, "accepts": [0]}, "aa", 1, [3]),
        ({"states": [0, 1], "alphabet": ["a", "b"], "transitions": {(0, "a"): 0, (0, "b"): 1, (1, "a"): 1, (1, "b"): 1}, "start": 0, "accepts": [1]}, "aa", 1, [2]),
        ({"states": [0, 1], "alphabet": ["a", "b"], "transitions": {(0, "a"): 0, (0, "b"): 1, (1, "a"): 1, (1, "b"): 1}, "start": 0, "accepts": [1]}, "aa", 1, [3]),
        ({"states": [0, 1], "alphabet": ["a", "b"], "transitions": {(0, "a"): 0, (0, "b"): 1, (1, "a"): 1, (1, "b"): 1}, "start": 0, "accepts": [1]}, "aa", 0, [2]),
        ({"states": [0, 1], "alphabet": ["a", "b"], "transitions": {(0, "a"): 0, (0, "b"): 1, (1, "a"): 1, (1, "b"): 1}, "start": 0, "accepts": [1]}, "aa", 2, [2]),
        ({"states": [0, 1], "alphabet": ["a", "b"], "transitions": {(0, "a"): 0, (0, "b"): 1, (1, "a"): 1, (1, "b"): 1}, "start": 0, "accepts": [1]}, "aa", 1, [2, 3]),
        ({"states": [0, 1], "alphabet": ["a", "b"], "transitions": {(0, "a"): 0, (0, "b"): 1, (1, "a"): 1, (1, "b"): 1}, "start": 0, "accepts": [1]}, "aa", 1, [0, 1, 2]),
        ({"states": [0, 1, 2], "alphabet": ["a"], "transitions": {(0, "a"): 1, (1, "a"): 2, (2, "a"): 2}, "start": 0, "accepts": [2]}, "aa", 0, [2]),
        ({"states": [0, 1, 2], "alphabet": ["a"], "transitions": {(0, "a"): 1, (1, "a"): 2, (2, "a"): 2}, "start": 0, "accepts": [2]}, "a", 0, [2]),
        ({"states": [0], "alphabet": ["a", "b"], "transitions": {(0, "a"): 0, (0, "b"): 0}, "start": 0, "accepts": [0]}, "ab", 0, [2]),
        ({"states": [0], "alphabet": ["a", "b"], "transitions": {(0, "a"): 0, (0, "b"): 0}, "start": 0, "accepts": [0]}, "ab", 1, [2]),
        ({"states": [0], "alphabet": ["a", "b"], "transitions": {(0, "a"): 0, (0, "b"): 0}, "start": 0, "accepts": [0]}, "ab", 1, [1]),
        ({"states": [0], "alphabet": ["a", "b"], "transitions": {(0, "a"): 0, (0, "b"): 0}, "start": 0, "accepts": [0]}, "ab", 0, [1]),
        ({"states": [0], "alphabet": ["a", "b"], "transitions": {(0, "a"): 0, (0, "b"): 0}, "start": 0, "accepts": [0]}, "ab", 1, [0]),
        ({"states": [0], "alphabet": ["a", "b"], "transitions": {(0, "a"): 0, (0, "b"): 0}, "start": 0, "accepts": [0]}, "ab", 2, [0]),
        ({"states": [0], "alphabet": ["a", "b"], "transitions": {(0, "a"): 0, (0, "b"): 0}, "start": 0, "accepts": [0]}, "ab", 2, [0, 1, 2]),
    ]

    for _ in range(12):
        m = rng.randint(1, 3)
        states = list(range(m))
        k = rng.choice([1, 2])
        alpha = rng.sample(["a", "b"], k)
        transitions = {(s, ch): rng.randrange(m) for s in states for ch in alpha}
        start = rng.randrange(m)
        accepts = [s for s in states if rng.random() < 0.5]
        target = "".join(rng.choice(alpha) for _ in range(rng.randint(0, 3)))
        budget = rng.randint(0, 2)
        q = [rng.randint(0, 3) for _ in range(rng.randint(1, 3))]
        tuples.append(({"states": states, "alphabet": alpha, "transitions": transitions, "start": start, "accepts": accepts}, target, budget, q))
    return tuples

def gen_large(rng):
    tuples = []
    for _ in range(3):
        m = 50
        states = list(range(m))
        alpha = ["a", "b", "c"]
        transitions = {(s, ch): rng.randrange(m) for s in states for ch in alpha}
        start = rng.randrange(m)
        accepts = [s for s in states if rng.random() < 0.4]
        if not accepts:
            accepts = [rng.randrange(m)]
        target = "".join(rng.choice(alpha) for _ in range(120))
        budget = 5
        query_lengths = [120, 121, 122]
        tuples.append(({"states": states, "alphabet": alpha, "transitions": transitions, "start": start, "accepts": accepts}, target,