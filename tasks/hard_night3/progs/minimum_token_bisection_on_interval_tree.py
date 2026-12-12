SPEC = '''
minimum_token_bisection_on_interval_tree(nodes)

nodes is a list of node dictionaries in id order. Node i has keys:
- "id": i
- "lo": integer interval left endpoint
- "hi": integer interval right endpoint
- "weight": nonnegative integer token weight
- "left": id of left child, or None
- "right": id of right child, or None

The root is node 0. Every child interval is contained in its parent interval. A cut is a non-root node v. It creates two rooted subproblems: the subtree rooted at v, and the original tree with the subtree rooted at v removed. The token count of a rooted subproblem is the sum of weights in it.

Return the minimum possible value of max(token_count(subtree v), total_weight - token_count(subtree v)) over all valid cuts v. If nodes is empty, return 0. If the tree has one node, return its weight.

Input size limits: up to 50000 nodes, weights up to 10**9, integer intervals. The solution must handle the largest cases in about one second.

Worked example: nodes are root id 0 with interval [0, 10], weight 0, left child id 1 and right child id 2; node 1 has interval [0, 5], weight 5; node 2 has interval [5, 10], weight 5. Total weight is 10. Cutting at node 1 gives max(5, 5) = 5, and cutting at node 2 also gives max(5, 5) = 5, so the return value is 5.
'''

ENTRY = "minimum_token_bisection_on_interval_tree"

def brute(nodes):
    if not nodes:
        return 0
    total = sum(node["weight"] for node in nodes)

    def subtree_weight(start):
        acc = 0
        stack = [start]
        while stack:
            i = stack.pop()
            acc += nodes[i]["weight"]
            for child in (nodes[i]["left"], nodes[i]["right"]):
                if child is not None:
                    stack.append(child)
        return acc

    best = total
    for i in range(1, len(nodes)):
        w = subtree_weight(i)
        best = min(best, max(w, total - w))
    return best

def gen_small(rng):
    cases = []
    cases.append(([],))
    cases.append(([{"id": 0, "lo": 0, "hi": 10, "weight": 5, "left": None, "right": None}],))
    cases.append(([
        {"id": 0, "lo": 0, "hi": 10, "weight": 10, "left": 1, "right": None},
        {"id": 1, "lo": 0, "hi": 5, "weight": 3, "left": None, "right": None},
    ],))
    cases.append(([
        {"id": 0, "lo": 0, "hi": 10, "weight": 1, "left": 1, "right": None},
        {"id": 1, "lo": 0, "hi": 5, "weight": 9, "left": None, "right": None},
    ],))
    cases.append(([
        {"id": 0, "lo": 0, "hi": 10, "weight": 0, "left": 1, "right": 2},
        {"id": 1, "lo": 0, "hi": 5, "weight": 5, "left": None, "right": None},
        {"id": 2, "lo": 5, "hi": 10, "weight": 5, "left": None, "right": None},
    ],))
    cases.append(([
        {"id": 0, "lo": 0, "hi": 10, "weight": 1, "left": 1, "right": None},
        {"id": 1, "lo": 1, "hi": 10, "weight": 2, "left": 2, "right": None},
        {"id": 2, "lo": 2, "hi": 10, "weight": 3, "left": None, "right": None},
    ],))
    cases.append(([
        {"id": 0, "lo": 0, "hi": 10, "weight": 100, "left": 1, "right": 2},
        {"id": 1, "lo": 0, "hi": 5, "weight": 1, "left": None, "right": None},
        {"id": 2, "lo": 5, "hi": 10, "weight": 1, "left": None, "right": None},
    ],))
    cases.append(([
        {"id": 0, "lo": 0, "hi": 10, "weight": 0, "left": 1, "right": 2},
        {"id": 1, "lo": 0, "hi": 5, "weight": 7, "left": None, "right": None},
        {"id": 2, "lo": 5, "hi": 10, "weight": 7, "left": None, "right": None},
    ],))
    cases.append(([
        {"id": 0, "lo": 0, "hi": 10, "weight": 0, "left": 1, "right": 2},
        {"id": 1, "lo": 0, "hi": 5, "weight": 10 ** 9, "left": None, "right": None},
        {"id": 2, "lo": 5, "hi": 10, "weight": 10 ** 9, "left": None, "right": None},
    ],))
    cases.append(([
        {"id": 0, "lo": 0, "hi": 10, "weight": 0, "left": 1, "right": None},
        {"id": 1, "lo": 1, "hi": 10, "weight": 0, "left": 2, "right": None},
        {"id": 2, "lo": 2, "hi": 10, "weight": 0, "left": 3, "right": None},
        {"id": 3, "lo": 3, "hi": 10, "weight": 0, "left": None, "right": None},
    ],))
    cases.append(([
        {"id": 0, "lo": 0, "hi": 10, "weight": 0, "left": 1, "right": 2},
        {"id": 1, "lo": 0, "hi": 5, "weight": 4, "left": None, "right": None},
        {"id": 2, "lo": 5, "hi": 10, "weight": 6, "left": None, "right": None},
    ],))
    cases.append(([
        {"id": 0, "lo": 0, "hi": 10, "weight": 2, "left": 1, "right": 2},
        {"id": 1, "lo": 0, "hi": 5, "weight": 3, "left": None, "right": None},
        {"id": 2, "lo": 5, "hi": 10, "weight": 5, "left": None, "right": None},
    ],))

    while len(cases) < 30:
        n = rng.randint(1, 12)
        nodes = [None] * n
        nodes[0] = {"id": 0, "lo": 0, "hi": n - 1, "weight": rng.randint(0, 20), "left": None, "right": None}
        next_id = 1
        i = 0
        while i < n and next_id < n:
            node = nodes[i]
            if node["left"] is None and next_id < n:
                cid = next_id
                next_id += 1
                nodes[cid] = {"id": cid, "lo": cid, "hi": n - 1, "weight": rng.randint(0, 20), "left": None, "right": None}
                node["left"] = cid
            if node["right"] is None and next_id < n:
                cid = next_id
                next_id += 1
                nodes[cid] = {"id": cid, "lo": cid, "hi": n - 1, "weight": rng.randint(0, 20), "left": None, "right": None}
                node["right"] = cid
            i += 1
        cases.append((nodes,))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        n = 50000
        nodes = [None] * n
        for i in range(n):
            left = i + 1 if i + 1 < n else None
            nodes[i] = {"id": i, "lo": i, "hi": n - 1, "weight": rng.randint(1, 1000), "left": left, "right": None}
        cases.append((nodes,))
    return cases
