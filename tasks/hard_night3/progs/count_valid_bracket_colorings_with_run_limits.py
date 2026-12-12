import itertools

SPEC = '''
count_valid_bracket_colorings_with_run_limits(s, colors, max_run)

Given a balanced parentheses string s over '(' and ')', count colorings of the matched pairs.

Rules:
- s has length 2n for some integer n >= 0.
- The n matched pairs, ordered left-to-right, are nodes 1..n.
- Each '(' opens a node and the matching ')' closes it. Each top-level pair is a root. The parent of a node is the nearest unmatched '(' before it.
- colors is an integer k with 1 <= k <= 4. Each node is colored with one of k colors.
- max_run is an integer m with 1 <= m <= 3.
- For every root-to-node path, look at the sequence of colors from the root down to that node. A run is a maximal sequence of consecutive nodes on that path with the same color.
- A coloring is valid iff every root-to-node path has no run longer than m.
- Return the number of valid colorings as an integer.

Input size limits:
- n may be as large as 200.
- k may be as large as 4.
- m may be as large as 3.
- A solution must handle the largest sizes in about a second.

Worked example:
count_valid_bracket_colorings_with_run_limits("(())", 2, 1) == 2
'''

ENTRY = "count_valid_bracket_colorings_with_run_limits"

def brute(s, colors, max_run):
    n = len(s) // 2
    parent = [-1] * n
    children = [[] for _ in range(n)]
    stack = []
    node = 0
    for ch in s:
        if ch == '(':
            if stack:
                parent[node] = stack[-1]
                children[stack[-1]].append(node)
            stack.append(node)
            node += 1
        else:
            stack.pop()

    roots = [i for i in range(n) if parent[i] == -1]

    def path_valid(coloring):
        def dfs(node_id, color, run):
            if run > max_run:
                return False
            for child in children[node_id]:
                c = coloring[child]
                nr = run + 1 if c == color else 1
                if not dfs(child, c, nr):
                    return False
            return True

        for root in roots:
            if not dfs(root, coloring[root], 1):
                return False
        return True

    count = 0
    for coloring in itertools.product(range(colors), repeat=n):
        if path_valid(coloring):
            count += 1
    return count

def gen_small(rng):
    return [
        ("", 1, 1),
        ("", 3, 2),
        ("()", 1, 1),
        ("()", 2, 1),
        ("()", 3, 2),
        ("()", 4, 3),
        ("(())", 2, 1),
        ("(())", 2, 2),
        ("(())", 3, 1),
        ("(())", 3, 3),
        ("()()", 2, 1),
        ("()()", 3, 2),
        ("()()", 2, 2),
        ("(()())", 2, 1),
        ("(()())", 2, 2),
        ("(()())", 3, 2),
        ("((()))", 2, 2),
        ("((()))", 2, 3),
        ("((()))", 3, 2),
        ("(()()())", 2, 2),
        ("(()()())", 3, 2),
        ("(()()())", 2, 3),
        ("(()())()", 2, 2),
        ("(()())()", 3, 2),
        ("(()())()", 2, 1),
        ("((()()))", 2, 2),
        ("((()()))", 3, 2),
        ("((()()))", 2, 3),
        ("(()()()())", 2, 2),
        ("(()()()())", 3, 2),
        ("(()()()())", 2, 3),
    ]

def gen_large(rng):
    return [
        ("(" * 200 + ")" * 200, 3, 2),
        ("()" * 200, 3, 2),
        ("(" * 100 + "()" * 100 + ")" * 100, 3, 2),
    ]
