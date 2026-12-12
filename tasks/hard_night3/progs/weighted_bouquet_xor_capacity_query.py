import itertools

SPEC = '''
weighted_bouquet_xor_capacity_query(bits, caps, groups)

You are given `bits`, a list `caps` of length `2 ** bits`, and a list `groups`.

- Slot `v` (`0 <= v < 2 ** bits`) has capacity `caps[v]`.
- Each group is a tuple `(weight, target, demand)`:
  - `weight` is a positive integer,
  - `target` is an integer in `[0, 2 ** bits - 1]`,
  - `demand` is a nonnegative integer.
- For each group, choose `demand` slots, with repetition allowed up to slot capacity, to form its bouquet.
- The xor of a chosen slot `v` against the group target is `v ^ target`.
- The cost of one item assigned to slot `v` in a group is `weight * (v ^ target)`.
- The total cost is the sum over all groups and all assigned items.
- Capacity constraint: for every slot `v`, the total number of items assigned to `v` across all groups is at most `caps[v]`.
- Inputs are always feasible.

Return a tuple `(assignment, min_cost)`:

- `assignment` is a list of length `len(groups)`.
- `assignment[j]` is a list of length `groups[j][2]`, containing the slot value assigned to each item of group `j`.
- `min_cost` is the minimum possible total cost.
- If several assignments attain the minimum cost, any of them is accepted.

Input size limits:

- `0 <= bits <= 6`, so at most `64` slots.
- `len(caps) == 2 ** bits`.
- `0 <= caps[v] <= 120`.
- `0 <= len(groups) <= 24`.
- `1 <= weight <= 50`.
- `0 <= target < 2 ** bits`.
- `0 <= demand <= 60`.
- The sum of all demands is at most the sum of all capacities.

Worked example:

`weighted_bouquet_xor_capacity_query(1, [2, 1], [(3, 1, 2)])`

returns `([[1, 0]], 3)`.

Reason: slot `1` has capacity `1` and cost `3 * (1 ^ 1) = 0`; slot `0` has capacity `2` and cost `3 * (0 ^ 1) = 3`. Assigning one item to slot `1` and one item to slot `0` satisfies capacity and costs `0 + 3 = 3`.
'''

ENTRY = "weighted_bouquet_xor_capacity_query"

def brute(bits, caps, groups):
    slots = 1 << bits
    per_group = []
    for weight, target, demand in groups:
        per_group.append(list(itertools.product(range(slots), repeat=demand)))

    best_cost = None
    best_assignment = None

    for choice in itertools.product(*per_group):
        used = [0] * slots
        cost = 0
        ok = True
        for (weight, target, demand), assignment in zip(groups, choice):
            for v in assignment:
                used[v] += 1
                if used[v] > caps[v]:
                    ok = False
                    break
                cost += weight * (v ^ target)
            if not ok:
                break
        if not ok:
            continue
        candidate = [list(assignment) for assignment in choice]
        if best_cost is None or cost < best_cost:
            best_cost = cost
            best_assignment = candidate

    if best_assignment is None:
        return None, None
    return best_assignment, best_cost

def gen_small(rng):
    cases = [
        (0, [3], []),
        (0, [0], [(1, 0, 0)]),
        (1, [1, 0], [(1, 0, 1)]),
        (1, [0, 1], [(1, 0, 1)]),
        (1, [1, 1], [(1, 1, 2)]),
        (2, [1, 1, 1, 1], [(1, 0, 2)]),
        (2, [2, 0, 0, 0], [(5, 3, 2)]),
        (2, [1, 1, 1, 1], [(2, 1, 1), (3, 2, 1)]),
        (2, [1, 1, 1, 1], [(1, 3, 1), (1, 3, 1)]),
        (2, [1, 1, 1, 1], [(1, 0, 3)]),
        (2, [0, 0, 0, 1], [(1, 0, 1)]),
        (1, [2, 2], [(1, 0, 3)]),
        (1, [1, 2], [(4, 1, 2)]),
        (2, [1, 1, 1, 1], [(1, 1, 1), (1, 1, 1)]),
        (2, [1, 1, 1, 1], [(1, 2, 1), (1, 2, 1)]),
        (2, [1, 1, 1, 1], [(1, 3, 1), (1, 3, 1)]),
        (2, [1, 1, 1, 1], [(1, 0, 1), (1, 1, 1), (1, 2, 1), (1, 3, 1)]),
        (2, [2, 2, 2, 2], [(1, 0, 5)]),
        (2, [2, 2, 2, 2], [(1, 0, 5), (1, 1, 1)]),
        (1, [3, 3], [(2, 1, 4)]),
        (2, [1, 1, 1, 1], [(1, 0, 1), (1, 0, 1), (1, 0, 1), (1, 0, 1)]),
        (2, [1, 1, 1, 1], [(1, 3, 1), (1, 3, 1), (1, 3, 1), (1, 3, 1)]),
    ]

    for _ in range(8):
        bits = rng.randint(0, 2)
        slots = 1 << bits
        caps = [rng.randint(0, 2) for _ in range(slots)]
        groups = []
        for _ in range(rng.randint(0, 2)):
            weight = rng.randint(1, 5)
            target = rng.randint(0, slots - 1)
            demand = rng.randint(0, 1)
            groups.append((weight, target, demand))
        total = sum(group[2] for group in groups)
        if total > sum(caps):
            caps[0] += total - sum(caps)
        cases.append((bits, caps, groups))

    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        bits = 6
        slots = 1 << bits
        caps = [rng.randint(20, 120) for _ in range(slots)]
        groups = []
        for _ in range(24):
            weight = rng.randint(1, 50)
            target = rng.randint(0, slots - 1)
            demand = rng.randint(1, 60)
            groups.append((weight, target, demand))
        cases.append((bits, caps, groups))
    return cases
