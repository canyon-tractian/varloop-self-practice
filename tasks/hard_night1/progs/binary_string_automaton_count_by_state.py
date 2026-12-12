SPEC = '''
binary_string_automaton_count_by_state(forbidden, n)

You are given a list `forbidden` of nonempty binary strings that must not occur as a substring of an accepted binary string, and an integer `n`.

Return the number of binary strings of length exactly `n` that contain none of the forbidden substrings, modulo 1000000007.

Rules:
- `forbidden` is a list of strings over {'0', '1'}.
- Each forbidden string has length between 1 and 8.
- Duplicate forbidden strings are allowed and have the same effect as one occurrence.
- `n` is an integer between 0 and 10^18 inclusive.
- The empty string of length 0 is accepted when `n == 0`, even if `forbidden` is nonempty.
- Return a Python integer in the range [0, 1000000006].
- The solution must handle the largest inputs in about one second.

Worked example:
binary_string_automaton_count_by_state(["11"], 3) == 5
'''

ENTRY = "binary_string_automaton_count_by_state"

def brute(forbidden, n):
    import itertools
    count = 0
    for bits in itertools.product("01", repeat=n):
        s = "".join(bits)
        ok = True
        for bad in forbidden:
            if bad in s:
                ok = False
                break
        if ok:
            count += 1
    return count % 1000000007

def gen_small(rng):
    return [
        ([], 0),
        ([], 1),
        ([], 2),
        ([], 3),
        (["0"], 0),
        (["0"], 1),
        (["0"], 2),
        (["1"], 3),
        (["00"], 1),
        (["00"], 2),
        (["00"], 3),
        (["11"], 3),
        (["11"], 4),
        (["00", "11"], 2),
        (["00", "11"], 3),
        (["01"], 2),
        (["01"], 3),
        (["0", "1"], 2),
        (["00", "00"], 3),
        (["000"], 2),
        (["000"], 3),
        (["000"], 4),
        (["010"], 3),
        (["010"], 4),
        (["101"], 3),
        (["111"], 3),
        (["001"], 3),
        (["010", "101"], 4),
        (["000", "111"], 4),
        (["00", "11", "101"], 4),
    ]

def gen_large(rng):
    return [
        ([], 10 ** 18),
        (["11"], 10 ** 18),
        (["00000000"], 10 ** 18),
    ]
