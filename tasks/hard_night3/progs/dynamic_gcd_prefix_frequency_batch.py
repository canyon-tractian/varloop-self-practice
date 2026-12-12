import math

SPEC = '''
dynamic_gcd_prefix_frequency_batch(arr, ops)

Given a dynamic array `arr` of n positive integers and a list of operations `ops`,
answer every query operation and return a list of integers.

Definitions:
- For i = 1..n, the i-th prefix gcd is p_i = gcd(arr[0], arr[1], ..., arr[i-1]).
- An operation is either:
  - ('set', i, x): set arr[i] = x.
  - ('query', L, R, T): count the indices i with L <= i <= R such that p_i < T.
- Return a list containing the answer to each query operation, in the order the
  query operations appear in `ops`.
- Updates persist across later operations.
- gcd is the standard positive integer greatest common divisor.
- All array values and thresholds are positive integers.

Input size limits:
- 0 <= n <= 1200.
- 0 <= len(ops) <= 2500.
- For set: 0 <= i < n and 1 <= x <= 1000000000.
- For query: 1 <= L <= R <= n and 1 <= T <= 1000000001.
- The solution must handle the largest inputs in about one second.

Worked example:
arr = [12, 18, 30]
ops = [('query', 1, 3, 10), ('set', 0, 6), ('query', 1, 3, 10)]
Prefix gcds before the update are p_1 = 12, p_2 = gcd(12, 18) = 6,
p_3 = gcd(12, 18, 30) = 6.
First query counts p_i < 10: p_2 and p_3, so answer 2.
After setting arr[0] = 6, p_1 = 6, p_2 = gcd(6, 18) = 6,
p_3 = gcd(6, 18, 30) = 6.
Second query counts all three prefix gcds below 10, so answer 3.
Return [2, 3].
'''

ENTRY = "dynamic_gcd_prefix_frequency_batch"

def brute(arr, ops):
    a = list(arr)
    n = len(a)
    answers = []
    for op in ops:
        if op[0] == 'set':
            _, i, x = op
            a[i] = x
        elif op[0] == 'query':
            _, L, R, T = op
            count = 0
            for i in range(1, n + 1):
                if L <= i <= R:
                    p = 0
                    for j in range(i):
                        p = math.gcd(p, a[j])
                    if p < T:
                        count += 1
            answers.append(count)
    return answers

def gen_small(rng):
    cases = [
        ([], []),
        ([7], []),
        ([7], [('query', 1, 1, 8)]),
        ([7], [('query', 1, 1, 7)]),
        ([7], [('query', 1, 1, 6)]),
        ([12, 18, 30], [('query', 1, 3, 10)]),
        ([12, 18, 30], [('query', 1, 3, 6)]),
        ([12, 18, 30], [('query', 1, 3, 7)]),
        ([5, 10, 15, 20], [('query', 1, 4, 6)]),
        ([5, 10, 15, 20], [('query', 2, 3, 6)]),
        ([1000000000, 1000000000], [('query', 1, 2, 1000000001)]),
        ([1000000000, 1000000000], [('query', 1, 2, 1000000000)]),
        ([1, 2, 3, 4, 5], [('set', 0, 100), ('query', 1, 5, 100)]),
        ([1, 2, 3, 4, 5], [('set', 0, 100), ('query', 1, 5, 101)]),
        ([9, 6, 15], [('set', 1, 9), ('query', 1, 3, 10)]),
        ([9, 6, 15], [('set', 1, 9), ('query', 1, 3, 9)]),
        ([4, 8, 12, 16], [('query', 1, 4, 5), ('query', 2, 4, 5)]),
        ([2, 4, 6, 8, 10], [('query', 1, 5, 3)]),
        ([2, 4, 6, 8, 10], [('query', 1, 5, 2)]),
        ([6, 9, 12], [('query', 1, 3, 7), ('set', 2, 18), ('query', 1, 3, 7)]),
    ]
    while len(cases) < 25:
        n = rng.randint(1, 6)
        arr = [rng.randint(1, 30) for _ in range(n)]
        ops = []
        for _ in range(rng.randint(0, 8)):
            if rng.random() < 0.35:
                ops.append(('set', rng.randint(0, n - 1), rng.randint(1, 30)))
            else:
                L = rng.randint(1, n)
                R = rng.randint(L, n)
                ops.append(('query', L, R, rng.randint(1, 40)))
        cases.append((arr, ops))
    return cases

def gen_large(rng):
    cases = []
    n = 1200
    m = 2500
    for _ in range(3):
        arr = [rng.randint(1, 1000) for _ in range(n)]
        ops = []
        for _ in range(m):
            if rng.random() < 0.35:
                ops.append(('set', rng.randint(0, n - 1), rng.randint(1, 1000000000)))
            else:
                L = rng.randint(1, n)
                R = rng.randint(L, n)
                ops.append(('query', L, R, rng.randint(1, 100)))
        if not any(op[0] == 'query' for op in ops):
            ops.append(('query', 1, n, 1))
        cases.append((arr, ops))
    return cases
