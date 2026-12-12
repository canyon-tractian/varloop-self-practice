import heapq

SPEC = '''
minimum_work_to_make_slope_sequence_monotone(slopes)

You are given a list `slopes` of integers. A sequence is monotone when every adjacent pair satisfies `slopes[i] <= slopes[i + 1]`.

You may perform the following operation on any adjacent pair `i` and `i + 1`, where `i` is from `0` to `len(slopes) - 2`:

- If `slopes[i] > slopes[i + 1]`, decrement `slopes[i]` by 1, increment `slopes[i + 1]` by 1, and pay 1 unit of work.
- Otherwise the operation is not allowed on that pair.

Repeat operations until the sequence is monotone. Return the minimum total work required.

Input size limits:
- `0 <= len(slopes) <= 2000`
- `-10**9 <= slopes[i] <= 10**9`
- The solution must handle the largest inputs in about one second.

Worked example:
- Input: `[3, 1, 2]`
- One operation on the first adjacent pair changes it to `[2, 2, 2]`, which is monotone.
- Zero operations are impossible because the input is not monotone.
- Return: `1`
'''

ENTRY = "minimum_work_to_make_slope_sequence_monotone"

def brute(slopes):
    start = tuple(slopes)
    if len(start) <= 1:
        return 0
    dist = {start: 0}
    pq = [(0, start)]
    while pq:
        cost, state = heapq.heappop(pq)
        if cost != dist.get(state):
            continue
        if all(state[i] <= state[i + 1] for i in range(len(state) - 1)):
            return cost
        for i in range(len(state) - 1):
            if state[i] > state[i + 1]:
                lst = list(state)
                lst[i] -= 1
                lst[i + 1] += 1
                nxt = tuple(lst)
                ncost = cost + 1
                if ncost < dist.get(nxt, float("inf")):
                    dist[nxt] = ncost
                    heapq.heappush(pq, (ncost, nxt))
    return None

def gen_small(rng):
    cases = [
        ([],),
        ([7],),
        ([3, 3, 3],),
        ([-4, -4],),
        ([9, -9],),
        ([0, 0, 0, 0],),
        ([1, 2, 3, 4],),
        ([4, 3, 2, 1],),
        ([2, 0, 2],),
        ([1, 3, 2],),
        ([5, 1, 4, 2],),
        ([2, 2, 1, 2],),
        ([-2, -1, 0, 1],),
        ([1, 0, 1, 0],),
        ([3, 2, 2, 1],),
        ([0, -1, -2],),
        ([2, 1, 0, -1],),
        ([-1, 0, -1],),
        ([1, 1, 0, 1],),
        ([4, 2, 3, 1],),
    ]
    for _ in range(10):
        n = rng.randint(0, 4)
        cases.append(([rng.randint(-2, 2) for _ in range(n)],))
    return cases

def gen_large(rng):
    n = 2000
    return [
        ([10**9] * n,),
        (list(range(n, 0, -1)),),
        ([rng.randint(-10**9, 10**9) for _ in range(n)],),
    ]
