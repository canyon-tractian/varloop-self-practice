"""Model-authored coding practice: the model sets its own programming exercises, nobody else writes them.

stages (files in code/):
  ideas   --ports ...   the model lists exercises for itself                              -> code/ideas.json
  write   --ports ...   for each: the task statement, a reference solution, an input maker  -> code/progs/<name>.py
  build                 run each in the guard; tests = reference outputs on its own inputs  -> code/problems.json (+ practice / held-out split)
  outside               full HumanEval + MBPP sanitized in the bench's format (never trained on) -> code/outside.json
  data                  training rows = practice exercises the model solved at 3 passes     -> code/train_d3.jsonl
A training row is kept only when the model's independent 3-pass solution passes the tests made from its own
reference solution: two separate derivations from the same statement agree.
"""
import argparse, ast, glob, json, os, re, threading
import benchlib, invlib, runcode

D = "code"; P = D + "/progs"
TAIL = "\nReply with the full Python code in one ```python block."

IDEA = """You are setting Python programming exercises for yourself to practise on.

Each exercise is one pure function to write: plain inputs (numbers, strings, lists, tuples, dicts), a returned value, no files,
no printing, no randomness, standard library only, solvable in under 50 lines. Choose exercises where care is needed to get
every case right: the kind you solve correctly when you work slowly and get wrong when you rush.

List 15 different exercises. Make them differ in what they ask for, not just in wording.
{have}One per line, in the form `function_name: one-sentence description`, with the name in lowercase_snake_case. No other text."""

WRITE = """Write up this Python programming exercise you set for yourself:

{name}: {desc}

Reply with one python code block that defines exactly these four things:

SPEC = '''...'''
# The complete task statement a solver will see: the function signature, exactly what it must return, every rule and edge
# case needed to get it right, and one worked example. Do not include the solution.

ENTRY = "{name}"

def {name}(...):
    # your correct reference solution

def gen_inputs(rng):
    # rng is a random.Random. Return a list of at least 15 argument tuples for {name}, e.g. [(arr, k), ...] or [(s,), ...].
    # Cover edge cases and some larger cases. Keep each case small enough to run in well under a second.

Rules: arguments and return values must be plain Python literals (int, float, str, bool, None, list, tuple, dict).
Use only these modules: random, math, itertools, collections, string, re, fractions, functools, heapq, bisect.
No files, no input(), no eval, exec, open or getattr. Reply with the code block and nothing else."""

DRIVER = '''
import json as _j, random as _r, copy as _c
_f = globals()[ENTRY]; _cases = []
for _a in list(gen_inputs(_r.Random(0)))[:40]:
    if not isinstance(_a, tuple): _a = (_a,)
    _cases.append([repr(_a), repr(_f(*_c.deepcopy(_a)))])
print("\\n" + _j.dumps({"entry": ENTRY, "spec": SPEC, "cases": _cases}))
'''
EQ = '''def _eq(a, b):
    if isinstance(a, float) or isinstance(b, float):
        try: return abs(a - b) <= 1e-6 * max(1, abs(a), abs(b))
        except Exception: return False
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)): return len(a) == len(b) and all(_eq(x, y) for x, y in zip(a, b))
    return a == b
'''


def chat(port, prompt, temp, max_tokens):
    r = benchlib.post(port, "/v1/chat/completions", {"model": "m", "messages": [{"role": "user", "content": prompt}],
                      "max_tokens": max_tokens, "temperature": temp, "reasoning_effort": "medium"})
    return r["choices"][0]["message"].get("content") or ""


def pmap(fn, xs, n):
    out, lock, nxt = [None] * len(xs), threading.Lock(), [0]
    def work():
        while True:
            with lock:
                i = nxt[0]; nxt[0] += 1
            if i >= len(xs): return
            try: out[i] = fn(xs[i])
            except Exception as e: print("failed", i, repr(e)[:120], flush=True)
    ts = [threading.Thread(target=work) for _ in range(n)]
    for t in ts: t.start()
    for t in ts: t.join()
    return out


def ideas(ports, want):
    path = f"{D}/ideas.json"
    found = {i["name"]: i["desc"] for i in json.load(open(path))} if os.path.exists(path) else {}
    wave = 0
    while len(found) < want and wave < 60:
        names = list(found)
        def one(k):
            shown = names[-200:] if k % 2 else names[::max(1, len(names) // 200)]   # two different reminders of what exists
            have = ("You already have these, so set new ones: " + ", ".join(shown) + ".\n") if shown else ""
            return chat(ports[k % len(ports)], IDEA.format(have=have), 1.0, 3000)
        for text in pmap(one, list(range(2 * len(ports))), 2 * len(ports)):
            for line in (text or "").split("\n"):
                m = re.match(r"^[\W\d]*([a-z][a-z0-9_]{2,50})`?\s*:\s*(.{15,500})$", line.strip())
                if m and m.group(1) not in found: found[m.group(1)] = m.group(2).strip()
        wave += 1; print("wave", wave, "exercises so far", len(found), flush=True)
        json.dump([{"name": n, "desc": d} for n, d in found.items()], open(path, "w"), indent=1)


def write(ports):
    todo = [i for i in json.load(open(f"{D}/ideas.json")) if not os.path.exists(f"{P}/{i['name']}.py")]
    for k, i in enumerate(todo): i["port"] = ports[k % len(ports)]
    def one(i):
        code = runcode.extract(chat(i["port"], WRITE.format(name=i["name"], desc=i["desc"]), 0.3, 10000))
        if "SPEC" in code and "def gen_inputs" in code and f"def {i['name']}" in code:
            open(f"{P}/{i['name']}.py", "w").write(code)
    pmap(one, todo, 8 * len(ports))
    print("written:", len(os.listdir(P)), "of", len(json.load(open(f"{D}/ideas.json"))))


def make_item(name):
    """(item, None) or (None, reason)."""
    code = open(f"{P}/{name}.py").read()
    if runcode.BLOCKED.search(code): return None, "uses a blocked call"
    a = invlib._run(code, DRIVER, None)
    if not isinstance(a, dict): return None, "crashed or timed out"
    if a != invlib._run(code, DRIVER, None): return None, "not repeatable"
    spec, entry, cases = str(a["spec"]).strip(), a["entry"], a["cases"]
    if entry != name or entry not in spec: return None, "statement does not name the function"
    if not 80 <= len(spec) <= 4000: return None, "statement too short or too long"
    if len(cases) < 10: return None, "fewer than 10 test inputs"
    try:
        for args, exp in cases: ast.literal_eval(args); ast.literal_eval(exp)
    except Exception: return None, "inputs or outputs are not plain literals"
    if len({exp for _, exp in cases}) < 4: return None, "outputs barely vary (guessable)"
    if sum(len(x) + len(y) for x, y in cases) > 60000: return None, "test cases too large"
    tests = EQ + "".join(f"assert _eq({entry}(*{args}), {exp})\n" for args, exp in cases)
    if not runcode.passes("```python\n" + code + "\n```", tests): return None, "reference fails its own tests"
    if runcode.passes(f"```python\ndef {entry}(*a, **k):\n    return None\n```", tests): return None, "tests pass a do-nothing function"
    return {"fam": "codeinv", "q": spec + TAIL, "ans": "", "meta": {"name": name, "cases": len(cases)}, "tests": tests}, None


def build(held_every):
    names = sorted(f[:-3] for f in os.listdir(P) if f.endswith(".py"))
    got = pmap(make_item, names, 16)
    items, bad = [], {}
    for n, g in zip(names, got):
        if g and g[0]:
            it = g[0]; it["id"] = "codeinv-" + n; items.append(it)
        else: bad[n] = (g[1] if g else "error")
    # every held_every-th exercise (by name) is never trained on
    for k, it in enumerate(items): it["split"] = "held" if k % held_every == 0 else "practice"
    json.dump(items, open(f"{D}/problems.json", "w")); json.dump(bad, open(f"{D}/bad.json", "w"), indent=1)
    import collections
    print(len(items), "usable exercises of", len(names), "| held-out", sum(i["split"] == "held" for i in items))
    print("dropped:", dict(collections.Counter(bad.values()).most_common()))


def outside(heval, mbpp_glob):
    import pandas as pd
    items = []
    for i, row in enumerate(pd.read_parquet(heval).itertuples()):
        q = "Complete this Python function. Reply with the full function in one ```python block.\n\n" + row.prompt
        items.append({"id": f"hevalfull-{i}", "fam": "heval", "q": q, "ans": "", "meta": {"src": row.task_id}, "tests": row.test + f"\ncheck({row.entry_point})\n", "split": "outside"})
    k = 0
    for path in sorted(glob.glob(mbpp_glob)):
        for row in pd.read_parquet(path).itertuples():
            tests = list(row.test_list)
            q = f"{row.prompt}\nYour code must pass this test: {tests[0]}\nReply with the full Python code in one ```python block."
            items.append({"id": f"mbppfull-{k}", "fam": "mbpp", "q": q, "ans": "", "meta": {"src": int(row.task_id)}, "tests": "\n".join(list(row.test_imports) + tests) + "\n", "split": "outside"}); k += 1
    json.dump(items, open(f"{D}/outside.json", "w")); print("outside tasks:", len(items), "(HumanEval", sum(i["fam"] == "heval" for i in items), "+ MBPP", k, ")")


def data():
    split = {i["id"]: i["split"] for i in json.load(open(f"{D}/problems.json"))}
    rows = {}
    for p in sorted(glob.glob(f"{D}/own_d3.part*.jsonl")):
        for l in open(p):
            r = json.loads(l); rows[r["id"]] = r
    keep = [r for r in rows.values() if split.get(r["id"]) == "practice" and r["ok"] and r["finish"] == "stop"]
    open(f"{D}/train_d3.jsonl", "w").write("".join(json.dumps(r) + "\n" for r in keep))
    print("training rows:", len(keep), "of", sum(split.get(i) == "practice" for i in rows), "practice exercises solved at 3 passes")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("stage"); ap.add_argument("--ports", default="18773")
    ap.add_argument("--want", type=int, default=1500); ap.add_argument("--held-every", type=int, default=4)
    ap.add_argument("--heval", default=""); ap.add_argument("--mbpp", default="")
    a = ap.parse_args(); os.makedirs(P, exist_ok=True); ports = [int(p) for p in a.ports.split(",")]
    if a.stage == "ideas": ideas(ports, a.want)
    elif a.stage == "write": write(ports)
    elif a.stage == "build": build(a.held_every)
    elif a.stage == "outside": outside(a.heval, a.mbpp)
    elif a.stage == "data": data()
