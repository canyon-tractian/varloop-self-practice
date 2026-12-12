"""Shared pieces for running bench items against one loop-experiment server."""
import json, os, re, time, urllib.request
from transformers import AutoTokenizer
import runcode

tok = AutoTokenizer.from_pretrained(__import__("os").environ.get("LOOPPROBE_TOKENIZER", "thinkingmachines/TML-d24-varloop-research"))
ANSWER_START = tok.convert_tokens_to_ids(["<|message_model|>", "<|content_text|>"])
CODE = ("heval", "mbpp", "codeinv")
LEAD = {"heval": "```python\n", "mbpp": "```python\n", "hop": "Final word:", "arith": "Answer:", "gsm": "Answer:", "cmd": "", "bfs": "", "needle": "", "arc": ""}
SUFFIX = {"heval": "", "mbpp": "", "hop": " Answer with only the final word.", "arith": " Answer with only the number.",
          "gsm": " Answer with only the final number.", "cmd": "", "bfs": "", "needle": "", "arc": ""}


def post(port, path, body):
    req = urllib.request.Request(f"http://127.0.0.1:{port}{path}", json.dumps(body).encode(), {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=1200))


def score(item, text, mode):
    """direct mode is scored on the first word or number written, think mode on the last."""
    pick = 0 if mode == "direct" else -1
    t = text.strip()
    if item["fam"].startswith("inv-"):   # a drill the model wrote itself: its own checker, run in the guard
        import invlib; return invlib.score(item, t)
    if item["fam"] == "lc":   # outside benchmark with its own setup code and tests
        return runcode.passes(t, item["tests"], "", item["pre"] + "\n")
    if item["fam"] in CODE:
        given = "".join(l + "\n" for l in item["q"].split("\n") if re.match(r"(from \w[\w.]* import |import )\w", l)) if item["fam"] == "heval" else ""
        return runcode.passes(("```python\n" + t) if mode == "direct" else t, item["tests"], given)
    if item["fam"] == "cmd":
        m = re.search(r"\{.*\}", t, re.S)
        try: return json.dumps(json.loads(m.group(0)), sort_keys=True) == item["ans"]
        except Exception: return False
    if item["fam"] == "arc":
        rows = [x.replace(" ", "") for x in re.findall(r"^(?=.*[0-9])[0-9 ]+$", t, re.M)]
        want = item["ans"].split("\n")
        return rows[-len(want):] == want
    if item["fam"] == "bfs":
        return bool(t) and set(re.findall(r"\b[A-Z]\d\b", t)) == set(item["ans"].split(","))
    if item["fam"] == "needle":
        codes = re.findall(r"\b[A-Z]{2}\d{3}\b", t); return bool(codes) and codes[pick] == item["ans"]
    if item["fam"] == "hop":
        words = re.findall(r"[a-z]+", t.lower()); return bool(words) and words[pick] == item["ans"]
    nums = re.findall(r"-?\d+(?:\.\d+)?", t.replace(",", ""))
    return bool(nums) and float(nums[pick]) == float(item["ans"])


def ask(port, item, mode, effort="low"):
    """Returns (answer text, completion tokens, seconds)."""
    q = item["q"] + SUFFIX[item["fam"]]
    t0 = time.time()
    if mode == "direct":
        cap = 160 if item["fam"] == "cmd" else 500 if item["fam"] in CODE else 14
        ids = list(tok.apply_chat_template([{"role": "user", "content": q}], add_generation_prompt=True, tokenize=True)["input_ids"])
        ids += ANSWER_START + tok.encode(LEAD[item["fam"]], add_special_tokens=False)
        r = post(port, "/generate", {"input_ids": ids, "sampling_params": {"max_new_tokens": cap, "temperature": 0}})
        return r["text"], r["meta_info"]["completion_tokens"], time.time() - t0
    r = post(port, "/v1/chat/completions", {"model": "m", "messages": [{"role": "user", "content": q}], "max_tokens": 4000,
                                            "temperature": 0, "reasoning_effort": effort})
    return r["choices"][0]["message"].get("content") or "", r["usage"]["completion_tokens"], time.time() - t0


def set_gate(ctl, gate):
    with open(ctl + ".tmp", "w") as f: json.dump(gate, f)
    os.replace(ctl + ".tmp", ctl)


def wait_healthy(port, limit=900):
    t0 = time.time()
    while time.time() - t0 < limit:
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{port}/health", timeout=5); return True
        except Exception: time.sleep(10)
    return False


def ask_safely(port, item, mode):
    """A failed request waits for the server to be healthy and retries; after three failures the item counts as wrong."""
    t0 = time.time()
    for attempt in range(3):
        try: return ask(port, item, mode) + (None,)
        except Exception as e:
            err = repr(e)[:200]; time.sleep(15); wait_healthy(port)
    return "", 0, time.time() - t0, err


def step_work(s):
    """Compute for one written token, in units of a plain 3-pass token: 12 fixed layers + 12 per pass, + 6 per trial read-out while probing."""
    return (12 + 12 * s["passes"] + (6 if s.get("phase") == "probe" else 0)) / 48


def evaluate(port, ctl, log, tag, gate, items, mode, progress=None):
    """Run `items` one at a time under `gate`; returns {"summary": ..., "res": [...]}."""
    res = []
    start = os.path.getsize(log) if os.path.exists(log) else 0
    for n, it in enumerate(items):
        set_gate(ctl, {**gate, "tag": f"{tag}|{it['id']}"})  # one tag per item, so step logs map back to items
        text, toks, sec, err = ask_safely(port, it, mode)
        res.append({"id": it["id"], "fam": it["fam"], "ok": bool(score(it, text, mode)), "text": text[:400], "toks": toks, "sec": round(sec, 2), "error": err})
        if progress and (n + 1) % 20 == 0: progress(f"{tag} {n+1}/{len(items)} ok={sum(x['ok'] for x in res)}")
    steps = []
    if os.path.exists(log):
        with open(log) as f:
            f.seek(start)
            steps = [s for s in map(json.loads, f) if (s.get("tag") or "").startswith(tag + "|")]
    by_item = {}
    for s in steps: by_item.setdefault(s["tag"].split("|", 1)[1], []).append(s)
    for x in res:
        mine = by_item.get(x["id"], [])
        x["mean_passes"] = round(sum(s["passes"] for s in mine) / len(mine), 3) if mine else None
        x["work"] = round(sum(map(step_work, mine)), 2) if mine else None
        x["agreement"] = next((s["agreement"] for s in reversed(mine) if s.get("agreement") is not None), None)
    fams = sorted({x["fam"] for x in res})
    summary = {"tag": tag, "mode": mode, "gate": {**gate, "tag": tag}, "n": len(res), "acc": round(sum(x["ok"] for x in res) / len(res), 4),
               "by_fam": {f: f"{sum(x['ok'] for x in res if x['fam'] == f)}/{sum(x['fam'] == f for x in res)}" for f in fams},
               "tokens": sum(x["toks"] for x in res), "seconds": round(sum(x["sec"] for x in res), 1),
               "errors": sum(1 for x in res if x["error"]), "work": round(sum(x["work"] or 0 for x in res), 1),
               "gated_steps": len(steps), "mean_passes": round(sum(s["passes"] for s in steps) / len(steps), 3) if steps else None}
    return {"summary": summary, "res": res}
