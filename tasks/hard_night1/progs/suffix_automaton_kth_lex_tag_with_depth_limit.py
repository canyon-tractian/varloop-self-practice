SPEC = '''suffix_automaton_kth_lex_tag_with_depth_limit(nodes, root, k, L):

You are given a suffix automaton value array as a list `nodes`. Each element of `nodes` is a dict with exactly the keys `parent` and `tag`. `parent` is an integer index into `nodes`, or -1 for the root node. `tag` is a nonempty string. The parent relation forms a rooted tree: exactly one node has `parent == -1`, every other node is reachable from that node, and there are no cycles. `root` is the index of the root node; when `nodes` is empty, `root` is -1.

Define `depth(root) = 0` and `depth(v) = depth(parent(v)) + 1` for non-root nodes. Consider only nodes whose depth is at most `L`. Return the `k`th lexicographically smallest `tag` among those considered nodes, using Python string ordering. If `k < 1`, if `L < 0`, if `root` is invalid, or if fewer than `k` nodes are considered, return `None`.

Input size limits: `0 <= len(nodes) <= 700000`, `0 <= L <= len(nodes)`, `k >= 1`, tags are nonempty strings of length at most 64, and the parent tree may have depth up to `len(nodes)`. The solution must handle the largest sizes in about a second.

Worked example:
nodes = [
    {'parent': -1, 'tag': 'b'},
    {'parent': 0, 'tag': 'a'},
    {'parent': 0, 'tag': 'c'},
    {'parent': 1, 'tag': 'aa'},
    {'parent': 2, 'tag': 'ab'},
]
root = 0, k = 2, L = 1.
Nodes with depth at most 1 are nodes 0, 1, and 2, with tags 'b', 'a', 'c'. Sorted tags are ['a', 'b', 'c'], so the 2nd tag is 'b'.
'''

ENTRY = "suffix_automaton_kth_lex_tag_with_depth_limit"

def brute(nodes, root, k, L):
    if k < 1 or L < 0:
        return None
    if root < 0 or root >= len(nodes):
        return None
    children = [[] for _ in nodes]
    for i, node in enumerate(nodes):
        p = node['parent']
        if p == -1:
            continue
        if p < 0 or p >= len(nodes):
            return None
        children[p].append(i)
    tags = []
    stack = [(root, 0)]
    while stack:
        u, d = stack.pop()
        if d > L:
            continue
        tags.append(nodes[u]['tag'])
        for v in children[u]:
            stack.append((v, d + 1))
    tags.sort()
    if k > len(tags):
        return None
    return tags[k - 1]

def gen_small(rng):
    return [
        ([], -1, 1, 0),
        ([{'parent': -1, 'tag': 'z'}], 0, 1, 0),
        ([{'parent': -1, 'tag': 'z'}], 0, 2, 0),
        ([{'parent': -1, 'tag': 'z'}], 0, 1, 5),
        ([{'parent': -1, 'tag': 'b'}, {'parent': 0, 'tag': 'a'}], 0, 1, 1),
        ([{'parent': -1, 'tag': 'b'}, {'parent': 0, 'tag': 'a'}], 0, 2, 1),
        ([{'parent': -1, 'tag': 'b'}, {'parent': 0, 'tag': 'a'}], 0, 1, 0),
        ([{'parent': -1, 'tag': 'b'}, {'parent': 0, 'tag': 'a'}], 0, 1, 5),
        ([{'parent': -1, 'tag': 'm'}, {'parent': 0, 'tag': 'c'}, {'parent': 0, 'tag': 'a'}, {'parent': 0, 'tag': 'b'}], 0, 2, 1),
        ([{'parent': -1, 'tag': 'm'}, {'parent': 0, 'tag': 'c'}, {'parent': 0, 'tag': 'a'}, {'parent': 0, 'tag': 'b'}], 0, 3, 1),
        ([{'parent': -1, 'tag': 'm'}, {'parent': 0, 'tag': 'c'}, {'parent': 0, 'tag': 'a'}, {'parent': 0, 'tag': 'b'}], 0, 4, 1),
        ([{'parent': -1, 'tag': 'a'}, {'parent': 0, 'tag': 'a'}, {'parent': 0, 'tag': 'a'}], 0, 2, 1),
        ([{'parent': -1, 'tag': 'a'}, {'parent': 0, 'tag': 'a'}, {'parent': 0, 'tag': 'a'}], 0, 3, 1),
        ([{'parent': -1, 'tag': 'a'}, {'parent': 0, 'tag': 'a'}, {'parent': 0, 'tag': 'a'}], 0, 4, 1),
        ([{'parent': -1, 'tag': 'd'}, {'parent': 0, 'tag': 'c'}, {'parent': 1, 'tag': 'a'}], 0, 1, 2),
        ([{'parent': -1, 'tag': 'd'}, {'parent': 0, 'tag': 'c'}, {'parent': 1, 'tag': 'a'}], 0, 1, 1),
        ([{'parent': -1, 'tag': 'd'}, {'parent': 0, 'tag': 'c'}, {'parent': 1, 'tag': 'a'}], 0, 2, 2),
        ([{'parent': -1, 'tag': 'd'}, {'parent': 0, 'tag': 'c'}, {'parent': 1, 'tag': 'a'}], 0, 3, 2),
        ([{'parent': -1, 'tag': 'apple'}, {'parent': 0, 'tag': 'banana'}, {'parent': 0, 'tag': 'apple'}], 0, 2, 1),
        ([{'parent': -1, 'tag': 'apple'}, {'parent': 0, 'tag': 'banana'}, {'parent': 0, 'tag': 'apple'}], 0, 3, 1),
        ([{'parent': -1, 'tag': 'apple'}, {'parent': 0, 'tag': 'banana'}, {'parent': 0, 'tag': 'apple'}], 0, 4, 1),
        ([{'parent': -1, 'tag': 'a'}, {'parent': 0, 'tag': 'b'}, {'parent': 1, 'tag': 'a'}], 0, 1, 2),
        ([{'parent': -1, 'tag': 'a'}, {'parent': 0, 'tag': 'b'}, {'parent': 1, 'tag': 'a'}], 0, 2, 2),
        ([{'parent': -1, 'tag': 'a'}, {'parent': 0, 'tag': 'b'}, {'parent': 1, 'tag': 'a'}], 0, 3, 2),
        ([{'parent': -1, 'tag': 'a'}, {'parent': 0, 'tag': 'b'}, {'parent': 1, 'tag': 'a'}], 0, 4, 2),
        ([{'parent': -1, 'tag': 'short'}, {'parent': 0, 'tag': 'longer'}, {'parent': 1, 'tag': 'long'}], 0, 2, 2),
        ([{'parent': -1, 'tag': 'short'}, {'parent': 0, 'tag': 'longer'}, {'parent': 1, 'tag': 'long'}], 0, 1, 2),
        ([{'parent': -1, 'tag': 'short'}, {'parent': 0, 'tag': 'longer'}, {'parent': 1, 'tag': 'long'}], 0, 3, 2),
        ([{'parent': -1, 'tag': 'short'}, {'parent': 0, 'tag': 'longer'}, {'parent': 1, 'tag': 'long'}], 0, 4, 2),
        ([{'parent': -1, 'tag': 'root'}, {'parent': 0, 'tag': 'child'}], 0, 1, 0),
        ([{'parent': -1, 'tag': 'root'}, {'parent': 0, 'tag': 'child'}], 0, 1, 1),
        ([{'parent': -1, 'tag': 'root'}, {'parent': 0, 'tag': 'child'}], 0, 2, 1),
        ([{'parent': -1, 'tag': 'root'}, {'parent': 0, 'tag': 'child'}], 0, 3, 1),
    ]

def gen_large(rng):
    N = 700000
    L = 20
    results = []
    for k in (1, 2, 3):
        tags = [''.join(rng.choices('abcdefghijklmnopqrstuvwxyz', k=48)) for _ in range(N)]
        nodes = [{'parent': -1 if i == 0 else (i - 1) // 2, 'tag': tags[i]} for i in range(N)]
        results.append((nodes, 0, k, L))
    return results
