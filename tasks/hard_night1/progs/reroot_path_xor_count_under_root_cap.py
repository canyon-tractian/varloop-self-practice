SPEC = '''reroot_path_xor_count_under_root_cap: Given a rooted tree, integer node values, and a cap K, answer for each node the count of path nodes reachable from it whose xor includes node v xor root xor <= K.

Signature: reroot_path_xor_count_under_root_cap(parent, values, K)

Input rules:
- parent is a list of length n. parent[0] == -1. For i >= 1, parent[i] is the parent of i and parent[i] < i. The tree is rooted at node 0.
- values has length n. K is a nonnegative integer.
- 0 <= values[i] <= 2047 and 0 <= K <= 2047.
- 0 <= n <= 20000.
- Return a list ans of length n.

Definitions:
- Let y[i] be the xor of values along the path from the root to node i, including values[i]. So y[0] = values[0], and y[i] = y[parent[i]] xor values[i].
- For each node v, consider every node u in the subtree of v, including v itself.
- The xor of values along the path from v to u is y[u] xor y[v].
- ans[v] is the number of such u for which y[u] xor y[v] <= K.

Edge cases:
- Empty tree: return [].
- Single node: return [1].

Worked example:
parent = [-1, 0, 0, 2]
values = [1, 2, 3, 4]
K = 2
Then y = [1, 3, 2, 6].
Subtree(0) = {0,1,2,3}; nodes u with y[u] xor y[0] <= 2 are u = 0 and u = 1, so ans[0] = 2.
Subtree(1) = {1}; ans[1] = 1.
Subtree(2) = {2,3}; only u = 2 satisfies y[u] xor y[2] <= 2, so ans[2] = 1.
Subtree(3) = {3}; ans[3] = 1.
Return [2, 1, 1, 1].

Limits: n may be as large as 20000, values and K are 11-bit integers, and a correct solution must handle the largest cases in about one second.
'''

ENTRY = "reroot_path_xor_count_under_root_cap"

def brute(parent, values, K):
    n = len(parent)
    if n == 0:
        return []
    children = [[] for _ in range(n)]
    for i in range(1, n):
        children[parent[i]].append(i)

    y = [0] * n
    order = []
    stack = [0]
    while stack:
        u = stack.pop()
        order.append(u)
        for v in children[u]:
            stack.append(v)
    for u in order:
        if u == 0:
            y[u] = values[u]
        else:
            y[u] = y[parent[u]] ^ values[u]

    subtree = [[] for _ in range(n)]
    for u in reversed(order):
        subtree[u] = [u]
        for v in children[u]:
            subtree[u].extend(subtree[v])

    ans = []
    for v in range(n):
        yv = y[v]
        cnt = 0
        for u in subtree[v]:
            if (y[u] ^ yv) <= K:
                cnt += 1
        ans.append(cnt)
    return ans

def gen_small(rng):
    cases = [
        ([], [], 0),
        ([-1], [0], 0),
        ([-1], [2047], 2047),
        ([-1, 0], [1, 2], 0),
        ([-1, 0], [1, 2], 3),
        ([-1, 0, 0], [1, 2, 3], 1),
        ([-1, 0, 1], [5, 7, 9], 2),
        ([-1, 0, 1, 2], [1, 2, 4, 8], 3),
        ([-1, 0, 0, 1, 1], [0, 1, 2, 3, 4], 7),
        ([-1, 0, 0, 1, 1], [2047, 2047, 2047, 2047, 2047], 2047),
        ([-1, 0, 0, 1, 1], [2047, 0, 2047, 0, 2047], 2047),
        ([-1, 0, 0, 1, 1], [0, 2047, 0, 2047, 0], 0),
        ([-1, 0, 0, 1, 1], [1, 2, 4, 8, 16], 15),
        ([-1, 0, 0, 1, 1], [1, 2, 4, 8, 16], 16),
        ([-1, 0, 0, 1, 1], [1, 2, 4, 8, 16], 31),
    ]
    for _ in range(15):
        n = rng.randint(1, 6)
        parent = [-1]
        for i in range(1, n):
            parent.append(rng.randrange(i))
        values = [rng.randrange(0, 8) for _ in range(n)]
        K = rng.randrange(0, 8)
        cases.append((parent, values, K))
    return cases

def gen_large(rng):
    cases = []
    n = 20000
    for _ in range(3):
        parent = [-1]
        for i in range(1, n):
            parent.append(rng.randrange(i))
        values = [rng.randrange(0, 2048) for _ in range(n)]
        K = rng.randrange(0, 2048)
        cases.append((parent, values, K))
    return cases
