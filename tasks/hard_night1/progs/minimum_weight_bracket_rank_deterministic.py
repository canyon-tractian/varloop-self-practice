SPEC = '''
minimum_weight_bracket_rank_deterministic(s, weights, queries) -> list[int]

s is a string over the bracket alphabet "([{)]}". weights is a list of nonnegative integers of length len(s); weights[i] is the cost of deleting bracket i. queries is a list of [l, r] pairs, where 0 <= l <= r < len(s); each pair denotes a 0-based inclusive substring s[l:r+1].

A substring is balanced after some brackets are deleted iff the remaining sequence is accepted by a stack: an opening bracket is pushed, a closing bracket is accepted only when it matches the top of the stack, and the stack is empty at the end. Bracket types match only the same type.

Return a list of integers, one per query in the same order, giving the minimum total weight of brackets that must be deleted so that the queried substring becomes balanced. If s is empty, return [].

Limits: 0 <= len(s) <= 200000, 0 <= len(queries) <= 200000, 0 <= weights[i] <= 10^9. The solution must handle the largest sizes in about a second.

Worked example:
s = "([)]"
weights = [5, 1, 2, 3]
queries = [[0, 3]]
returns [4]
because keeping positions 0 and 2 gives the balanced subsequence "()" with kept weight 7, while the total weight is 11, so the minimum deletion weight is 11 - 7 = 4.
'''

ENTRY = "minimum_weight_bracket_rank_deterministic"

def brute(s, weights, queries):
    n = len(s)
    match = {')': '(', ']': '[', '}': '{'}
    opens = set('([{')

    def balanced_seq(seq):
        stack = []
        for ch in seq:
            if ch in opens:
                stack.append(ch)
            else:
                if not stack or stack[-1] != match[ch]:
                    return False
                stack.pop()
        return not stack

    answers = []
    for query in queries:
        l, r = query
        idxs = list(range(l, r + 1))
        total = sum(weights[i] for i in idxs)
        best = 0
        m = len(idxs)
        for mask in range(1, (1 << m) + 1):
            kept = [idxs[j] for j in range(m) if ((mask >> j) & 1)]
            if balanced_seq([s[i] for i in kept]):
                w = sum(weights[i] for i in kept)
                if w > best:
                    best = w
        answers.append(total - best)
    return answers

def gen_small(rng):
    cases = [
        ("", [], []),
        ("(", [0], [[0, 0]]),
        ("()", [0, 0], [[0, 1]]),
        ("([)]", [5, 1, 2, 3], [[0, 3]]),
        ("([])", [1, 2, 3, 4], [[0, 3]]),
        (")(", [7, 8], [[0, 1]]),
        ("((()))", [1, 2, 3, 4, 5, 6], [[0, 5]]),
        ("([)]", [0, 0, 0, 0], [[0, 3]]),
        ("((((", [1, 2, 3, 4], [[0, 3]]),
        ("))))", [1, 2, 3, 4], [[0, 3]]),
        ("([{])}", [1, 2, 3, 4, 5, 6], [[0, 5]]),
        ("([[)]])", [1, 2, 3, 4, 5, 6], [[0, 5]]),
        ("(())()", [1, 2, 3, 4, 5, 6], [[0, 5], [0, 3], [3, 5]]),
        ("([)]", [9, 9, 9, 9], [[0, 3], [0, 1], [2, 3]]),
        ("{[(])}", [1, 2, 3, 4, 5, 6], [[0, 5]]),
        ("((((((((", [1] * 8, [[0, 7]]),
        ("))))))))", [1] * 8, [[0, 7]]),
        ("([{)]}", [1, 2, 3, 4, 5, 6], [[0, 5]]),
        ("([{])}", [1, 2, 3, 4, 5, 6], [[0, 5]]),
        ("([)]", [0, 1, 2, 3], [[0, 3], [0, 2], [1, 3]]),
    ]
    while len(cases) < 28:
        n = rng.randint(0, 7)
        s = ''.join(rng.choice('([{)]}') for _ in range(n))
        weights = [rng.randint(0, 5) for _ in range(n)]
        queries = []
        if n > 0:
            for _ in range(rng.randint(0, 3)):
                l = rng.randint(0, n - 1)
                r = rng.randint(l, n - 1)
                queries.append([l, r])
        cases.append((s, weights, queries))
    return cases

def gen_large(rng):
    n = 200000
    q = 200000

    s1 = ''.join(rng.choice('([{)]}') for _ in range(n))
    w1 = [rng.randint(0, 10 ** 9) for _ in range(n)]
    queries1 = []
    for _ in range(q):
        l = rng.randint(0, n - 1)
        r = rng.randint(l, n - 1)
        queries1.append([l, r])

    s2 = '(' * 100000 + ')' * 100000
    w2 = [0, 1] * 100000
    queries2 = []
    for _ in range(q):
        l = rng.randint(0, n - 1)
        r = rng.randint(l, n - 1)
        queries2.append([l, r])

    s3 = ('([{)]}' * 33333 + '([')
    w3 = [rng.randint(0, 10 ** 9) for _ in range(n)]
    queries3 = []
    for _ in range(q):
        l = rng.randint(0, n - 1)
        r = rng.randint(l, n - 1)
        queries3.append([l, r])

    return [(s1, w1, queries1), (s2, w2, queries2), (s3, w3, queries3)]
