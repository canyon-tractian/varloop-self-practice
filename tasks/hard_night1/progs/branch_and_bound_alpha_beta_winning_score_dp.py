SPEC = '''
branch_and_bound_alpha_beta_winning_score_dp(state, moves, k, cap, terminal_bonus)

State is a tuple of d nonnegative integers, where d = len(state) and 0 <= cap <= 2. Each state component is between 0 and cap inclusive. `moves` is a list of m tuples `(delta, gain)`, where m <= 3, `delta` is a tuple of d integers each in {-1, 0, 1}, and `gain` is an integer. A move is legal in a state when applying `delta` componentwise keeps every component within [0, cap].

There are k rounds, 0 <= k <= 80. Round r (0-based) is played by player 1 if r is even and player 2 if r is odd. Player 1 maximizes the total integer payoff; player 2 minimizes it. At the start of a round, the player to move chooses one legal move and adds that move's gain to the accumulated payoff. If no legal move exists before k rounds have been played, the remaining rounds are skipped. After k rounds, or when no legal move exists, the final payoff is accumulated gains plus `terminal_bonus`.

Return a tuple `(score, value)`: `score` is the optimal integer payoff for player 1 under optimal play, and `value` is 1 if `score > 0`, -1 if `score < 0`, and 0 if `score == 0`.

Input limits: d <= 3, cap <= 2, m <= 3, k <= 80, gains and `terminal_bonus` are integers in [-20, 20]. The solution must handle the largest sizes in about a second.

Worked example:
branch_and_bound_alpha_beta_winning_score_dp((1, 0), [((-1, 0), 2), ((0, 1), 1)], 1, 1, 0)
returns (2, 1). Round 0 is player 1's turn. The first move reaches (0, 0) with gain 2; the second reaches (1, 1) with gain 1. Player 1 chooses gain 2, so score is 2 + 0 = 2 and value is 1.
'''

ENTRY = "branch_and_bound_alpha_beta_winning_score_dp"

def brute(state, moves, k, cap, terminal_bonus):
    state = tuple(state)
    moves = [(tuple(delta), int(gain)) for delta, gain in moves]

    def value_of(score):
        if score > 0:
            return 1
        if score < 0:
            return -1
        return 0

    def rec(st, remaining, round_no, total):
        if remaining == 0:
            return total + terminal_bonus
        legal = []
        for delta, gain in moves:
            ns = tuple(st[i] + delta[i] for i in range(len(st)))
            if all(0 <= x <= cap for x in ns):
                legal.append((ns, gain))
        if not legal:
            return total + terminal_bonus
        if round_no % 2 == 0:
            best = None
            for ns, gain in legal:
                s = rec(ns, remaining - 1, round_no + 1, total + gain)
                if best is None or s > best:
                    best = s
            return best
        best = None
        for ns, gain in legal:
            s = rec(ns, remaining - 1, round_no + 1, total + gain)
            if best is None or s < best:
                best = s
        return best

    score = rec(state, k, 0, 0)
    return (score, value_of(score))

def gen_small(rng):
    tuples = [
        ((), [((), 5)], 2, 0, 3),
        ((0,), [((0,), 0)], 0, 0, 7),
        ((1,), [((-1,), 4)], 1, 1, -2),
        ((0,), [((1,), 9)], 1, 0, 0),
        ((1, 1), [((-1, -1), 1), ((0, 0), 2)], 2, 1, 0),
        ((2, 2, 2), [((-1, -1, -1), 3), ((0, 0, 0), 1), ((1, 1, 1), 0)], 3, 2, -1),
        ((0, 0, 0), [((1, 0, 0), 2), ((0, 1, 0), 2), ((0, 0, 1), 2)], 4, 2, 5),
        ((1, 0, 1), [((-1, 0, 0), -2), ((0, -1, 0), 3)], 3, 1, 1),
        ((0,), [((0,), -5)], 5, 0, 10),
        ((1, 1), [((-1, 0), 0), ((0, -1), 0), ((-1, -1), 0)], 6, 1, 0),
    ]
    while len(tuples) < 30:
        d = rng.choice([1, 2, 3])
        cap = rng.choice([0, 1, 2])
        state = tuple(rng.randint(0, cap) for _ in range(d))
        m = rng.randint(1, 3)
        moves = []
        for _ in range(m):
            delta = tuple(rng.randint(-1, 1) for _ in range(d))
            gain = rng.randint(-3, 3)
            moves.append((delta, gain))
        k = rng.randint(0, 3)
        terminal_bonus = rng.randint(-2, 2)
        tuples.append((state, moves, k, cap, terminal_bonus))
    return tuples[:30]

def gen_large(rng):
    out = []
    for _ in range(3):
        d = 3
        cap = 2
        state = tuple(rng.randint(0, cap) for _ in range(d))
        moves = []
        for _ in range(3):
            delta = tuple(rng.randint(-1, 1) for _ in range(d))
            gain = rng.randint(-5, 5)
            moves.append((delta, gain))
        k = 80
        terminal_bonus = rng.randint(-10, 10)
        out.append((state, moves, k, cap, terminal_bonus))
    return out
