SPEC = '''
stable_stack_prefix_depth_xor(a, queries)

You are given an integer list `a` and a list `queries` of valid suffix start indices.

Process a suffix left-to-right with a stable monotonic stack:
- Start with an empty stack.
- For each value `x` in the suffix, pop stack tops that are strictly greater than `x`. Equal tops are kept.
- Push `x`.

The depth of a suffix is the number of elements in the stack after the last element of that suffix has been pushed.

For each query index `i`, compute depth(i) for the suffix `a[i:]`. Return the XOR of depth(i) over all query indices. Queries may repeat; repeated indices are XORed again.

Input limits:
- `0 <= len(a) <= 200000`
- `0 <= len(queries) <= 200000`
- every query index is in `[0, len(a) - 1]`
- values in `a` are integers from `-10**9` to `10**9`
- the solution must handle the largest inputs in about one second

Return value: a Python integer.

Worked example:
stable_stack_prefix_depth_xor([3, 1, 2, 1], [0, 2]) == 3
because depth(0) == 2, depth(2) == 1, and 2 ^ 1 == 3.
'''

ENTRY = "stable_stack_prefix_depth_xor"

def brute(a, queries):
    def depth(i):
        stack = []
        for x in a[i:]:
            while stack and stack[-1] > x:
                stack.pop()
            stack.append(x)
        return len(stack)

    ans = 0
    for i in queries:
        ans ^= depth(i)
    return ans

def gen_small(rng):
    cases = [
        ([], []),
        ([7], [0]),
        ([7], [0, 0]),
        ([1, 1, 1], [0, 1, 2, 0]),
        ([3, 2, 1], [0, 1, 2]),
        ([1, 2, 3], [0, 1, 2]),
        ([2, 2, 1, 1], [0, 1, 2, 3]),
        ([10**9, -10**9, 10**9], [0, 1, 2]),
        ([-10**9, -10**9], [0, 1]),
        ([5, 5, 5, 5], [0, 1, 2, 3, 0]),
        ([4, 1, 3, 2], [0, 1, 2, 3]),
        ([1, 1, 2, 2, 3, 3], [0, 2, 4]),
    ]
    while len(cases) < 32:
        n = rng.randint(0, 7)
        a = [rng.randint(-5, 5) for _ in range(n)]
        m = rng.randint(0, 5)
        queries = [rng.randrange(n) for _ in range(m)] if n else []
        cases.append((a, queries))
    return cases

def gen_large(rng):
    n = 200000
    q = list(range(n))
    a1 = list(range(n))
    a2 = list(range(n, -1, -1))
    a3 = [rng.randint(-10**9, 10**9) for _ in range(n)]
    return [(a1, q), (a2, q.copy()), (a3, q.copy())]
