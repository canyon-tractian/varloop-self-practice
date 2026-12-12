import itertools

SPEC = '''
balanced_automaton_budgeted_string_count(n, alphabet, start, accepting, transitions, forbidden, budgets)

Count the number of length-n strings over `alphabet` that are accepted by a fixed deterministic complete automaton and satisfy per-forbidden-word occurrence budgets.

Arguments:
- `n`: nonnegative integer length of strings to count.
- `alphabet`: nonempty string; each character is a symbol.
- `start`: initial state index, an integer in `[0, len(transitions) - 1]`.
- `accepting`: list of state indices that are accepting.
- `transitions`: list of dicts, one per state. `transitions[state][symbol]` is the next state index. Every state has a transition for every symbol in `alphabet`.
- `forbidden`: list of nonempty strings over `alphabet`.
- `budgets`: list of nonnegative integers, same length as `forbidden`. `budgets[i]` is the maximum number of occurrences of `forbidden[i]` allowed in a counted string.

Occurrences are counted overlapping: for a forbidden word `w`, every starting position `i` with `0 <= i <= len(s) - len(w)` such that `s[i:i + len(w)] == w` counts as one occurrence. Budgets are enforced independently for each forbidden word.

Return the exact integer count of length-n strings over `alphabet` that:
1. end in a state in `accepting` after processing the string, and
2. have at most `budgets[i]` occurrences of `forbidden[i]` for every `i`.

For `n = 0`, the empty string is counted exactly when `start` is in `accepting`.

Input size limits: `0 <= n <= 90`, `1 <= len(alphabet) <= 3`, `1 <= len(transitions) <= 4`, `0 <= len(forbidden) <= 2`, each forbidden word has length `1 <= len(w) <= 3`, and `0 <= budgets[i] <= 2`. The solution must handle the largest sizes in about a second.

Worked example:
balanced_automaton_budgeted_string_count(2, "ab", 0, [1], [{'a': 1, 'b': 0}, {'a': 0, 'b': 1}], ["aa"], [0])
returns 2.
'''

ENTRY = "balanced_automaton_budgeted_string_count"


def brute(n, alphabet, start, accepting, transitions, forbidden, budgets):
    count = 0
    for tup in itertools.product(alphabet, repeat=n):
        s = ''.join(tup)
        state = start
        for ch in s:
            state = transitions[state][ch]
        if state not in accepting:
            continue
        ok = True
        for w, budget in zip(forbidden, budgets):
            occurrences = 0
            for i in range(0, len(s) - len(w) + 1):
                if s.startswith(w, i):
                    occurrences += 1
            if occurrences > budget:
                ok = False
                break
        if ok:
            count += 1
    return count


def gen_small(rng):
    cases = [
        (0, "a", 0, [0], [{'a': 0}], [], []),
        (0, "ab", 0, [1], [{'a': 0, 'b': 0}, {'a': 1, 'b': 1}], [], []),
        (1, "a", 0, [0], [{'a': 0}], ["a"], [0]),
        (1, "a", 0, [0], [{'a': 0}], ["a"], [1]),
        (1, "ab", 0, [0], [{'a': 0, 'b': 0}], ["ab"], [0]),
        (2, "ab", 0, [1], [{'a': 1, 'b': 0}, {'a': 0, 'b': 1}], ["aa"], [0]),
        (3, "a", 0, [0], [{'a': 0}], ["aa"], [2]),
        (3, "a", 0, [0], [{'a': 0}], ["aa"], [1]),
        (2, "ab", 0, [0, 1], [{'a': 0, 'b': 0}], ["ab", "ba"], [1, 1]),
        (2, "ab", 0, [0, 1], [{'a': 0, 'b': 0}], ["ab", "ba"], [0, 0]),
        (2, "ab", 0, [0, 1], [{'a': 0, 'b': 0}], ["aa", "bb"], [0, 0]),
        (4, "a", 0, [0], [{'a': 0}], ["aa"], [2]),
        (4, "a", 0, [0], [{'a': 0}], ["aa"], [3]),
        (2, "ab", 1, [1], [{'a': 0, 'b': 1}, {'a': 1, 'b': 0}], [], []),
        (1, "ab", 0, [0], [{'a': 0, 'b': 1}, {'a': 0, 'b': 0}], ["a", "b"], [0, 0]),
        (2, "ab", 0, [0], [{'a': 0, 'b': 0}], ["a", "b"], [1, 1]),
        (2, "ab", 0, [0], [{'a': 0, 'b': 0}], ["a", "b"], [2, 2]),
        (3, "ab", 0, [0], [{'a': 0, 'b': 0}], ["aa", "bb"], [1, 1]),
        (2, "ab", 0, [0], [{'a': 1, 'b': 1}, {'a': 0, 'b': 0}], ["a"], [1]),
        (2, "ab", 0, [1], [{'a': 1, 'b': 1}, {'a': 0, 'b': 0}], ["a"], [1]),
        (2, "ab", 0, [0], [{'a': 1, 'b': 1}, {'a': 0, 'b': 0}], ["a"], [2]),
        (2, "ab", 0, [0], [{'a': 1, 'b': 1}, {'a': 0, 'b': 0}], ["a"], [0]),
        (2, "ab", 0, [0], [{'a': 1, 'b': 1}, {'a': 0, 'b': 0}], ["b"], [0]),
        (2, "ab", 0, [0], [{'a': 1, 'b': 1}, {'a': 0, 'b': 0}], ["ab", "ba"], [0, 0]),
        (2, "ab", 0, [0], [{'a': 1, 'b': 1}, {'a': 0, 'b': 0}], ["ab", "ba"], [1, 1]),
    ]
    while len(cases) < 30:
        alphabet = "a" if rng.random() < 0.25 else "ab"
        m = rng.choice([1, 2, 3])
        start = rng.randrange(m)
        accepting = [i for i in range(m) if rng.random() < 0.5]
        transitions = []
        for _ in range(m):
            transitions.append({ch: rng.randrange(m) for ch in alphabet})
        f = rng.choice([0, 1, 2])
        forbidden = []
        for _ in range(f):
            length = rng.choice([1, 2])
            forbidden.append(''.join(rng.choice(alphabet) for _ in range(length)))
        budgets = [rng.choice([0, 1, 2]) for _ in forbidden]
        n = rng.choice([0, 1, 2, 3])
        cases.append((n, alphabet, start, accepting, transitions, forbidden, budgets))
    return cases


def gen_large(rng):
    alphabet = "abc"
    m = 4
    transitions = []
    for i in range(m):
        transitions.append({ch: (i + j + 1) % m for j, ch in enumerate(alphabet)})
    return [
        (90, alphabet, 0, [0, 3], transitions, ["abc", "bca"], [2, 2]),
        (90, alphabet, 1, [1], transitions, ["abc", "bca"], [2, 2]),
        (90, alphabet, 2, [2, 3], transitions, ["abc", "bca"], [2, 2]),
    ]
