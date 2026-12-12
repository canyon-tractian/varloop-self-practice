import itertools

SPEC = '''
alien_word_order_cycle_check(words)

You are given a list of words, each a nonempty string over the lowercase letters a-z. The words are claimed to be sorted in nondecreasing order by the dictionary order induced by an unknown total order of the alphabet symbols.

Dictionary order induced by a symbol order:
- Compare two words position by position.
- At the first position where they differ, the word whose symbol comes earlier in the symbol order is smaller.
- If one word is a prefix of the other, the shorter word is smaller.

Implied constraints:
- For each adjacent pair (w_i, w_{i+1}), find the first position j where they differ. If such a position exists, add the constraint symbol(w_i[j]) < symbol(w_{i+1}[j]). If one word is a prefix of the other, or the words are equal, add no symbol constraint.
- Return True if these constraints are acyclic, equivalently if some total order of the symbols satisfies all of them, otherwise return False.

Input limits: words has at most 3000 entries; each word has length at least 1 and at most 24; the total length of all words is at most 60000; only lowercase letters a-z are used. The solution must handle the largest cases in about one second.

Worked example:
words = ["ab", "ac", "ba"]
Adjacent constraints: "ab" vs "ac" gives b < c; "ac" vs "ba" gives a < b. The constraints are a < b < c, which are acyclic, so the function returns True.
'''

ENTRY = "alien_word_order_cycle_check"

def brute(words):
    symbols = sorted(set("".join(words)))
    constraints = []
    for i in range(len(words) - 1):
        a = words[i]
        b = words[i + 1]
        j = 0
        while j < len(a) and j < len(b) and a[j] == b[j]:
            j += 1
        if j == len(a) or j == len(b):
            continue
        constraints.append((a[j], b[j]))
    for perm in itertools.permutations(symbols):
        rank = {s: i for i, s in enumerate(perm)}
        if all(rank[x] < rank[y] for x, y in constraints):
            return True
    return False

def gen_small(rng):
    words_list = [
        [],
        ["a"],
        ["a", "a"],
        ["a", "b"],
        ["b", "a"],
        ["a", "b", "c"],
        ["c", "b", "a"],
        ["ab", "ac", "ba"],
        ["ab", "ba", "ac"],
        ["a", "ab", "abc"],
        ["abc", "ab", "a"],
        ["aa", "ab", "ba"],
        ["ab", "ba", "ca"],
        ["ba", "ab", "ca"],
        ["ab", "ba", "cb"],
        ["cb", "ba", "ab"],
        ["ab", "ac", "ad"],
        ["ad", "ac", "ab"],
        ["ab", "ba", "aa"],
        ["aa", "ab", "ac"],
        ["ab", "aa", "ac"],
        ["ac", "ab", "aa"],
        ["ab", "ac", "aa"],
        ["aa", "ac", "ab"],
        ["ba", "ab", "aa"],
        ["ab", "ba", "ca", "da"],
        ["da", "ca", "ba", "aa"],
        ["ab", "ba", "ca", "ab"],
        ["abc", "abd", "abe"],
        ["abc", "bac", "aac"],
    ]
    return [(words,) for words in words_list]

def gen_large(rng):
    alphabet = list("abcdefghijklmnopqrstuvwxyz")[:14]
    perm = rng.sample(alphabet, len(alphabet))
    rank = {s: i for i, s in enumerate(perm)}

    def make_words(count, length):
        words = []
        for _ in range(count):
            words.append("".join(rng.choice(alphabet) for _ in range(length)))
        words.sort(key=lambda w: tuple(rank[ch] for ch in w))
        return words

    w1 = make_words(2500, 8)
    w2 = make_words(3000, 12)
    w3 = make_words(1800, 24)
    return [(w1,), (w2,), (w3,)]
