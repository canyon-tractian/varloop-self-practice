SPEC = '''
count_isomorphic_binary_trees_by_sketch(n, sketch)

Return the number of ordered binary trees with at most n nodes whose root-to-leaf digit signatures match sketch.

Tree literal: None for an empty child, or a tuple (digit, left, right). digit is an int from 0 to 9; left and right are tree literals. Size is the number of nodes. A leaf is a node whose left and right are both None.

For each leaf, form the root-to-leaf digit string by concatenating the digits from the root down to that leaf. The signature of a tree is the sorted list of those digit strings.

sketch is a list of nonempty digit strings. If sketch is not a list, contains an empty string, contains a non-digit character, or has length greater than 3, return 0. Otherwise compare sorted(sketch) with the tree signature.

Left and right children are ordered: a tree and its mirror image are different unless they are identical.

Input limits: 1 <= n <= 18; 1 <= len(sketch) <= 3; every sketch string has length between 1 and n and contains only digits 0-9. The largest cases have n = 18 and len(sketch) <= 3, and a correct solution must handle all of them in about a second.

Worked example: count_isomorphic_binary_trees_by_sketch(3, ['00', '01']) returns 1. The only tree is root digit 0, left child digit 0, right child digit 1; its root-to-leaf strings are '00' and '01'.
'''

ENTRY = "count_isomorphic_binary_trees_by_sketch"

def brute(n, sketch):
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        return 0
    if not isinstance(sketch, list):
        return 0
    norm = []
    for s in sketch:
        if not isinstance(s, str) or not s:
            return 0
        for ch in s:
            if ch not in "0123456789":
                return 0
        norm.append(s)
    if len(norm) > 3:
        return 0
    target = sorted(norm)

    def gen_trees(size):
        if size == 0:
            yield None
            return
        if size == 1:
            for d in range(10):
                yield (d, None, None)
            return
        for left_size in range(0, size):
            right_size = size - 1 - left_size
            lefts = list(gen_trees(left_size))
            rights = list(gen_trees(right_size))
            for left in lefts:
                for right in rights:
                    for d in range(10):
                        yield (d, left, right)

    def signature(tree):
        out = []

        def dfs(node, prefix):
            if node is None:
                return
            d, left, right = node
            s = prefix + str(d)
            if left is None and right is None:
                out.append(s)
            else:
                dfs(left, s)
                dfs(right, s)

        dfs(tree, "")
        return sorted(out)

    count = 0
    for size in range(1, n + 1):
        for tree in gen_trees(size):
            if signature(tree) == target:
                count += 1
    return count

def gen_small(rng):
    return [
        (1, ['5']),
        (1, ['6']),
        (1, ['5', '6']),
        (1, []),
        (1, ['a']),
        (1, ['0']),
        (2, ['00']),
        (2, ['01']),
        (2, ['0', '1']),
        (2, ['00', '00']),
        (2, ['0', '0']),
        (2, ['a']),
        (2, ['']),
        (2, ['00', '01']),
        (3, ['000']),
        (3, ['001']),
        (3, ['00', '01']),
        (3, ['00', '02']),
        (3, ['00', '01', '02']),
        (3, ['0', '1', '2']),
        (3, ['00', '01', '00']),
        (3, ['00', '01', '03']),
        (3, ['000', '001']),
        (3, ['00', '01', '04']),
        (3, ['1', '2']),
        (3, ['00', '01', '02', '03']),
        (3, ['123']),
        (3, ['000', '000']),
        (3, ['00', '01', '00', '01']),
        (3, ['0', '0', '0']),
    ]

def gen_large(rng):
    return [
        (18, ['0123456789']),
        (18, ['0', '1']),
        (18, ['00', '01']),
    ]
