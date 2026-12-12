SPEC = '''
tree_path_xor_label_cover_cost_v2(n, parent, labels, target)

Rooted tree problem.

- Nodes are 0, 1, ..., n-1.
- parent[0] = -1. For i >= 1, parent[i] is the parent of i and parent[i] < i.
- labels[i] for i >= 1 is the xor label on the edge parent[i]-i. labels[i] is 0 or 1.
- target is 0 or 1.
- A root-to-leaf path xor is the xor of the labels on the edges along that path.
- We may flip any edge label (0 becomes 1, or 1 becomes 0). Flipping one edge costs 1.
- Find the minimum number of edge flips so that every root-to-leaf path has xor equal to target.
- Return that minimum number. Return -1 if no set of flips can make all root-to-leaf path xors equal to target.
- For n = 0, return 0. For n = 1, the only path has xor 0, so return 0 when target = 0 and -1 when target = 1.

Input size limits: 0 <= n <= 200000. labels and target are in {0, 1}. The solution must handle the largest sizes in about one second.

Worked example:
n = 4
parent = [-1, 0, 0, 1]
labels = [1, 0, 1]
target = 1

Edges: 0-1 label 1, 0-2 label 0, 1-3 label 1.
Root-to-leaf paths:
0-2: xor 0
0-1-3: xor 1 xor 1 = 0

Flipping edges 0-2 and 1-3 makes the path xors 1 and 1 xor 0 = 1.
Return 2.
'''

ENTRY = "tree_path_xor_label_cover_cost_v2"


def brute(n, parent, labels, target):
    if n == 0:
        return 0
    if n < 0 or len(parent) != n or len(labels) != n - 1:
        raise ValueError("bad input")
    m = n - 1
    children = [[] for _ in range(n)]
    for i in range(1, n):
        p = parent[i]
        children[p].append(i)

    best = None
    for mask in range(1 << m):
        ok = True
        stack = [(0, 0)]
        while stack:
            u, acc = stack.pop()
            if not children[u]:
                if acc != target:
                    ok = False
                    break
                continue
            for v in children[u]:
                lab = labels[v] ^ ((mask >> (v - 1)) & 1)
                stack.append((v, acc ^ lab))
        if ok:
            cost = bin(mask).count("1")
            if best is None or cost < best:
                best = cost
    return -1 if best is None else best


def gen_small(rng):
    tuples = [
        (0, [], [], 0),
        (1, [-1], [], 0),
        (1, [-1], [], 1),
        (2, [-1, 0], [0], 0),
        (2, [-1, 0], [0], 1),
        (2, [-1, 0], [1], 0),
        (2, [-1, 0], [1], 1),
        (3, [-1, 0, 0], [1, 1], 0),
        (3, [-1, 0, 0], [1, 0], 1),
        (3, [-1, 0, 0], [1, 1], 1),
        (4, [-1, 0, 0, 1], [1, 0, 1], 1),
        (4, [-1, 0, 0, 1], [1, 0, 1], 0),
        (4, [-1, 0, 1, 1], [1, 1, 0], 1),
        (5, [-1, 0, 0, 1, 1], [0, 1, 1, 0], 1),
    ]
    while len(tuples) < 25:
        n = rng.randint(0, 7)
        if n == 0:
            tuples.append((0, [], [], 0))
        elif n == 1:
            tuples.append((1, [-1], [], rng.randint(0, 1)))
        else:
            parent = [-1] + [rng.randrange(i) for i in range(1, n)]
            labels = [rng.randint(0, 1) for _ in range(n - 1)]
            target = rng.randint(0, 1)
            tuples.append((n, parent, labels, target))
    return tuples


def gen_large(rng):
    tuples = []
    for _ in range(3):
        n = 200000
        parent = [-1] + [rng.randrange(i) for i in range(1, n)]
        labels = [rng.randint(0, 1) for _ in range(n - 1)]
        target = rng.randint(0, 1)
        tuples.append((n, parent, labels, target))
    return tuples
