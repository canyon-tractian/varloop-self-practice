"""Model-authored practice: the model designs its own drills (task maker + answer checker), nobody else writes them.

stages (each reads the previous stage's files in invent/):
  ideas     --port P            the model lists drill ideas                         -> invent/ideas.json
  programs  --port P            the model writes make() and check() for each idea    -> invent/types/<name>.py
  validate                      run each program in the guard; drop broken ones      -> invent/valid.json, invent/probe.json
  select                        from the model's own 1-pass and 3-pass probe results -> invent/selected.json
  build                         fresh held-out and practice instances                -> invent/heldout.json, invent/practice.json
The only signal used to pick drills is the model's own results on its own drills (right at 3 passes, wrong at 1).
"""
import argparse, json, os, re, threading
import benchlib, invlib, runcode

D = "invent"; T = D + "/types"

IDEA = """You are designing practice drills for yourself.

A drill is a kind of task where:
- a short Python program can make endless fresh instances from a random seed and compute the exact correct answer for each, and
- solving one instance takes you many careful steps: the kind of task you get right when you work slowly and wrong when you rush.

List 12 different drill ideas. Make them differ from each other in the skill they exercise, not just in surface wording.
{have}One per line, in the form `name: one-sentence description`, with the name in lowercase_snake_case. No other text."""

PROG = """Write the Python program for this practice drill you designed for yourself:

{name}: {desc}

The program must define exactly these two functions:

def make(rng):
    # rng is a random.Random. Return (question, answer), both strings.
    # question: a complete, self-contained task under 2000 characters that states exactly what format the final answer must be in.
    # answer: the exact correct answer, computed by the program.

def check(answer, reply):
    # answer is what make() returned; reply is the full text of a solver's final reply.
    # Return True only if the reply gives the correct answer. Be strict about correctness, tolerant about surrounding words.

Rules:
- Instances must need many careful steps to solve, so that rushing gives a wrong answer, but must always be solvable from the question alone.
- Different seeds must give different instances with different answers.
- Use only these modules: random, math, itertools, collections, string, re, fractions, functools, heapq. No files, no input(), no eval, exec, open or getattr.
- check(answer, answer) must be True, and check(answer, "") must be False.

Reply with one python code block and nothing else."""


def chat(port, prompt, temp, max_tokens=6000):
    r = benchlib.post(port, "/v1/chat/completions", {"model": "m", "messages": [{"role": "user", "content": prompt}],
                      "max_tokens": max_tokens, "temperature": temp, "reasoning_effort": "medium"})
    return r["choices"][0]["message"].get("content") or ""


def pmap(fn, xs, n=8):
    out, lock, nxt = [None] * len(xs), threading.Lock(), [0]
    def work():
        while True:
            with lock:
                i = nxt[0]; nxt[0] += 1
            if i >= len(xs): return
            try: out[i] = fn(xs[i])
            except Exception as e: out[i] = None; print("failed", i, repr(e)[:120], flush=True)
    ts = [threading.Thread(target=work) for _ in range(n)]
    for t in ts: t.start()
    for t in ts: t.join()
    return out


def ideas(port, calls):
    found = {i["name"]: i["desc"] for i in json.load(open(f"{D}/ideas.json"))} if os.path.exists(f"{D}/ideas.json") else {}
    for c in range(calls):
        have = ("You already have these, so list new ones: " + ", ".join(found) + ".\n") if found else ""
        text = chat(port, IDEA.format(have=have), 1.0, 3000)
        for line in text.split("\n"):
            m = re.match(r"^[\W\d]*([a-z][a-z0-9_]{2,40})`?\s*:\s*(.{15,400})$", line.strip())
            if m and m.group(1) not in found: found[m.group(1)] = m.group(2).strip()
        print("call", c, "ideas so far", len(found), flush=True)
    json.dump([{"name": n, "desc": d} for n, d in found.items()], open(f"{D}/ideas.json", "w"), indent=1)


def programs(ports):
    todo = [i for i in json.load(open(f"{D}/ideas.json")) if not os.path.exists(f"{T}/{i['name']}.py")]
    for k, i in enumerate(todo): i["port"] = ports[k % len(ports)]
    def one(i):
        code = runcode.extract(chat(i["port"], PROG.format(**i), 0.3, 10000))
        if "def make" in code and "def check" in code:
            open(f"{T}/{i['name']}.py", "w").write(code)
        return True
    pmap(one, todo, 8 * len(ports))
    print("programs written:", len(os.listdir(T)), "of", len(json.load(open(f"{D}/ideas.json"))))


def instances(code, seeds):
    """unique (question, answer) pairs for the seeds that worked."""
    seen, out = set(), []
    for p in invlib.make(code, seeds):
        if p and p[0] not in seen: seen.add(p[0]); out.append(p)
    return out


def why_bad(code):
    """None if the drill program is usable, else a short reason."""
    if runcode.BLOCKED.search(code): return "uses a blocked call"
    a = invlib.make(code, list(range(40)))
    if a != invlib.make(code, list(range(40))): return "not repeatable from the seed"
    got = [p for p in a if p]
    if len(got) < 36: return f"make() failed on {40 - len(got)} of 40 seeds"
    if len({q for q, _ in got}) < 36: return "repeats questions"
    if len({x for _, x in got}) < 8: return "too few different answers (guessable)"
    if max(sum(x == y for _, y in got) for _, x in got) > 0.3 * len(got): return "one answer is too common (guessable)"
    if max(len(q) for q, _ in got) > 6000: return "question too long"
    if max(len(x) for _, x in got) > 300 or min(len(x.strip()) for _, x in got) == 0: return "answer too long or empty"
    if not all(invlib.check(code, [[x, x] for _, x in got])): return "checker rejects the right answer"
    if any(invlib.check(code, [[x, ""] for _, x in got])): return "checker accepts an empty reply"
    wrong = [[got[i][1], got[(i + 1) % len(got)][1]] for i in range(len(got)) if got[i][1] != got[(i + 1) % len(got)][1]]
    if sum(invlib.check(code, wrong)) > 0.1 * len(wrong): return "checker accepts wrong answers"
    return None


def validate(per_type):
    names = sorted(f[:-3] for f in os.listdir(T) if f.endswith(".py"))
    verdict = pmap(lambda n: why_bad(open(f"{T}/{n}.py").read()), names, 16)
    for n, v in zip(names, verdict): print(f"{n:42s} {v or 'ok'}")
    good = [n for n, v in zip(names, verdict) if v is None]
    json.dump({"good": good, "bad": {n: v for n, v in zip(names, verdict) if v}}, open(f"{D}/valid.json", "w"), indent=1)
    items = []
    for n in good:
        for k, (q, a) in enumerate(instances(open(f"{T}/{n}.py").read(), list(range(per_type)))):
            items.append({"id": f"probe-{n}-{k}", "fam": "inv-" + n, "q": q, "ans": a, "meta": {}, "split": "probe"})
    json.dump(items, open(f"{D}/probe.json", "w"))
    print(len(good), "usable drills of", len(names), "->", len(items), "probe tasks")
    print("FAMS=" + ",".join("inv-" + n for n in good))


def select(min_deep, min_gap):
    acc = {}
    for d in (1, 3):
        for l in open(f"{D}/probe_d{d}.jsonl"):
            r = json.loads(l); acc.setdefault(r["fam"], {1: [], 3: []})[d].append(bool(r["ok"]))
    rows = sorted(((sum(v[3]) / max(1, len(v[3])), sum(v[1]) / max(1, len(v[1])), f) for f, v in acc.items()), key=lambda x: x[1] - x[0])
    keep = []
    for a3, a1, f in rows:
        k = a3 >= min_deep and a3 - a1 >= min_gap
        if k: keep.append(f)
        print(f"{f:46s} 1 pass {a1:.2f}  3 passes {a3:.2f}  {'KEEP' if k else ''}")
    # every fourth kept drill (by name) is never practised: a clean test of carry-over to unseen drills
    unseen = sorted(keep)[3::4]
    print("never practised:", ", ".join(unseen))
    json.dump({"keep": keep, "unseen": unseen, "table": [{"fam": f, "d1": a1, "d3": a3} for a3, a1, f in rows]}, open(f"{D}/selected.json", "w"), indent=1)
    print(len(keep), "drills kept of", len(rows))


def build(n_held, n_practice):
    probe = {i["q"] for i in json.load(open(f"{D}/probe.json"))}
    held, practice = [], []
    sel = json.load(open(f"{D}/selected.json"))
    for fam in sel["keep"]:
        code = invlib.code_for(fam)
        h = [p for p in instances(code, list(range(500, 500 + 3 * n_held))) if p[0] not in probe][:n_held]
        hq = {q for q, _ in h} | probe
        p = [] if fam in sel.get("unseen", []) else [x for x in instances(code, list(range(1000, 1000 + 2 * n_practice))) if x[0] not in hq][:n_practice]
        held += [{"id": f"held-{fam}-{k}", "fam": fam, "q": q, "ans": a, "meta": {}, "split": "held"} for k, (q, a) in enumerate(h)]
        practice += [{"id": f"prac-{fam}-{k}", "fam": fam, "q": q, "ans": a, "meta": {}, "split": "practice"} for k, (q, a) in enumerate(p)]
        print(f"{fam:46s} held-out {len(h)}  practice {len(p)}")
    json.dump(held, open(f"{D}/heldout.json", "w")); json.dump(practice, open(f"{D}/practice.json", "w"))
    print("FAMS=" + ",".join(sel["keep"]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("stage"); ap.add_argument("--port", type=int, default=18773); ap.add_argument("--ports", default="18773")
    ap.add_argument("--calls", type=int, default=8); ap.add_argument("--per-type", type=int, default=20)
    ap.add_argument("--min-deep", type=float, default=0.6); ap.add_argument("--min-gap", type=float, default=0.15)
    ap.add_argument("--held", type=int, default=40); ap.add_argument("--practice", type=int, default=300)
    a = ap.parse_args(); os.makedirs(T, exist_ok=True)
    if a.stage == "ideas": ideas(a.port, a.calls)
    elif a.stage == "programs": programs([int(p) for p in a.ports.split(",")])
    elif a.stage == "validate": validate(a.per_type)
    elif a.stage == "select": select(a.min_deep, a.min_gap)
    elif a.stage == "build": build(a.held, a.practice)
