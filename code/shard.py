"""usage: shard.py <items.json> <n> <prefix> [per_family]  -- split a task file into n files (round-robin inside each family)."""
import json, sys, collections
items, n, prefix = json.load(open(sys.argv[1])), int(sys.argv[2]), sys.argv[3]
per = int(sys.argv[4]) if len(sys.argv) > 4 else 10 ** 9
c, out = collections.Counter(), [[] for _ in range(n)]
for it in items:
    if c[it["fam"]] < per: out[c[it["fam"]] % n].append(it); c[it["fam"]] += 1
for k, s in enumerate(out): json.dump(s, open(f"{prefix}{k}.json", "w"))
print({k: len(s) for k, s in enumerate(out)})
