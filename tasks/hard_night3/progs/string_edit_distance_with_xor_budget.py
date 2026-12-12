SPEC = '''string_edit_distance_with_xor_budget(s: str, t: str, query: int, budget: int) -> int

You are given two strings s and t over decimal digits '0'..'9'. The digit code of a character is its integer value. Edit operations cost 1: insert a digit into s, delete a digit from s, or substitute one digit for another; a matching digit costs 0. A deletion is permitted only if, over the whole transformation, the XOR of the digit codes of all deleted digits is within budget of query: abs(xor_deleted - query) <= budget. If no digit is deleted, this condition is vacuously satisfied. Insertions and substitutions are always allowed. Return the minimum number of edit operations, or -1 if no valid transformation exists.

Input limits: 0 <= len(s), len(t) <= 500; query and budget are integers from 0 to 15. All characters are decimal digits. The largest inputs must be solved in about one second.

Worked example: string_edit_distance_with_xor_budget('12', '3', 3, 0) returns 3. The only valid deletion xor is 1 ^ 2 = 3, so both digits must be deleted and '3' inserted, costing 3.'''
ENTRY = "string_edit_distance_with_xor_budget"

def brute(s, t, query, budget):
    n = len(s)
    m = len(t)
    INF = 10 ** 9
    memo = {}

    def rec(i, j, x, used):
        if i == n and j == m:
            if not used:
                return 0
            if abs(x - query) <= budget:
                return 0
            return INF
        key = (i, j, x, used)
        if key in memo:
            return memo[key]
        best = INF
        best = min(best, 1 + rec(i, j + 1, x, used))
        d = ord(s[i]) - 48
        best = min(best, 1 + rec(i + 1, j, x ^ d, True))
        cost = 0 if s[i] == t[j] else 1
        best = min(best, cost + rec(i + 1, j + 1, x, used))
        memo[key] = best
        return best

    ans = rec(0, 0, 0, False)
    return -1 if ans >= INF else ans

def gen_small(rng):
    cases = [
        ('', '', 0, 0),
        ('', '0', 0, 0),
        ('0', '', 0, 0),
        ('0', '', 1, 0),
        ('9', '', 9, 0),
        ('9', '', 9, 1),
        ('9', '', 0, 0),
        ('1', '1', 0, 0),
        ('1', '2', 0, 0),
        ('11', '1', 1, 0),
        ('11', '1', 0, 0),
        ('12', '3', 3, 0),
        ('12', '3', 0, 0),
        ('123', '', 0, 0),
        ('123', '', 0, 1),
        ('123', '', 3, 0),
        ('7', '7', 15, 15),
        ('7', '7', 0, 0),
        ('5', '5', 5, 0),
        ('5', '5', 6, 0),
        ('8', '8', 8, 0),
        ('8', '8', 7, 0),
        ('4', '4', 4, 0),
        ('4', '4', 5, 0),
        ('6', '6', 6, 0),
        ('6', '6', 7, 0),
        ('2', '2', 2, 0),
        ('2', '2', 3, 0),
        ('3', '3', 3, 0),
        ('3', '3', 4, 0),
    ]
    for _ in range(10):
        n = rng.randint(0, 4)
        m = rng.randint(0, 4)
        s = ''.join(rng.choice('0123456789') for _ in range(n))
        t = ''.join(rng.choice('0123456789') for _ in range(m))
        cases.append((s, t, rng.randint(0, 15), rng.randint(0, 15)))
    return cases

def gen_large(rng):
    cases = []
    for _ in range(3):
        s = ''.join(rng.choice('0123456789') for _ in range(500))
        t = ''.join(rng.choice('0123456789') for _ in range(500))
        cases.append((s, t, rng.randint(0, 15), rng.randint(0, 15)))
    return cases
