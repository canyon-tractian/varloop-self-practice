SPEC = '''
online_kth_order_delete_answer(script)

You are given a stream of operations on a multiset. Each item in `script` is a list of length 2:
- ['I', x] inserts integer x into the multiset.
- ['D', x] deletes one occurrence of integer x from the multiset. Deletes are always valid.
- ['Q', k] asks for the kth smallest value currently in the multiset, where k is 1-based and 1 <= k <= current multiset size.

Return a list of integers: the answer to every 'Q' item, in the order the 'Q' items appear.

Input size limits:
- `script` length is at most 150,000.
- Values x are integers in [0, 1,000,000,000].
- k is always valid at the time of the query.
- There can be many inserts, deletes, and queries.
- The largest tests must be solvable in about one second total.

Worked example:
script = [['I', 5], ['I', 1], ['I', 5], ['Q', 2], ['D', 5], ['Q', 2]]
After the inserts the multiset is {1, 5, 5}. The first query asks for the 2nd smallest value, which is 5. Deleting one 5 leaves {1, 5}. The second query asks for the 2nd smallest value, which is 5. Return [5, 5].
'''

ENTRY = "online_kth_order_delete_answer"

def brute(script):
    items = []
    answers = []
    for item in script:
        op = item[0]
        if op == 'I':
            items.append(item[1])
        elif op == 'D':
            items.remove(item[1])
        elif op == 'Q':
            k = item[1]
            answers.append(sorted(items)[k - 1])
        else:
            raise ValueError('unknown operation')
    return answers

def gen_small(rng):
    scripts = [
        [],
        [['I', 7]],
        [['I', 7], ['Q', 1]],
        [['I', 5], ['I', 5], ['I', 5], ['Q', 2]],
        [['I', 1], ['I', 2], ['I', 3], ['D', 2], ['Q', 2]],
        [['I', 0], ['I', 10 ** 9], ['Q', 1], ['Q', 2]],
        [['I', 9], ['I', 1], ['I', 9], ['Q', 2]],
        [['I', 4], ['I', 4], ['I', 4], ['D', 4], ['Q', 2]],
        [['I', 3], ['I', 1], ['I', 2], ['Q', 3]],
        [['I', 8], ['D', 8], ['I', 8], ['Q', 1]],
        [['I', 2], ['I', 2], ['D', 2], ['Q', 1]],
        [['I', 6], ['I', 6], ['I', 6], ['I', 6], ['D', 6], ['D', 6], ['Q', 2]],
    ]
    while len(scripts) < 30:
        n = rng.randint(0, 18)
        script = []
        counts = {}
        size = 0
        for _ in range(n):
            r = rng.random()
            if r < 0.45 or size == 0:
                x = rng.randint(0, 20)
                script.append(['I', x])
                counts[x] = counts.get(x, 0) + 1
                size += 1
            elif r < 0.75:
                if not counts:
                    x = rng.randint(0, 20)
                    script.append(['I', x])
                    counts[x] = 1
                    size += 1
                    continue
                x = rng.choice(list(counts.keys()))
                script.append(['D', x])
                counts[x] -= 1
                size -= 1
                if counts[x] == 0:
                    del counts[x]
            else:
                k = rng.randint(1, size)
                script.append(['Q', k])
        scripts.append(script)
    return [(script,) for script in scripts]

def gen_large(rng):
    large = []
    for _ in range(3):
        script = []
        counts = {}
        size = 0
        for _ in range(140000):
            r = rng.random()
            if r < 0.42 or size == 0:
                x = rng.randint(0, 999)
                script.append(['I', x])
                counts[x] = counts.get(x, 0) + 1
                size += 1
            elif r < 0.72:
                if not counts:
                    x = rng.randint(0, 999)
                    script.append(['I', x])
                    counts[x] = 1
                    size += 1
                    continue
                x = rng.choice(list(counts.keys()))
                script.append(['D', x])
                counts[x] -= 1
                size -= 1
                if counts[x] == 0:
                    del counts[x]
            else:
                k = rng.randint(1, size)
                script.append(['Q', k])
        large.append((script,))
    return large
