import itertools
import random

SPEC = '''
binary_complement_count_words_with_carry_limit(digits, length, max_carry, k)

digits: a list of distinct integers from 0 to 9, ordered by numeric value.
length: integer n, 1 <= n <= 200.
max_carry: integer c, 0 <= c <= 4.
k: positive integer rank, 1 <= k <= 10^18.

For a digit d, its 4-bit binary complement is comp(d) = 15 - d.
For two digits a and b, compute carry_count(comp(a), comp(b)): add the two 4-bit numbers bit by bit from bit 0 through bit 3 and count every carry generated out of a bit position, including a carry out of bit 3.
An adjacent pair (a, b) is allowed iff carry_count(comp(a), comp(b)) <= max_carry.
A word of length n over digits is valid iff every adjacent pair is allowed.
Words are ordered lexicographically by their digit characters, equivalently by numeric digit order.
Return the kth valid word as a string of digit characters. Return the empty string if k is larger than the number of valid words.

Input limits: len(digits) is between 1 and 5, length is between 1 and 200, max_carry is between 0 and 4, and k is a positive integer up to 10^18. The solution must handle the largest sizes in about a second.

Worked example:
binary_complement_count_words_with_carry_limit([0, 3], 2, 1, 1)
comp(0)=15, comp(3)=12.
carry_count(15, 12)=2, carry_count(12, 15)=2, carry_count(15, 15)=4, carry_count(12, 12)=1.
Only 33 is valid, so the answer is "33".
'''

ENTRY = "binary_complement_count_words_with_carry_limit"

def brute(digits, length, max_carry, k):
    def comp(d):
        return 15 - d

    def carry_count(x, y):
        carries = 0
        carry = 0
        for bit in range(4):
            xb = (x >> bit) & 1
            yb = (y >> bit) & 1
            total = xb + yb + carry
            if total >= 2:
                carries += 1
                carry = 1
            else:
                carry = 0
        return carries

    def valid(word):
        for i in range(len(word) - 1):
            if carry_count(comp(word[i]), comp(word[i + 1])) > max_carry:
                return False
        return True

    words = []
    for tup in itertools.product(digits, repeat=length):
        if valid(tup):
            words.append(''.join(str(d) for d in tup))
    if not isinstance(k, int) or k < 1 or k > len(words):
        return ''
    return words[k - 1]

def gen_small(rng):
    tuples = [
        ([5], 1, 0, 1),
        ([5], 2, 0, 1),
        ([5], 2, 0, 2),
        ([5], 3, 4, 1),
        ([5], 3, 0, 2),
        ([0, 1], 1, 0, 1),
        ([0, 1], 1, 4, 1),
        ([0, 1], 1, 0, 2),
        ([0, 1], 2, 4, 1),
        ([0, 1], 2, 4, 2),
        ([0, 1], 2, 4, 4),
        ([0, 1], 2, 4, 5),
        ([0, 3], 2, 1, 1),
        ([0, 3], 2, 1, 2),
        ([0, 3], 2, 1, 3),
        ([0, 3], 2, 1, 4),
        ([0, 3], 2, 0, 1),
        ([0, 3], 2, 2, 1),
        ([0, 3], 2, 2, 2),
        ([0, 3], 2, 2, 3),
        ([0, 3], 2, 2, 4),
        ([0, 3], 3, 1, 1),
        ([0, 3], 3, 1, 2),
        ([0, 3], 3, 1, 3),
        ([0, 3], 3, 1, 4),
        ([0, 3], 3, 1, 5),
        ([0, 3], 3, 1, 6),
        ([0, 3], 3, 1, 7),
        ([0, 3], 3, 1, 8),
        ([0, 3], 3, 1, 9),
        ([0, 3], 3, 1, 10),
    ]
    while len(tuples) < 30:
        m = rng.randint(1, 3)
        digits = sorted(rng.sample(list(range(10)), m))
        length = rng.randint(1, 3)
        max_carry = rng.randint(0, 4)
        k = rng.randint(1, 10)
        tuples.append((digits, length, max_carry, k))
    return tuples

def gen_large(rng):
    return [
        ([0, 1, 2, 3, 4], 200, 1, 1),
        ([0, 2, 4, 6, 8], 150, 2, 1),
        ([1, 3, 5, 7, 9], 180, 3, 1),
    ]
