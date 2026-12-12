"""Hard coding practice: problems the model expects to FAIL on a first try, still checkable, with search as the teacher.

A problem is checkable without a correct fast solution: the model writes a slow, obviously-correct brute force and input
makers. A candidate passes when it matches the brute force on small inputs AND finishes the large inputs inside the CPU limit.
Teacher = many independent 3-pass attempts per problem; the tests pick the winners (no feedback between attempts, so each
winner is a valid first-try example).

stages (files in hard/):
  ideas   --ports ...            -> hard/ideas.json
  write   --ports ...            -> hard/progs/<name>.py
  build                          -> hard/problems.json   (every 4th by name is held out, never trained on)
  sample  --ports ... --n 8      -> hard/samples.jsonl   (practice problems only, 3 passes, temperature 0.8)
  data    [--per 2]              -> hard/train.jsonl     (up to --per passing attempts per practice problem)
"""
import argparse, collections, json, os, re, threading
import benchlib, invlib, runcode
from codedrill import chat, pmap
TAIL = "\nReply with the full Python code in one ```python block. Standard library only; do not import sys or os (the checker rejects them)."

D = "hard"; P = D + "/progs"

IDEA = """You are setting hard Python programming problems for yourself to practise on.

Each problem is one pure function to write: plain inputs (numbers, strings, lists, tuples, dicts), a returned value, standard
library only. Choose problems you would expect to get WRONG on a first attempt: a slow brute-force solution is easy to write
and obviously correct, but the task requires a solution that is also fast enough for large inputs, or the rules are intricate
enough that a careless solution fails some cases. Competitive-programming difficulty, not textbook exercises.

List 15 different problems. Make them differ in the technique needed, not just in wording.
{have}One per line, in the form `function_name: one-sentence description`, with the name in lowercase_snake_case. No other text."""

WRITE = """Write up this hard Python programming problem you set for yourself:

{name}: {desc}

Reply with one python code block that defines exactly these five things:

SPEC = '''...'''
# The complete task statement a solver will see: the function signature `{name}(...)`, exactly what it must return, every
# rule, the input size limits (the solution must handle the largest sizes in about a second), and one worked example.
# Do not include or hint at the solution.

ENTRY = "{name}"

def brute(...):
    # A slow but OBVIOUSLY CORRECT solution with the same arguments as {name}: direct enumeration or simulation, no cleverness.
    # It only needs to be fast on small inputs. Correctness matters more than anything else here.

def gen_small(rng):
    # rng is a random.Random. Return a list of at least 25 argument tuples, small enough that brute() takes a few
    # milliseconds each. Include edge cases (empty, single element, ties, extremes).

def gen_large(rng):
    # Return a list of 3 argument tuples at the largest sizes SPEC allows, where brute() would be far too slow
    # but a good solution finishes all three in about a second in total.

Rules: arguments and return values must be plain Python literals (int, float, str, bool, None, list, tuple, dict).
Use only these modules: random, math, itertools, collections, string, re, fractions, functools, heapq, bisect.
No files, no input(), no eval, exec, open or getattr. Do NOT define {name} itself. Reply with the code block and nothing else."""

# appended after the candidate's code: the problem program (brute + makers), then the checks
CHECKS = '''
import random as _r, copy as _c
def _eq(a, b):
    if isinstance(a, float) or isinstance(b, float):
        try: return abs(a - b) <= 1e-6 * max(1, abs(a), abs(b))
        except Exception: return False
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)): return len(a) == len(b) and all(_eq(x, y) for x, y in zip(a, b))
    return a == b
_cand = {entry}
for _a in list(gen_small(_r.Random(0)))[:40]:
    if not isinstance(_a, tuple): _a = (_a,)
    assert _eq(_cand(*_c.deepcopy(_a)), brute(*_c.deepcopy(_a)))
for _a in list(gen_large(_r.Random(1)))[:3]:
    if not isinstance(_a, tuple): _a = (_a,)
    _cand(*_a)
'''
SMALL_ONLY = CHECKS.split("for _a in list(gen_large")[0]
PROBE = '''
import json as _j, random as _r, copy as _c
_s = [(_a if isinstance(_a, tuple) else (_a,)) for _a in list(gen_small(_r.Random(0)))[:40]]
_l = [(_a if isinstance(_a, tuple) else (_a,)) for _a in list(gen_large(_r.Random(1)))[:3]]
print("\\n" + _j.dumps({"entry": ENTRY, "spec": SPEC, "small": len(_s), "large": len(_l), "outs": [repr(brute(*_c.deepcopy(_a))) for _a in _s],
                         "large_size": sum(len(repr(_a)) for _a in _l)}))
'''


def ideas(ports, want):
    path = f"{D}/ideas.json"
    found = {i["name"]: i["desc"] for i in json.load(open(path))} if os.path.exists(path) else {}
    wave = 0
    while len(found) < want and wave < 60:
        names = list(found)
        def one(k):
            shown = names[-200:] if k % 2 else names[::max(1, len(names) // 200)]
            have = ("You already have these, so set new ones: " + ", ".join(shown) + ".\n") if shown else ""
            return chat(ports[k % len(ports)], IDEA.format(have=have), 1.0, 3000)
        for text in pmap(one, list(range(2 * len(ports))), 2 * len(ports)):
            for line in (text or "").split("\n"):
                m = re.match(r"^[\W\d]*([a-z][a-z0-9_]{2,50})`?\s*:\s*(.{15,600})$", line.strip())
                if m and m.group(1) not in found: found[m.group(1)] = m.group(2).strip()
        wave += 1; print("wave", wave, "problems so far", len(found), flush=True)
        json.dump([{"name": n, "desc": d} for n, d in found.items()], open(path, "w"), indent=1)


def write(ports):
    todo = [i for i in json.load(open(f"{D}/ideas.json")) if not os.path.exists(f"{P}/{i['name']}.py")]
    for k, i in enumerate(todo): i["port"] = ports[k % len(ports)]
    def one(i):
        code = runcode.extract(chat(i["port"], WRITE.format(name=i["name"], desc=i["desc"]), 0.3, 12000))
        if all(x in code for x in ("SPEC", "def brute", "def gen_small", "def gen_large")) and f"def {i['name']}(" not in code:
            open(f"{P}/{i['name']}.py", "w").write(code)
    pmap(one, todo, 8 * len(ports))
    print("written:", len(os.listdir(P)), "of", len(json.load(open(f"{D}/ideas.json"))))


def make_item(name):
    code = open(f"{P}/{name}.py").read()
    if runcode.BLOCKED.search(code): return None, "uses a blocked call"
    a = invlib._run(code, PROBE, None)
    if not isinstance(a, dict): return None, "brute force or input makers crashed or timed out"
    if a != invlib._run(code, PROBE, None): return None, "not repeatable"
    spec, entry = str(a["spec"]).strip(), a["entry"]
    if entry != name or entry not in spec: return None, "statement does not name the function"
    if not 80 <= len(spec) <= 5000: return None, "statement too short or too long"
    if a["small"] < 15 or a["large"] < 1: return None, "too few test inputs"
    if len(set(a["outs"])) < 5: return None, "outputs barely vary (guessable)"
    tests = code + CHECKS.format(entry=entry)
    alias = f"```python\ndef {entry}(*a):\n    return brute(*a)\n```"      # the brute force standing in as the candidate
    if not runcode.passes(alias, code + SMALL_ONLY.format(entry=entry)): return None, "brute force fails on its own small inputs"
    hard = not runcode.passes(alias, tests)                                # True when brute force is too slow for the large inputs
    if runcode.passes(f"```python\ndef {entry}(*a):\n    return None\n```", tests): return None, "tests pass a do-nothing function"
    return {"fam": "codeinv", "q": spec + TAIL, "ans": "", "meta": {"name": name, "brute_too_slow": hard}, "tests": tests}, None


def build(held_every):
    names = sorted(f[:-3] for f in os.listdir(P) if f.endswith(".py"))
    got = pmap(make_item, names, 12)
    items, bad = [], {}
    for n, g in zip(names, got):
        if g and g[0]:
            it = g[0]; it["id"] = "hard-" + n; items.append(it)
        else: bad[n] = (g[1] if g else "error")
    for k, it in enumerate(items): it["split"] = "held" if k % held_every == 0 else "practice"
    json.dump(items, open(f"{D}/problems.json", "w")); json.dump(bad, open(f"{D}/bad.json", "w"), indent=1)
    print(len(items), "usable problems of", len(names), "| held-out", sum(i["split"] == "held" for i in items),
          "| brute force too slow for the large inputs on", sum(i["meta"]["brute_too_slow"] for i in items))
    print("dropped:", dict(collections.Counter(bad.values()).most_common()))


def sample(ports, n, temp, effort, max_tokens):
    """n independent 3-pass attempts per practice problem; one JSON line each, restartable."""
    probs = [i for i in json.load(open(f"{D}/problems.json")) if i["split"] == "practice"]
    path = f"{D}/samples.jsonl"
    done = collections.Counter(json.loads(l)["id"] for l in open(path)) if os.path.exists(path) else collections.Counter()
    todo = [(it, k) for it in probs for k in range(done[it["id"]], n)]
    lock = threading.Lock()
    def one(job):
        it, k = job; port = ports[hash((it["id"], k)) % len(ports)]
        r = benchlib.post(port, "/v1/chat/completions", {"model": "m", "messages": [{"role": "user", "content": it["q"]}],
                          "max_tokens": max_tokens, "temperature": temp, "reasoning_effort": effort})
        c, u = r["choices"][0], r["usage"]; text = c["message"].get("content") or ""
        row = {"id": it["id"], "fam": "codeinv", "k": k, "ok": bool(c.get("finish_reason") == "stop" and benchlib.score(it, text, "think")),
               "finish": c.get("finish_reason"), "prompt_tokens": u["prompt_tokens"], "completion_tokens": u["completion_tokens"],
               "text": text, "reasoning": c["message"].get("reasoning_content") or ""}
        with lock:
            with open(path, "a") as f: f.write(json.dumps(row) + "\n")
    pmap(one, todo, 8 * len(ports))
    rows = [json.loads(l) for l in open(path)]
    solved = {r["id"] for r in rows if r["ok"]}
    print("attempts", len(rows), "passing", sum(r["ok"] for r in rows), "| practice problems with at least one passing attempt", len(solved), "of", len(probs))


def data(per):
    rows = [json.loads(l) for l in open(f"{D}/samples.jsonl")]
    took, keep = collections.Counter(), []
    for r in sorted(rows, key=lambda r: (r["id"], r["completion_tokens"])):      # shortest passing attempts first
        if r["ok"] and took[r["id"]] < per:
            took[r["id"]] += 1; r = dict(r); r["sample_of"] = r["id"]; keep.append(r)
    open(f"{D}/train.jsonl", "w").write("".join(json.dumps(r) + "\n" for r in keep))
    print("training rows:", len(keep), "from", len(took), "problems")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("stage"); ap.add_argument("--ports", default="18773")
    ap.add_argument("--want", type=int, default=900); ap.add_argument("--held-every", type=int, default=4)
    ap.add_argument("--n", type=int, default=8); ap.add_argument("--temp", type=float, default=0.8); ap.add_argument("--effort", default="low")
    ap.add_argument("--max-tokens", type=int, default=4000); ap.add_argument("--per", type=int, default=2)
    a = ap.parse_args(); os.makedirs(P, exist_ok=True); ports = [int(p) for p in a.ports.split(",")]
    if a.stage == "ideas": ideas(ports, a.want)
    elif a.stage == "write": write(ports)
    elif a.stage == "build": build(a.held_every)
    elif a.stage == "sample": sample(ports, a.n, a.temp, a.effort, a.max_tokens)
    elif a.stage == "data": data(a.per)
