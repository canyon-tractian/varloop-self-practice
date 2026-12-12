SPEC = '''
stack_based_run_compress_insert_cost_closure(s, ins)

s is a string over the alphabet {'a', 'b', 'c'} of length at most 3000.
ins is a list of characters from the same alphabet of length at most 3000.

Process ins from left to right. At each step, the current character may be inserted into the current string at any gap: before position 0, between positions j-1 and j for 1 <= j <= len(current), or after the end of the current string. After all insertion steps are complete, adjacent equal characters are merged into runs.

Return the minimum possible number of runs in the final string, over all choices of insertion gaps. If several choices give the same minimum, return that minimum only.

Limits: |s| <= 3000, |ins| <= 3000, alphabet size 3. A correct solution must handle the largest sizes in about a second.

Worked example:
s = 'aab'
ins = ['b', 'c']
One optimal sequence of choices is to extend the existing b-run with 'b', then append 'c' at the end, giving 'aabbc', whose runs are 'aa', 'bb', 'c'. The answer is 3.
'''

ENTRY = "stack_based_run_compress_insert_cost_closure"


def brute(s, ins):
    def runs_count(t):
        if not t:
            return 0
        count = 1
        for i in range(1, len(t)):
            if t[i] != t[i - 1]:
                count += 1
        return count

    def search(cur, i):
        if i == len(ins):
            return runs_count(cur)
        best = None
        for gap in range(len(cur) + 1):
            nxt = cur[:gap] + ins[i] + cur[gap:]
            value = search(nxt, i + 1)
            if best is None or value < best:
                best = value
        return best

    return search(s, 0)


def gen_small(rng):
    cases = [
        ('', []),
        ('a', []),
        ('aa', []),
        ('a', ['a']),
        ('aa', ['a']),
        ('ab', ['a', 'b']),
        ('abc', ['a', 'b', 'c']),
        ('aab', ['b', 'c']),
        ('ab', ['c', 'c']),
        ('abc', ['c', 'b', 'a']),
        ('aaa', ['b', 'a', 'b']),
        ('abba', ['a', 'b', 'a']),
        ('abc', ['a', 'a', 'a']),
        ('aa', ['b', 'b', 'b']),
        ('ab', ['a', 'a', 'b', 'b']),
        ('abc', ['c', 'c', 'c']),
        ('ba', ['a', 'b']),
        ('aab', ['a', 'b', 'c']),
        ('abc', ['b', 'a', 'c']),
        ('aaaa', ['b', 'b', 'a', 'a']),
        ('ab', ['c', 'b', 'a']),
        ('abc', ['a', 'c', 'b']),
        ('aa', ['c', 'c']),
        ('ab', ['c']),
        ('abc', ['c']),
        ('ba', ['c', 'c']),
        ('aab', ['c', 'c']),
    ]
    for _ in range(12):
        n = rng.randint(0, 4)
        m = rng.randint(0, 4)
        s = ''.join(rng.choice('abc') for _ in range(n))
        ins = [rng.choice('abc') for _ in range(m)]
        cases.append((s, ins))
    return cases


def gen_large(rng):
    alternating = ''.join('ab'[i % 2] for i in range(3000))
    random_s = ''.join(rng.choice('abc') for _ in range(3000))
    random_ins = [rng.choice('abc') for _ in range(3000)]
    return [
        ('a' * 3000, ['b'] * 3000),
        (alternating, ['a', 'b', 'c'] * 1000),
        (random_s, random_ins),
    ]
