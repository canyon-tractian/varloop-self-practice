import random
import math
import itertools
import collections
import string
import re
import fractions
import functools
import heapq
import bisect

SPEC = '''
offline_binary_search_tree_order_statistics_query(events)

Maintain a multiset of integers under interleaved insertion and order-statistics query events. A balanced search tree is only the implementation device; the answers are defined by the multiset semantics below.

Argument:
- events: a list of length n, where 0 <= n <= 200000. Each event is a tuple:
  - ("I", x): insert integer x into the multiset. x is in [-1000000000, 1000000000].
  - ("R", x): ask for the rank of x, i.e. the number of current multiset elements strictly less than x.
  - ("S", k): ask for the kth smallest current element, using 1-based indexing. k is an integer. If k < 1 or k > current multiset size, return None.
  - ("C", x): ask for the number of current multiset elements equal to x.

Return value:
- A list containing one answer for every query event, in the same order as the events. Insert events produce no output.

Rules:
- Duplicates are allowed and are counted separately.
- Rank uses strict less-than comparison.
- Select uses 1-based positions in sorted order.
- The solution must handle n = 200000 in about one second.

Worked example:
events = [("I", 5), ("I", 3), ("I", 7), ("R", 5), ("S", 2), ("C", 5), ("I", 5), ("R", 5), ("S", 3), ("S", 4)]
returns [1, 5, 1, 1, 5, 7]
'''

ENTRY = "offline_binary_search_tree_order_statistics_query"

def brute(events):
    import bisect
    a = []
    out = []
    for ev in events:
        op = ev[0]
        if op == "I":
            bisect.insort(a, ev[1])
        elif op == "R":
            out.append(bisect.bisect_left(a, ev[1]))
        elif op == "S":
            k = ev[1]
            if not isinstance(k, int) or isinstance(k, bool):
                out.append(None)
            elif k < 1 or k > len(a):
                out.append(None)
            else:
                out.append(a[k - 1])
        elif op == "C":
            x = ev[1]
            out.append(bisect.bisect_right(a, x) - bisect.bisect_left(a, x))
        else:
            raise ValueError("unknown event")
    return out

def gen_small(rng):
    events_list = [
        [],
        [("I", 0)],
        [("I", 5), ("R", 5)],
        [("I", 5), ("R", 4)],
        [("I", 5), ("R", 6)],
        [("I", 5), ("S", 1)],
        [("I", 5), ("S", 2)],
        [("I", 5), ("C", 5)],
        [("I", 5), ("I", 5), ("C", 5)],
        [("I", 5), ("I", 5), ("S", 2)],
        [("I", 5), ("I", 3), ("I", 7), ("S", 2)],
        [("I", 5), ("I", 3), ("I", 7), ("R", 5)],
        [("I", 9), ("I", 1), ("I", 5), ("S", 1), ("S", 2), ("S", 3)],
        [("I", -5), ("I", 5), ("R", 0)],
        [("I", -5), ("I", 5), ("R", -5)],
        [("I", -5), ("I", 5), ("R", 5)],
        [("I", 10), ("I", 20), ("I", 30), ("I", 40), ("S", 2), ("S", 3)],
        [("I", 1), ("I", 2), ("I", 3), ("R", 2), ("R", 3), ("R", 4)],
        [("I", 7), ("I", 7), ("I", 7), ("S", 3), ("R", 8), ("C", 7)],
        [("I", 100), ("I", 50), ("I", 75), ("S", 1), ("S", 2), ("S", 3)],
        [("I", 5), ("S", 0)],
        [("I", 5), ("S", -1)],
        [("I", 5), ("R", 5), ("R", 6), ("R", 4)],
        [("I", 5), ("I", 5), ("I", 5), ("R", 5), ("S", 3), ("C", 5)],
        [("I", 3), ("I", 1), ("I", 2), ("S", 1), ("S", 2), ("S", 3)],
        [("I", -100), ("I", 100), ("I", 0), ("R", 0), ("R", 100), ("S", 2)],
        [("I", 42), ("C", 42), ("C", 43), ("R", 43)],
        [("I", 1), ("I", 2), ("I", 3), ("I", 4), ("I", 5), ("S", 5), ("R", 6)],
        [("I", 9), ("I", 8), ("I", 7), ("I", 6), ("I", 5), ("S", 1), ("S", 5)],
        [("I", 5), ("I", 5), ("I", 5), ("I", 5), ("S", 4), ("S", 5)],
    ]
    return [(ev,) for ev in events_list]

def gen_large(rng):
    out = []
    for _ in range(3):
        n = 200000
        events = []
        for _i in range(n):
            r = rng.random()
            if r < 0.55:
                events.append(("I", rng.randint(-1000000000, 1000000000)))
            elif r < 0.75:
                events.append(("R", rng.randint(-1000000000, 1000000000)))
            elif r < 0.90:
                events.append(("S", rng.randint(1, n + 5)))
            else:
                events.append(("C", rng.randint(-1000000000, 1000000000)))
        out.append((events,))
    return out
