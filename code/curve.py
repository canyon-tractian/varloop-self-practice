"""Clean depth curve: every bench item on a plain (unpatched) server fixed at one loop depth.

Item-level parallel (several requests at once per server), restartable (one JSON line per finished
item, finished ids are skipped on restart). Saves the full answer, the full reasoning, why the reply
ended, and prompt and reply token counts, so effort can be counted including reading the prompt.
"""
import argparse, json, os, threading, time
import benchlib

ap = argparse.ArgumentParser()
ap.add_argument("--port", type=int, required=True); ap.add_argument("--depth", type=int, required=True)
ap.add_argument("--items", required=True); ap.add_argument("--fams", required=True, help="in run order; items are interleaved across families")
ap.add_argument("--out", required=True); ap.add_argument("--concurrency", type=int, default=8)
ap.add_argument("--max-tokens", type=int, default=4000); ap.add_argument("--effort", default="low")
args = ap.parse_args()

fams = args.fams.split(",")
by_fam = {f: [] for f in fams}
for it in json.load(open(args.items)):
    if it["fam"] in by_fam: by_fam[it["fam"]].append(it)
order = [by_fam[f][k] for k in range(max(map(len, by_fam.values()))) for f in fams if k < len(by_fam[f])]
done = set()
if os.path.exists(args.out):
    done = {json.loads(l)["id"] for l in open(args.out) if l.strip()}
todo = [it for it in order if it["id"] not in done]
lock, nxt = threading.Lock(), [0]

def one(it):
    q = it["q"] + benchlib.SUFFIX.get(it["fam"], "")
    t0, err, r = time.time(), None, None
    for attempt in range(3):
        try:
            r = benchlib.post(args.port, "/v1/chat/completions", {"model": "m", "messages": [{"role": "user", "content": q}],
                              "max_tokens": args.max_tokens, "temperature": 0, "reasoning_effort": args.effort}); break
        except Exception as e:
            err = repr(e)[:200]; time.sleep(15); benchlib.wait_healthy(args.port)
    row = {"id": it["id"], "fam": it["fam"], "depth": args.depth, "sec": round(time.time() - t0, 2), "error": None if r else err}
    if r:
        c, u = r["choices"][0], r["usage"]
        text = c["message"].get("content") or ""
        row.update(ok=bool(benchlib.score(it, text, "think")), finish=c.get("finish_reason"), prompt_tokens=u["prompt_tokens"],
                   completion_tokens=u["completion_tokens"], usage=u, text=text, reasoning=c["message"].get("reasoning_content") or "")
    else:
        row.update(ok=False, finish="error", prompt_tokens=0, completion_tokens=0, usage=None, text="", reasoning="")
    return row

def worker():
    while True:
        with lock:
            i = nxt[0]; nxt[0] += 1
        if i >= len(todo): return
        row = one(todo[i])
        with lock:
            with open(args.out, "a") as f: f.write(json.dumps(row) + "\n")

ts = [threading.Thread(target=worker) for _ in range(args.concurrency)]
for t in ts: t.start()
for t in ts: t.join()
print("done", args.out, len(done) + len(todo))
