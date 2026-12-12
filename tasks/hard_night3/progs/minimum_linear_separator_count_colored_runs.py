import random

SPEC = '''
minimum_linear_separator_count_colored_runs(colors, allowed_patterns, budget)

Given a colored sequence and a set of allowed colored-run patterns, partition the sequence into consecutive nonempty blocks so that every block is valid. A separator is a cut between two adjacent elements. Return the minimum number of separators needed, or -1 if no valid partition exists within the budget.

Definitions:
- A run is a maximal consecutive segment of equal colors.
- run_colors(seq) returns the list of run colors of seq, dropping consecutive duplicates.
- A block is valid iff run_colors(block) equals one allowed pattern exactly.
- The number of separators for a partition is (number of blocks) - 1.
- For empty input, return 0.

Rules:
- colors is a list of strings, length n, where 0 <= n <= 2000.
- allowed_patterns is a list of lists of strings, length at most 8; each pattern has length 1..5.
- budget is an integer, 0 <= budget <= n.
- Return the minimum separators over all partitions whose every block is valid and whose separator count is at most budget.
- If no such partition exists, return -1.
- The solution must handle the largest sizes in about a second.

Worked example:
colors = ["a", "a", "b", "a", "a"]
allowed_patterns = [["a", "b", "a"]]
budget = 0
run_colors(colors) = ["a", "b", "a"], so the whole sequence is one valid block.
Return 0.
'''

ENTRY = "minimum_linear_separator_count_colored_runs"


def brute(colors, allowed_patterns, budget):
    if not colors:
        return 0

    allowed = [tuple(p) for p in allowed_patterns]
    n = len(colors)

    def run_colors(seq):
        out = []
        for x in seq:
            if not out or out[-1] != x:
                out.append(x)
        return tuple(out)

    best = None

    def rec(i, blocks):
        nonlocal best
        if i == n:
            separators = blocks - 1
            if separators <= budget:
                if best is None or separators < best:
                    best = separators
            return
        for j in range(i + 1, n + 1):
            if run_colors(colors[i:j]) in allowed:
                rec(j, blocks + 1)

    rec(0, 0)
    return -1 if best is None else best


def gen_small(rng):
    cases = [
        ([], [["a"]], 0),
        (["a"], [["a"]], 0),
        (["a"], [["b"]], 0),
        (["a", "a"], [["a"]], 0),
        (["a", "b"], [["a", "b"]], 0),
        (["a", "b"], [["a"]], 0),
        (["a", "b", "a"], [["a", "b", "a"]], 0),
        (["a", "b", "a", "b"], [["a", "b"]], 1),
        (["a", "b", "a", "b"], [["a", "b"]], 0),
        (["a", "b", "a", "b"], [["a", "b"]], 1),
        (["a", "b", "a", "b"], [["a", "b"], ["a", "b", "a"]], 1),
        (["a", "b", "a", "b", "a", "b", "a", "b"], [["a", "b"]], 3),
        (["a", "a", "b", "b"], [["a", "b"]], 0),
        (["a", "b", "b", "a"], [["a", "b", "a"]], 0),
        (["a", "b", "a", "b", "a"], [["a", "b", "a"]], 1),
        (["a", "b", "a", "b", "a", "b"], [["a", "b"]], 2),
        (["x", "x", "y", "y", "x"], [["x", "y", "x"]], 0),
        (["x", "y", "x", "y"], [["x", "y"], ["x", "y", "x", "y"]], 0),
        (["a", "b", "c", "a"], [["a", "b", "c", "a"]], 0),
        (["a", "b", "c", "a"], [["a", "b"], ["c", "a"]], 1),
        (["a", "b", "c", "a"], [["a", "b"], ["c", "a"]], 0),
        (["a", "a", "b", "b", "a", "a"], [["a", "b", "a"]], 0),
        (["a", "b", "a", "b", "a", "b", "a"], [["a", "b", "a"]], 2),
        (["a", "b", "a", "b", "a", "b", "a"], [["a", "b", "a"]], 1),
        (["a", "b", "a", "b", "a", "b", "a"], [["a", "b", "a"]], 2),
    ]

    alphabet = ["a", "b", "c"]
    for _ in range(12):
        n = rng.randint(0, 8)
        colors = [rng.choice(alphabet) for _ in range(n)]
        patterns = []
        for _ in range(rng.randint(1, 3)):
            plen = rng.randint(1, 3)
            patterns.append([rng.choice(alphabet) for _ in range(plen)])
        budget = rng.randint(0, n)
        cases.append((colors, patterns, budget))

    return cases


def gen_large(rng):
    colors1 = ["a", "b"] * 1000
    colors2 = ["a", "b"] * 1000
    colors3 = ["a", "b", "a"] * 666 + ["a", "b"]
    return [
        (colors1, [["a", "b"]], 999),
        (colors2, [["a", "b"], ["a", "b", "a", "b"]], 999),
        (colors3, [["a", "b", "a"], ["a", "b"]], 666),
    ]
