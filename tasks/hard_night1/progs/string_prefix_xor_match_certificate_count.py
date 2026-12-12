SPEC = '''
string_prefix_xor_match_certificate_count(s, target)

Given a string s over lowercase ASCII letters and an integer target, count the number of distinct prefixes of s (including the empty prefix) whose xor contribution matches target when at most one character of the prefix may be deleted.

For a prefix p, let v(c) = ord(c) - ord('a'), so 'a' -> 0, 'b' -> 1, ..., 'z' -> 25. Let xor_all(p) be the bitwise XOR of v(c) over c in p. The prefix is a match if either xor_all(p) == target (delete nothing), or there exists an index i in p such that xor_all(p) XOR v(p[i]) == target (delete p[i]). Return the number of prefixes, counted by length, that match.

Input: s has length n with 0 <= n <= 200000; target is an integer with 0 <= target <= 31.
Output: an integer count.
The solution must handle the largest sizes in about a second.

Worked example: s = 'ab', target = 0.
Prefixes: '' has xor_all 0 and matches; 'a' has xor_all 0 and matches; 'ab' has xor_all 1, and deleting 'b' leaves xor 1 XOR 1 = 0, so it matches. Return 3.
'''

ENTRY = "string_prefix_xor_match_certificate_count"


def brute(s, target):
    values = [ord(c) - ord('a') for c in s]
    count = 0
    for length in range(len(values) + 1):
        vals = values[:length]
        xor_all = 0
        for v in vals:
            xor_all ^= v
        match = xor_all == target
        if not match:
            for v in vals:
                if (xor_all ^ v) == target:
                    match = True
                    break
        if match:
            count += 1
    return count


def gen_small(rng):
    cases = [
        ('', 0), ('', 1), ('', 31),
        ('a', 0), ('a', 1), ('a', 25), ('a', 31),
        ('aa', 0), ('aa', 1),
        ('ab', 0), ('ab', 1), ('ab', 2), ('ab', 31),
        ('abc', 0), ('abc', 1), ('abc', 2), ('abc', 3),
        ('aaa', 0), ('aaa', 1),
        ('aab', 0), ('aab', 1), ('aab', 2),
        ('ba', 1), ('ba', 0),
        ('zz', 0), ('zz', 25), ('zz', 1),
        ('abcba', 0), ('abcba', 1), ('abcba', 2), ('abcba', 3),
        ('abcabc', 0), ('abcabc', 3),
    ]
    for _ in range(20):
        n = rng.randint(0, 6)
        s = ''.join(rng.choice('abcz') for _ in range(n))
        target = rng.randint(0, 31)
        cases.append((s, target))
    return cases


def gen_large(rng):
    random_s = ''.join(rng.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(200000))
    return [
        ('a' * 200000, 0),
        ('ab' * 100000, 1),
        (random_s, rng.randint(0, 31)),
    ]
