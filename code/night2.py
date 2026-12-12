"""Second night of hard coding practice, on top of the first, with uglier strategies.

The night-1 model is the one working. On the same practice problems (held-out problems are never touched):
  attempts  --ports ... --n 8    8 fresh independent 3-pass attempts per practice problem           -> n2/samples.jsonl
  attempts  --n 24 --unsolved    keep trying, only on problems no attempt of either night has solved
  fixit     --ports ...          for problems still unsolved: show the model what failed, let it repair
                                 (up to 3 repair turns per failed attempt, up to 3 attempts per problem) -> n2/fixit.jsonl
  hindsight --ports ...          a repaired solution is not a first-try example, so the model writes the
                                 thinking that leads to it from scratch; that + the tested code is the row  -> n2/hindsight.jsonl
  data      [--per 4]            winners that AGREE with each other on the large inputs (large inputs are
                                 only timed by the judge, so agreement is the correctness check)          -> n2/train.jsonl
"""
import argparse, collections, json, os, subprocess, sys, tempfile, threading, zlib
import benchlib, runcode
from codedrill import pmap

D = "n2"; PROB = "hard"; LONG = 3600   # PROB: where the problems live; LONG: winners longer than this get rewritten short
EQ = '''
def _eq(a, b):
    if isinstance(a, float) or isinstance(b, float):
        try: return abs(a - b) <= 1e-6 * max(1, abs(a), abs(b))
        except Exception: return False
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)): return len(a) == len(b) and all(_eq(x, y) for x, y in zip(a, b))
    return a == b
'''
DIAG = EQ + '''
import json as _j, random as _r, copy as _c
_cand = {entry}; _res = {{"stage": "ok"}}
for _a in list(gen_small(_r.Random(0)))[:40]:
    if not isinstance(_a, tuple): _a = (_a,)
    _exp = brute(*_c.deepcopy(_a))
    try: _got = _cand(*_c.deepcopy(_a))
    except Exception as _e:
        _res = {{"stage": "small", "args": repr(_a)[:600], "expected": repr(_exp)[:300], "error": type(_e).__name__ + ": " + str(_e)[:200]}}; break
    if not _eq(_got, _exp):
        _res = {{"stage": "small", "args": repr(_a)[:600], "expected": repr(_exp)[:300], "got": repr(_got)[:300]}}; break
if _res["stage"] == "ok":
    print("\\n" + _j.dumps({{"stage": "large"}}), flush=True)
    for _a in list(gen_large(_r.Random(1)))[:3]:
        if not isinstance(_a, tuple): _a = (_a,)
        _cand(*_a)
print("\\n" + _j.dumps(_res))
'''
SIG = '''
import json as _j, random as _r, zlib as _z
_out = []
for _a in list(gen_large(_r.Random(1)))[:3]:
    if not isinstance(_a, tuple): _a = (_a,)
    _out.append(_z.crc32(repr({entry}(*_a)).encode()))
print("\\n" + _j.dumps(_out))
'''
HIND = """Here is a programming problem and a correct, tested solution to it.

PROBLEM:
{q}

SOLUTION:
```python
{code}
```

Write the thinking that leads from the problem to this solution, as if you were solving it from scratch: the key
observations, the algorithm and why it is fast enough, and the edge cases. Under 400 words. Do not mention that you were
given a solution. Reply with the thinking only."""


def program(item): return open(f"{PROB}/progs/{item['id'][5:]}.py").read()
def entry(item): return item["id"][5:]


def run(code, tail):
    """(return code or None on timeout, stdout, stderr) for candidate code + the problem program + a driver, in the guard."""
    if runcode.BLOCKED.search(code): return 1, "", "uses a blocked import or call (sys, os, open, eval, getattr and similar are not allowed)"
    with tempfile.TemporaryDirectory() as d:
        try:
            r = subprocess.run([sys.executable, "-I", "-"], input=(runcode.GUARD + code + "\n" + tail).encode(), cwd=d, timeout=12,
                               capture_output=True, env={"PATH": "/usr/bin:/bin"})
            return r.returncode, r.stdout.decode(errors="replace"), r.stderr.decode(errors="replace")
        except subprocess.TimeoutExpired as e:
            return None, (e.stdout or b"").decode(errors="replace"), ""


def feedback(item, text):
    """None if the reply passes; otherwise a short description of what failed, as a tester would report it."""
    if benchlib.score(item, text, "think"): return None
    rc, out, err = run(runcode.extract(text), program(item) + DIAG.format(entry=entry(item)))
    last = None
    for line in out.strip().split("\n")[::-1]:
        try: last = json.loads(line); break
        except Exception: continue
    if last and last.get("stage") == "small":
        what = f"it raised {last['error']}" if "error" in last else f"it returned {last['got']}"
        return f"Your code is wrong on this input: arguments {last['args']}. The correct result is {last['expected']} but {what}."
    if last and last.get("stage") == "large": return "Your code is correct on the small inputs but too slow: it did not finish the largest inputs within the time limit."
    if last and last.get("stage") == "ok": return "Your code passed when run again; reply with the same code."
    return "Your code did not run: " + (err.strip().split("\n")[-1][:300] if err.strip() else "it crashed or ran out of time before any test finished.")


def call(port, messages, temp, max_tokens=4000):
    r = benchlib.post(port, "/v1/chat/completions", {"model": "m", "messages": messages, "max_tokens": max_tokens, "temperature": temp, "reasoning_effort": "low"})
    c, u = r["choices"][0], r["usage"]
    return {"text": c["message"].get("content") or "", "reasoning": c["message"].get("reasoning_content") or "", "finish": c.get("finish_reason"),
            "prompt_tokens": u["prompt_tokens"], "completion_tokens": u["completion_tokens"]}


def practice(): return [i for i in json.load(open(f"{PROB}/problems.json")) if i["split"] == "practice"]
def rows(path): return [json.loads(l) for l in open(path)] if os.path.exists(path) else []


def attempts(ports, n, temp, unsolved=False, max_tokens=4000, ids=None):
    path = f"{D}/samples.jsonl"; done = collections.Counter(r["id"] for r in rows(path)); skip = solved_ids() if unsolved else set()
    todo = [(it, k) for it in practice() if it["id"] not in skip and (ids is None or it["id"] in ids) for k in range(done[it["id"]], n)]; lock = threading.Lock()
    def one(job):
        it, k = job
        r = call(ports[zlib.crc32(f"{it['id']}{k}".encode()) % len(ports)], [{"role": "user", "content": it["q"]}], temp, max_tokens)
        r.update(id=it["id"], fam="codeinv", k=k, ok=bool(r["finish"] == "stop" and benchlib.score(it, r["text"], "think")))
        with lock:
            with open(path, "a") as f: f.write(json.dumps(r) + "\n")
    pmap(one, todo, 8 * len(ports))
    s = rows(path); print("attempts", len(s), "passing", sum(r["ok"] for r in s), "| practice problems solved", len({r["id"] for r in s if r["ok"]}), "of", len(practice()))


def solved_ids():
    return {r["id"] for r in rows(f"{PROB}/samples.jsonl") + (rows(f"{D}/samples.jsonl") if D != PROB else []) if r["ok"]}


def fixit(ports, per_problem, turns, temp):
    path = f"{D}/fixit.jsonl"; solved = solved_ids(); seen = {(r["id"], r["k"]) for r in rows(path)}
    fails = collections.defaultdict(list)
    for r in rows(f"{D}/samples.jsonl"):
        if r["id"] not in solved and r["finish"] == "stop" and r["text"].strip() and len(fails[r["id"]]) < per_problem: fails[r["id"]].append(r)
    items = {i["id"]: i for i in practice()}
    todo = [(items[i], r) for i, lst in fails.items() for r in lst if (i, r["k"]) not in seen]; lock = threading.Lock()
    print("unsolved practice problems:", len([i for i in items if i not in solved]), "| with a finished failed attempt to repair:", len(fails), "| repair chains to run:", len(todo), flush=True)
    def one(job):
        it, r = job; port = ports[zlib.crc32(f"{it['id']}{r['k']}".encode()) % len(ports)]
        msgs = [{"role": "user", "content": it["q"]}]; text = r["text"]; out = {"id": it["id"], "k": r["k"], "ok": False, "turns": 0, "tokens": 0, "code": ""}
        for t in range(turns):
            fb = feedback(it, text)
            if fb is None: out.update(ok=True, code=runcode.extract(text)); break
            msgs += [{"role": "assistant", "content": text}, {"role": "user", "content": fb + " Fix it. Reply with the full corrected code in one ```python block."}]
            a = call(port, msgs, temp); out["turns"] += 1; out["tokens"] += a["completion_tokens"]
            if a["finish"] != "stop" or not a["text"].strip(): break
            text = a["text"]
        else:
            if feedback(it, text) is None: out.update(ok=True, code=runcode.extract(text))
        with lock:
            with open(path, "a") as f: f.write(json.dumps(out) + "\n")
    pmap(one, todo, 8 * len(ports))
    f = rows(path); print("repair chains", len(f), "ending in a pass", sum(r["ok"] for r in f), "| problems newly solved by repair", len({r["id"] for r in f if r["ok"]}))


def hindsight(ports, per=3):
    """Rows for wins that are not usable first-try examples as they stand: repaired answers, and winners too long to train on."""
    path = f"{D}/hindsight.jsonl"; have = {(r["id"], r.get("crc")) for r in rows(path)}; items = {i["id"]: i for i in practice()}
    samples = rows(f"{D}/samples.jsonl"); short = {r["id"] for r in samples if r["ok"] and r["completion_tokens"] <= LONG}
    cands = collections.defaultdict(dict)
    for r in rows(f"{D}/fixit.jsonl"):
        if r["ok"] and r["code"].strip(): cands[r["id"]][zlib.crc32(r["code"].encode())] = r["code"]
    for r in samples:
        if r["ok"] and r["id"] not in short:
            code = runcode.extract(r["text"]); cands[r["id"]][zlib.crc32(code.encode())] = code
    jobs = [(i, c, code) for i, d in cands.items() for c, code in sorted(d.items(), key=lambda x: len(x[1]))[:per] if (i, c) not in have and (i, None) not in have]
    lock = threading.Lock()
    def one(job):
        i, c, code = job
        a = call(ports[zlib.crc32(i.encode()) % len(ports)], [{"role": "user", "content": HIND.format(q=items[i]["q"], code=code)}], 0.3, 2000)
        if a["finish"] != "stop" or len(a["text"].strip()) < 100: return
        row = {"id": i, "crc": c, "fam": "codeinv", "source": "rewritten", "ok": True, "finish": "stop", "reasoning": a["text"].strip(),
               "text": "```python\n" + code.strip() + "\n```", "completion_tokens": a["completion_tokens"]}
        with lock:
            with open(path, "a") as f: f.write(json.dumps(row) + "\n")
    pmap(one, jobs, 8 * len(ports))
    print("rewritten rows:", len(rows(path)), "for", len({r["id"] for r in rows(path)}), "problems")


def signature(item, text):
    rc, out, _ = run(runcode.extract(text), program(item) + SIG.format(entry=entry(item)))
    if rc != 0: return None
    try: return tuple(json.loads(out.strip().split("\n")[-1]))
    except Exception: return None


def data(per):
    items = {i["id"]: i for i in practice()}; by = collections.defaultdict(list)
    for r in rows(f"{D}/samples.jsonl"):
        if r["ok"] and r["completion_tokens"] <= LONG: by[r["id"]].append(r)
    for r in rows(f"{D}/hindsight.jsonl"): by[r["id"]].append(r)
    jobs = [(i, r) for i, lst in by.items() for r in lst]
    sigs = pmap(lambda j: signature(items[j[0]], j[1]["text"]), jobs, 12)
    keep, dropped, single = [], 0, 0
    grouped = collections.defaultdict(lambda: collections.defaultdict(list))
    for (i, r), s in zip(jobs, sigs): grouped[i][s].append(r)
    for i, g in grouped.items():
        n = sum(len(v) for v in g.values())
        if n == 1: single += 1
        real = {s: v for s, v in g.items() if s is not None} or g
        top = max(real.values(), key=len)                      # the largest group of winners that agree on the large inputs
        if n > 1 and len(top) == 1 and len(real) > 1: dropped += n; continue      # every winner disagrees with every other: trust none
        dropped += n - len(top)
        keep += sorted(top, key=lambda r: r["completion_tokens"])[:per]
    open(f"{D}/train.jsonl", "w").write("".join(json.dumps(r) + "\n" for r in keep))
    print("training rows:", len(keep), "from", len({r["id"] for r in keep}), "problems | of which repaired-then-rewritten:", sum(bool(r.get("source")) for r in keep),
          "| winners dropped for disagreeing on the large inputs:", dropped, "| problems with a single unchecked winner:", single)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("stage"); ap.add_argument("--ports", default="18771")
    ap.add_argument("--n", type=int, default=8); ap.add_argument("--temp", type=float, default=0.8); ap.add_argument("--per", type=int, default=4)
    ap.add_argument("--unsolved", action="store_true"); ap.add_argument("--per-problem", type=int, default=3); ap.add_argument("--turns", type=int, default=3)
    a = ap.parse_args(); os.makedirs(D, exist_ok=True); ports = [int(p) for p in a.ports.split(",")]
    if a.stage == "attempts": attempts(ports, a.n, a.temp, a.unsolved)
    elif a.stage == "fixit": fixit(ports, a.per_problem, a.turns, a.temp)
    elif a.stage == "hindsight": hindsight(ports)
    elif a.stage == "data": data(a.per)
