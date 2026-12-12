```python
import itertools

SPEC = '''
constrained_prefix_code_weighted_external_path

Signature:
constrained_prefix_code_weighted_external_path(weights, depth_caps, forbidden)

You are given n symbols with positive integer weights, a maximum allowed codeword length for each symbol, and a list of forbidden binary codewords. Choose one nonempty binary codeword for each symbol such that:
- the codewords are prefix-free: no codeword is a prefix of another codeword;
- len(codeword[i]) <= depth_caps[i] for every i;
- codeword[i] is not in forbidden;
- the weighted external path length sum(weights[i] * len(codeword[i]) for i in range(n)) is minimized.

Return a list of n binary strings, one codeword per symbol in input order. If no feasible code exists, return None. Any optimal codeword list is accepted.

Input limits:
- 0 <= n <= 1000;
- 1 <= weights[i] <= 10^9;
- 1 <= depth_caps[i] <= 16;
- at most 100 forbidden strings, each a binary string of length 1..16;
- the solution must handle the largest sizes in about a second.

Worked example:
weights = [3, 2, 1]
depth_caps = [2, 2, 2]
forbidden = ["00"]
returns ["0", "10", "11"], with cost 3*1 + 2*2 + 1*2 = 9.
'''

ENTRY = "constrained_prefix_code_weighted_external_path"


def brute(weights, depth_caps, forbidden):
    n = len(weights)
    if n == 0:
        return []
    forbidden_set = set(forbidden)
    max_cap = max(depth_caps)
    all_strings = []
    for length in range(1, max_cap + 1):
        for combo in itertools.product("01", repeat=length):
            all_strings.append("".join(combo))
    candidate_lists = []
    for i in range(n):
        candidates = [s for s in all_strings if len(s) <= depth_caps[i] and s not in forbidden_set]
        if not candidates:
            return None
        candidate_lists.append(candidates)

    best_cost = None
    best_code = None
    for codewords in itertools.product(*candidate_lists):
        ok = True
        for i in range(n):
            for j in range(i + 1, n):
                a = codewords[i]
                b = codewords[j]
                if a.startswith(b) or b.startswith(a):
                    ok = False
                    break
            if not ok:
                break
        if not ok:
            continue
        cost = sum(weights[i] * len(codewords[i]) for i in range(n))
        if best_cost is None or cost < best_cost:
            best_cost = cost
            best_code = list(codewords)
    return best_code


def gen_small(rng):
    return [
        ([], [], []),
        ([5], [1], []),
        ([5], [1], ["0", "1"]),
        ([5], [2], ["0", "1", "00", "01", "10", "11"]),
        ([1], [2], ["0", "1"]),
        ([1, 1], [1, 1], []),
        ([1, 1], [1, 1], ["0"]),
        ([2, 1], [2, 2], []),
        ([1, 2], [2, 2], []),
        ([3, 2, 1], [2, 2, 2], ["00"]),
        ([1, 1, 1], [2, 2, 2], []),
        ([1, 1, 1, 1], [2, 2, 2, 2], []),
        ([1, 1, 1, 1], [3, 3, 3, 3], []),
        ([10, 1, 1], [1, 1, 1], []),
        ([10, 1, 1], [2, 2, 2], []),
        ([5, 5, 5], [2, 2, 2], ["0", "1"]),
        ([5, 5, 5], [2, 2, 2], ["00", "01", "10", "11"]),
        ([1, 2, 3], [3, 3, 3], []),
        ([4, 4], [3, 3], ["0", "1"]),
        ([1, 1], [2, 2], ["00", "01"]),
        ([7, 7, 7, 7], [2, 2, 2, 2], ["00", "01", "10", "11"]),
        ([2, 3], [1, 2], []),
        ([2, 3], [1, 1], []),
        ([2, 3], [1, 1], ["0", "1"]),
        ([1, 1, 1], [2, 2, 1], []),
        ([1, 1, 1], [2, 2, 1], ["0"]),
        ([1, 1, 1], [2, 2, 1], ["1"]),
        ([1, 1], [2, 2], ["0", "1", "00", "01", "10", "11"]),
        ([9], [3], ["0", "1", "00", "01", "10", "11"]),
        ([1, 2, 3, 4], [3, 3, 3, 3], []),
    ]


def gen_large(rng):
    return [
        ([rng.randint(1, 10 ** 9) for _ in range(1000)], [9] * 1000, []),
        ([rng.randint(1, 10 ** 9) for _ in range(1000)], [12] * 1000, []),
        ([rng.randint(1, 10 ** 9) for _ in range(1000