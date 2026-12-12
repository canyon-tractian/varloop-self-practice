import random

SPEC = '''
sliding_median_two_queues_batch(operations)

operations is a list of tuples. Each tuple is exactly one of:
  ('add', value, weight): add positive integer weight to value.
  ('remove', value, weight): remove positive integer weight from value; valid only if the current weight at value is at least weight.
  ('query', kind): ask for a representative of the current multiset.

kind is 0 for 'median' or 1 for 'alternate'.

Return a list containing the answer to each query operation, in the order the queries appear.

For the current multiset, let W be the sum of all weights. Define value_at_rank(r) as the smallest value whose cumulative weight over sorted unique values is at least r.
  If W == 0, both median and alternate are None.
  If W is odd, median = value_at_rank((W + 1) // 2), and alternate = median.
  If W is even, median = value_at_rank(W // 2), and alternate = value_at_rank(W // 2 + 1).

Values are integers in [-1000000000, 1000000000]. Weights are positive integers. len(operations) <= 200000, the number of distinct values is at most 200000, and the total weight is at most 1000000000. A solution must handle the largest sizes in about one second.

Worked example:
operations = [('add', 5, 1), ('add', 1, 2), ('add', 9, 2), ('query', 0), ('query', 1), ('remove', 1, 1), ('query', 0), ('query', 1)]
Initial weights are {1: 2, 5: 1, 9: 2}, so W = 5 and the median rank is 3. Cumulative weights are 2 at value 1 and 3 at value 5, so median = 5 and alternate = 5.
After removing 1 from value 1, weights are {1: 1, 5: 1, 9: 2}, so W = 4. The lower middle rank is 2, giving median = 5; the alternate rank is 3, giving alternate = 9.
Return [5, 5, 5, 9].
'''

ENTRY = "sliding_median_two_queues_batch"


def brute(operations):
    weights = {}
    answers = []
    for op in operations:
        if op[0] == 'add':
            _, value, weight = op
            weights[value] = weights.get(value, 0) + weight
        elif op[0] == 'remove':
            _, value, weight = op
            weights[value] = weights.get(value, 0) - weight
            if weights[value] == 0:
                del weights[value]
        elif op[0] == 'query':
            kind = op[1]
            total = sum(weights.values())
            if total == 0:
                answers.append(None)
                continue
            items = sorted(weights.items())
            if total % 2 == 1:
                rank = (total + 1) // 2
                cum = 0
                med = None
                for value, weight in items:
                    cum += weight
                    if cum >= rank:
                        med = value
                        break
                answers.append(med)
            else:
                lower = total // 2
                upper = total // 2 + 1
                cum = 0
                med = None
                alt = None
                for value, weight in items:
                    cum += weight
                    if med is None and cum >= lower:
                        med = value
                    if alt is None and cum >= upper:
                        alt = value
                        break
                answers.append(med if kind == 0 else alt)
    return answers


def gen_small(rng):
    cases = []
    cases.append([])
    cases.append([('add', 7, 3), ('query', 0), ('query', 1)])
    cases.append([('add', 7, 3), ('remove', 7, 3), ('query', 0), ('query', 1)])
    cases.append([('add', 1, 2), ('add', 2, 2), ('query', 0), ('query', 1)])
    cases.append([('add', 1, 1), ('add', 2, 1), ('add', 3, 1), ('query', 0), ('query', 1)])
    cases.append([('add', -10 ** 9, 5), ('add', 10 ** 9, 5), ('query', 0), ('query', 1)])
    cases.append([('add', 5, 1), ('add', 5, 2), ('query', 0), ('query', 1)])
    cases.append([('add', 4, 2), ('add', 8, 2), ('add', 6, 1), ('query', 0), ('query', 1)])
    cases.append([('add', 10, 1), ('add', 20, 1), ('add', 30, 1), ('add', 40, 1), ('query', 0), ('query', 1)])
    cases.append([('add', 1, 1), ('add', 2, 1), ('add', 3, 1), ('add', 4, 1), ('add', 5, 1), ('query', 0), ('query', 1)])
    for _ in range(20):
        weights = {}
        ops = []
        for _ in range(rng.randint(1, 18)):
            if weights and rng.random() < 0.35:
                value = rng.choice(list(weights.keys()))
                current = weights.get(value, 0)
                if current > 0:
                    weight = rng.randint(1, current)
                    weights[value] = current - weight
                    if weights[value] == 0:
                        del weights[value]
                    ops.append(('remove', value, weight))
                    continue
            value = rng.randint(-20, 20)
            weight = rng.randint(1, 3)
            weights[value] = weights.get(value, 0) + weight
            ops.append(('add', value, weight))
        for _ in range(rng.randint(1, 4)):
            ops.append(('query', rng.randint(0, 1)))
        cases.append(ops)
    return [(ops,) for ops in cases]


def gen_large(rng):
    cases = []
    keys = list(range(1, 20001))
    for _ in range(3):
        weights = {}
        ops = []
        for _ in range(200000):
            r = rng.random()
            if r < 0.18:
                ops.append(('query', rng.randint(0, 1)))
            elif r < 0.78:
                value = rng.choice(keys)
                weight = rng.randint(1, 5)
                weights[value] = weights.get(value, 0) + weight
                ops.append(('add', value, weight))
            else:
                value = rng.choice(keys)
                current = weights.get(value, 0)
                if current > 0:
                    weight = rng.randint(1, current)
                    weights[value] = current - weight
                    if weights[value] == 0:
                        del weights[value]
                    ops.append(('remove', value, weight))
                else:
                    weight = rng.randint(1, 5)
                    weights[value] = weights.get(value, 0) + weight
                    ops.append(('add', value, weight))
        cases.append((ops,))
    return cases
