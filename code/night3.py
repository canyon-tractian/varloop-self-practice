"""Night 3: FRESH problems each night, pitched at what the model now just fails, with long attempts (time is free at night).

The night-1 model (hard2) is author and solver. Files in n3/. The old held-out problems and LeetCode stay the only tests.
  ideas  --ports ...   new problem ideas; the prompt shows which of last night's problems were too easy, the right level, out of reach
  write / build        same writer and judge-builder as night 1 (codehard.py); every new problem is practice
  first  --ports ...   one first try per new problem (3 passes, temperature 0, 4,000 tokens)     -> n3/first.jsonl
  search --ports ...   problems that FAILED the first try only: n independent attempts, 12,000-token cap -> n3/samples.jsonl
  fixit / hindsight / data   as night 2 (repair from tester feedback; rewrite repaired and over-long wins short; agreement filter)
"""
import argparse, collections, json, os, random, re, threading, zlib
import codehard, night2
from codedrill import chat, pmap

D = "n3"; codehard.D = D; codehard.P = D + "/progs"; night2.D = D; night2.PROB = D


def levels():
    """Last night's practice problems by how the current model did on them in 8 tries (and 24 on the stuck ones)."""
    desc = {i["name"]: i["desc"] for i in json.load(open("hard/ideas.json"))}
    wins, tries = collections.Counter(), collections.Counter()
    for r in night2.rows("n2/samples.jsonl"):
        tries[r["id"]] += 1; wins[r["id"]] += r["ok"]
    easy, right, out = [], [], []
    for i, n in tries.items():
        name = i[5:]
        if name not in desc: continue
        line = f"{name}: {desc[name]}"
        if n <= 8 and wins[i] >= 6: easy.append(line)
        elif 1 <= wins[i] <= 3: right.append(line)
        elif wins[i] == 0 and n >= 20: out.append(line)
    return easy, right, out


def ideas(ports, want):
    path = f"{D}/ideas.json"; old = [i["name"] for i in json.load(open("hard/ideas.json"))]; oldset = set(old)
    found = {i["name"]: i["desc"] for i in json.load(open(path))} if os.path.exists(path) else {}
    easy, right, out = levels(); print("calibration lists: too easy", len(easy), "| right level", len(right), "| out of reach", len(out), flush=True)
    wave = 0
    while len(found) < want and wave < 80:
        names = list(found)
        def one(k):
            rng = random.Random(wave * 100 + k); pick = lambda lst, n: "\n".join(rng.sample(lst, min(n, len(lst))))
            cal = ("How you did on problems from your last practice night.\nTOO EASY now (you solve these on nearly every try):\n" + pick(easy, 10)
                   + "\nTHE RIGHT LEVEL (you fail on most tries but sometimes solve):\n" + pick(right, 12)
                   + "\nOUT OF REACH for now (never solved in 24 tries):\n" + pick(out, 6)
                   + "\nSet new problems at the right level or slightly harder. They must be new problems, not variations of the ones above.\n")
            shown = rng.sample(old, min(120, len(old))) + rng.sample(names, min(120, len(names)))
            return chat(ports[k % len(ports)], codehard.IDEA.format(have=cal + "You already have these, so set new ones: " + ", ".join(shown) + ".\n"), 1.0, 3000)
        for text in pmap(one, list(range(2 * len(ports))), 2 * len(ports)):
            for line in (text or "").split("\n"):
                m = re.match(r"^[\W\d]*([a-z][a-z0-9_]{2,50})`?\s*:\s*(.{15,600})$", line.strip())
                if m and m.group(1) not in found and m.group(1) not in oldset: found[m.group(1)] = m.group(2).strip()
        wave += 1; print("wave", wave, "new problems so far", len(found), flush=True)
        json.dump([{"name": n, "desc": d} for n, d in found.items()], open(path, "w"), indent=1)


def build():
    codehard.build(10 ** 9); items = json.load(open(f"{D}/problems.json"))
    for it in items: it["split"] = "practice"
    json.dump(items, open(f"{D}/problems.json", "w")); print("all", len(items), "new problems are practice")


def first(ports):
    path = f"{D}/first.jsonl"; have = {r["id"] for r in night2.rows(path)}; lock = threading.Lock()
    def one(it):
        r = night2.call(ports[zlib.crc32(it["id"].encode()) % len(ports)], [{"role": "user", "content": it["q"]}], 0.0)
        r.update(id=it["id"], ok=bool(r["finish"] == "stop" and night2.benchlib.score(it, r["text"], "think")))
        with lock:
            with open(path, "a") as f: f.write(json.dumps(r) + "\n")
    pmap(one, [it for it in night2.practice() if it["id"] not in have], 8 * len(ports))
    f = night2.rows(path); print("first tries", len(f), "| passed", sum(r["ok"] for r in f), "| cut off", sum(r["finish"] == "length" for r in f))


def search(ports, n, temp, max_tokens):
    failed = {r["id"] for r in night2.rows(f"{D}/first.jsonl") if not r["ok"]}
    print("problems that failed the first try:", len(failed), flush=True)
    night2.attempts(ports, n, temp, False, max_tokens, failed)
    s = night2.rows(f"{D}/samples.jsonl"); print("of the first-try failures, solved by search:", len({r["id"] for r in s if r["ok"]}), "of", len(failed),
                                                 "| winning attempts longer than 4,000 tokens:", sum(r["ok"] and r["completion_tokens"] > 4000 for r in s))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("stage"); ap.add_argument("--ports", default="18771"); ap.add_argument("--want", type=int, default=1200)
    ap.add_argument("--n", type=int, default=6); ap.add_argument("--temp", type=float, default=0.8); ap.add_argument("--max-tokens", type=int, default=12000)
    ap.add_argument("--per", type=int, default=4)
    a = ap.parse_args(); os.makedirs(codehard.P, exist_ok=True); ports = [int(p) for p in a.ports.split(",")]
    if a.stage == "ideas": ideas(ports, a.want)
    elif a.stage == "write": codehard.write(ports)
    elif a.stage == "build": build()
    elif a.stage == "first": first(ports)
    elif a.stage == "search": search(ports, a.n, a.temp, a.max_tokens)
    elif a.stage == "fixit": night2.fixit(ports, 3, 3, a.temp)
    elif a.stage == "hindsight": night2.hindsight(ports)
    elif a.stage == "data": night2.data(a.per)
