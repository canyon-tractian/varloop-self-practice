```python
import itertools

SPEC = '''
sort_array_xor_convolution_min_weight(a, b, q, budget)

Inputs:
- a: list of nonnegative integers, nondecreasing.
- b: list of nonnegative integers, nondecreasing.
- q: nonnegative integer.
- budget: one of 0, 1, or 2.

For each i in range(len(a)), let X_i = a[:i + 1].
The xor-convolution weight for i is the minimum value y in b such that there exists a subset S of X_i with |S| <= budget and

    y == q xor (xor of the elements of S).

The xor of the empty subset is 0. If no such y exists, the entry for i is None.

Return a list of length len(a), one entry per i.

Rules:
- a and b are nondecreasing.
- All integers are nonnegative.
- budget is at most 2.
- len(a) and len(b) may be as large as 5000.
- q and the array values may be as large as 2**64 - 1.
- The solution must handle the largest allowed sizes in about a second.

Worked example:
a = [1, 2, 4]
b = [5, 6, 7]
q = 1
budget = 2

Returns [None, None, 5].
For i = 2, the subset {4} has size 1 and xor 4, so y = 1 xor 4 = 5, which is in b. No smaller y in b is achievable.
'''

ENTRY = "sort_array_xor_convolution_min_weight"

def brute(a, b, q, budget):
    b_set = set(b)
    result = []
    for i in range(len(a)):
        x_i = a[:i + 1]
        best = None
        for size in range(0, budget + 1):
            for subset in itertools.combinations(x_i, size):
                xor_value = 0
                for value in subset:
                    xor_value ^= value
                y = q ^ xor_value
                if y in b_set:
                    if best is None or y < best:
                        best = y
        result.append(best)
    return result

def gen_small(rng):
    tuples = [
        ([], [], 0, 0),
        ([], [1, 2], 3, 2),
        ([5], [], 5, 2),
        ([5], [0], 5, 0),
        ([5], [5], 0, 1),
        ([3, 3], [0], 7, 2),
        ([1, 2, 3], [1, 2, 3, 4], 1, 2),
        ([0, 0, 1], [1], 1, 2),
        ([7, 7, 7], [0, 7], 7, 2),
        ([1, 2, 4], [7], 7, 2),
        ([1, 2, 4], [7], 7, 0),
        ([1, 2, 4], [5, 6, 7], 1, 2),
        ([9, 9, 9, 9], [9], 9, 2),
        ([2, 4, 8, 16], [30], 30, 2),
    ]
    for _ in range(35):
        n = rng.randint(0, 5)
        m = rng.randint(0, 5)
        budget = rng.randint(0, 2)
        a = sorted(rng.randint(0, 15) for _ in range(n))
        b = sorted(rng.randint(0, 15) for _ in range(m))
        q = rng.randint(0, 15)
        tuples.append((a, b, q, budget))
    return tuples

def gen_large(rng):
    tuples = []
