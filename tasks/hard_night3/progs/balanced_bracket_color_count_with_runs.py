SPEC = '''balanced_bracket_color_count_with_runs(n, max_run, target_weight, parity)

Count colored bracket strings of semilength n.

A bracket string of semilength n is a Dyck word of length 2n over {'(', ')'}: n '(' and n ')', with every prefix containing at least as many '(' as ')'. Each bracket position is colored 0 or 1, giving a color sequence of length 2n.

Rules:
- A run is a maximal consecutive sequence of equal colors. Every run length must be at most max_run.
- weight is the sum of all colors.
- If target_weight is not None, require weight == target_weight.
- If parity is not None, require weight % 2 == parity. parity is 0 or 1.
- Return the integer number of colored bracket strings satisfying all constraints.

Input limits: 0 <= n <= 80, 1 <= max_run <= 3, target_weight is None or an integer between 0 and 2n, and parity is None or 0/1. The largest allowed cases must be handled in about a second.

Worked example: balanced_bracket_color_count_with_runs(1, 1, 1, 1) == 2. The only Dyck word is '()', max_run=1 forces the two colors to alternate, and weight 1 with parity 1 allows exactly the colorings 01 and 10.'''

ENTRY = "balanced_bracket_color_count_with_runs"

def brute(n, max_run, target_weight, parity):
    import itertools

    def dyck_words(m):
        words = []

        def rec(prefix, opens, closes):
            if len(prefix) == 2 * m:
                words.append(prefix)
                return
            if opens < m:
                rec(prefix + '(', opens + 1, closes)
            if closes < opens:
                rec(prefix + ')', opens, closes + 1)

        rec('', 0, 0)
        return words

    def color_ok(colors):
        run = 1
        for i in range(1, len(colors)):
            if colors[i] == colors[i - 1]:
                run += 1
                if run > max_run:
                    return False
            else:
                run = 1
        return True

    count = 0
    for _word in dyck_words(n):
        for colors in itertools.product([0, 1], repeat=2 * n):
            if not color_ok(colors):
                continue
            weight = sum(colors)
            if target_weight is not None and weight != target_weight:
                continue
            if parity is not None and weight % 2 != parity:
                continue
            count += 1
    return count

def gen_small(rng):
    return [
        (0, 1, None, None),
        (0, 1, 0, 0),
        (0, 1, 0, 1),
        (0, 2, 0, 0),
        (1, 1, 1, 1),
        (1, 1, 0, 0),
        (1, 2, 1, 1),
        (1, 1, 2, 0),
        (1, 1, None, 1),
        (1, 1, None, 0),
        (2, 1, 2, 0),
        (2, 1, 1, 1),
        (2, 2, 2, 0),
        (2, 1, 0, 0),
        (2, 3, 4, 0),
        (2, 1, 3, 1),
        (2, 2, 0, 0),
        (2, 1, None, 1),
        (2, 2, None, 0),
        (3, 1, 3, 1),
        (3, 2, 4, 0),
        (3, 1, 6, 0),
        (3, 2, 0, 0),
        (3, 3, 5, 1),
        (3, 1, None, 0),
        (3, 2, None, 1),
        (4, 1, 4, 0),
        (4, 2, 6, 0),
        (4, 1, 8, 0),
        (4, 2, 0, 0),
        (4, 3, 7, 1),
        (4, 1, None, 1),
    ]

def gen_large(rng):
    return [
        (80, 2, 80, 0),
        (80, 3, 100, 0),
        (80, 1, None, 1),
    ]
