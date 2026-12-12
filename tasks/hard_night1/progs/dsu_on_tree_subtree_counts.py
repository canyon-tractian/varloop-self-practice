SPEC = '''
dsu_on_tree_subtree_counts(n, parent, color, marked, queries)

You are given a rooted tree with nodes numbered 0 through n-1. parent[0] is -1, and for i >= 1, parent[i] is the parent of node i. Nodes are numbered so that parent[i] < i.

color[i] is an integer color of node i. marked[i] is a boolean property of node i.

Each query is a triple (node, mode, value):
- mode == 'color': value is a color id, and the answer is the number of nodes x in the subtree rooted at node, including node itself, such that color[x] == value.
- mode == 'marked': value is 0 or 1, and the answer is the number of nodes x in the subtree rooted at node, including node itself, such that marked[x] == bool(value).

Return a list of integers, one answer per query, in the same order as queries.

Input size limits:
- 1 <= n <= 20000
- 0 <= len(queries) <= 20000
- 0 <= color[i] <= 49
- marked[i] is a boolean
- queries are valid for the given tree and arrays
- A solution must handle the largest inputs in about one second.

Worked example:
n = 4
parent = [-1, 0, 1, 1]
color = [0, 1, 0, 1]
marked = [False, True, False, True]
queries = [(0, 'color', 1), (1, 'marked', 1), (2, 'color', 0)]

The tree is 0 -> 1 -> {2, 3}.
Answers:
- subtree of 0 with color 1: nodes 1 and 3, so 2
- subtree of 1 with marked true: nodes 1 and 3, so 2
- subtree of 2 with color 0: node 2, so 1

Return [2, 2, 1].
'''

ENTRY = "dsu_on_tree_subtree_counts"

def brute(n, parent, color, marked, queries):
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)

    answers = []
    for node, mode, value in queries:
        count = 0
        stack = [node]
        while stack:
            x = stack.pop()
            if mode == 'color':
                if color[x] == value:
                    count += 1
            elif mode == 'marked':
                if bool(marked[x]) == bool(value):
                    count += 1
            else:
                raise ValueError('unknown mode')
            stack.extend(children[x])
        answers.append(count)
    return answers

def gen_small(rng):
    cases = [
        (1, [-1], [0], [False], [(0, 'color', 0), (0, 'marked', 0)]),
        (1, [-1], [7], [True], [(0, 'marked', 1)]),
        (2, [-1, 0], [3, 3], [False, False], [(0, 'color', 3), (1, 'color', 3)]),
        (3, [-1, 0, 1], [0, 1, 0], [True, False, True], [(0, 'marked', 1), (1, 'marked', 0), (2, 'color', 0)]),
        (3, [-1, 0, 1], [0, 1, 0], [False, True, False], []),
        (4, [-1, 0, 1, 1], [0, 1, 0, 1], [False, True, False, True], [(0, 'color', 1), (1, 'marked', 1), (2, 'color', 0)]),
        (5, [-1, 0, 0, 0, 0], [1, 1, 1, 1, 1], [False, True, False, True, False], [(0, 'color', 1), (0, 'marked', 1), (4, 'color', 1)]),
        (6, [-1, 0, 1, 2, 3, 4], [2, 2, 2, 2, 2, 2], [True, True, True, True, True, True], [(0, 'marked', 1), (5, 'color', 2)]),
        (7, [-1, 0, 1, 2, 3, 4, 5], [0, 1, 2, 0, 1, 2, 0], [False, True, False, True, False, True, False], [(0, 'color', 0), (0, 'color', 1), (0, 'color', 2), (3, 'marked', 1)]),
        (8, [-1, 0, 0, 1, 1, 2, 3, 4], [5, 5, 6, 5, 6, 6, 5, 6], [True, False, True, False, True, False, True, False], [(0, 'color', 5), (0, 'color', 6), (7, 'marked', 0)]),
    ]
    while len(cases) < 30:
        n = rng.randint(1, 7)
        parent = [-1]
        for i in range(1, n):
            parent.append(rng.randrange(i))
        color = [rng.randint(0, 2) for _ in range(n)]
        marked = [bool(rng.randint(0, 1)) for _ in range(n)]
        q = rng.randint(0, 4)
        queries = []
        for _ in range(q):
            node = rng.randrange(n)
            if rng.random() < 0.6:
                queries.append((node, 'color', rng.randint(0, 2)))
            else:
                queries.append((node, 'marked', rng.randint(0, 1)))
        cases.append((n, parent, color, marked, queries))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 20000
        parent = [-1]
        for i in range(1, n):
            parent.append(rng.randrange(i))
        color = [rng.randint(0, 49) for _ in range(n)]
        marked = [bool(rng.randint(0, 1)) for _ in range(n)]
        q = 20000
        queries = []
        for _ in range(q):
            node = rng.randrange(n)
            if rng.random() < 0.5:
                queries.append((node, 'color', rng.randint(0, 49)))
            else:
                queries.append((node, 'marked', rng.randint(0, 1)))
        cases.append((n, parent, color, marked, queries))
    return cases
