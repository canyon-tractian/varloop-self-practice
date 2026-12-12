import itertools

SPEC = '''
grid_count_paths_with_nonincreasing_run_states(n, m, allowed, digit)

Count monotone paths from (0, 0) to (n, m) on a grid using exactly n right steps ('R') and m down steps ('D').

Definitions:
- A path is a string of length n + m containing n 'R' and m 'D'.
- Split the path into maximal consecutive runs of identical letters.
- For run t (1-based), let len_t be its length and r_t = len_t mod 2.
- Let q_t be the parity of the coordinate sum x + y at the end vertex of run t.
- Given digit d in 0..9, let target = d mod 2.

A path is valid iff all of the following hold:
1. Every r_t is in allowed, where allowed is a list of 0/1 values; order does not matter. If allowed is empty, the answer is 0.
2. The run-parity sequence r_1, ..., r_k is nonincreasing: r_1 >= r_2 >= ... >= r_k.
3. For every run t, q_t equals target when t is odd, and q_t equals 1 - target when t is even.

Return the number of valid paths as an int.

Limits: 0 <= n, m <= 20, n + m <= 40, allowed is a list of 0/1, 0 <= digit <= 9. The largest cases must be solved in about a second.

Worked example:
grid_count_paths_with_nonincreasing_run_states(2, 0, [0], 0) == 1
The only path is 'RR'; its single run has length 2, parity 0, is allowed and nonincreasing; the end coordinate sum is 2, whose parity is 0, matching the odd-run target for digit 0.
'''

ENTRY = "grid_count_paths_with_nonincreasing_run_states"


def brute(n, m, allowed, digit):
    allowed_set = set(allowed)
    if not allowed_set:
        return 0
    target = digit % 2
    total = n + m
    answer = 0
    for r_positions in itertools.combinations(range(total), n):
        path_list = ['D'] * total
        for pos in r_positions:
            path_list[pos] = 'R'
        path = ''.join(path_list)

        runs = []
        i = 0
        while i < len(path):
            j = i
            while j < len(path) and path[j] == path[i]:
                j += 1
            runs.append((path[i], j - i))
            i = j

        r = [length % 2 for _, length in runs]
        if any(value not in allowed_set for value in r):
            continue
        if any(r[t] < r[t + 1] for t in range(len(r) - 1)):
            continue

        x = 0
        y = 0
        valid = True
        for t, (step, length) in enumerate(runs, start=1):
            if step == 'R':
                x += length
            else:
                y += length
            q = (x + y) % 2
            expected = target if (t % 2 == 1) else (1 - target)
            if q != expected:
                valid = False
                break
        if valid:
            answer += 1
    return answer


def gen_small(rng):
    return [
        (0, 0, [0, 1], 0),
        (0, 0, [], 5),
        (0, 1, [0], 0),
        (1, 0, [1], 1),
        (1, 1, [0, 1], 0),
        (1, 1, [0], 0),
        (1, 1, [1], 1),
        (2, 0, [0, 1], 3),
        (0, 2, [0, 1], 4),
        (2, 1, [0, 1], 2),
        (1, 2, [0, 1], 2),
        (2, 2, [0, 1], 0),
        (2, 2, [0], 0),
        (2, 2, [1], 1),
        (2, 2, [0, 1], 9),
        (3, 1, [0, 1], 1),
        (1, 3, [0, 1], 1),
        (3, 0, [1], 5),
        (0, 3, [0], 6),
        (2, 3, [0, 1], 7),
        (3, 2, [0, 1], 8),
        (4, 0, [0, 1], 0),
        (0, 4, [0, 1], 1),
        (2, 2, [1], 0),
        (3, 3, [0, 1], 2),
        (4, 1, [0, 1], 3),
        (1, 4, [0, 1], 4),
        (2, 2, [0, 1], 5),
    ]


def gen_large(rng):
    return [
        (20, 20, [0, 1], 3),
        (20, 20, [1], 9),
        (20, 20, [0], 0),
    ]
