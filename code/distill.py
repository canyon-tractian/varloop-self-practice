"""Practice until automatic: train the model's ONE-pass mode on its own verified three-pass answers.

Input: JSON-lines files written by curve.py for self-made practice tasks solved at 3 passes. Only answers the task's own
checker marked right, and that ended normally, are used. Training runs the forward pass at --train-passes (default 1)
with LoRA adapters on the chosen layers; the loss is on the model's reply only (its reasoning and its answer).

usage: distill.py --data dream/a.jsonl,dream/b.jsonl --items dream/a.json,dream/b.json --out adapters/bfs_r1
"""
import argparse, json, math, os, random, re, time, torch, transformers
from peft import LoraConfig, get_peft_model
import benchsuffix

ap = argparse.ArgumentParser()
ap.add_argument("--data", required=True); ap.add_argument("--items", required=True); ap.add_argument("--out", required=True)
ap.add_argument("--train-passes", default="1", help="pass count for the training forward; a list like 1,3 picks one at random each step"); ap.add_argument("--layers", default="6-17", help="layer range that gets adapters")
ap.add_argument("--targets", default=r"self_attn\.(q_proj|k_proj|v_proj|o_proj)\.linear$", help="regex on module names; empty = every Linear in the chosen layers")
ap.add_argument("--rank", type=int, default=16); ap.add_argument("--lr", type=float, default=2e-4); ap.add_argument("--epochs", type=float, default=2.0)
ap.add_argument("--accum", type=int, default=8); ap.add_argument("--max-len", type=int, default=4096); ap.add_argument("--limit", type=int, default=0)
ap.add_argument("--seed", type=int, default=0); ap.add_argument("--init", default="", help="adapter dir of an earlier round: start from its merged weights")
args = ap.parse_args()
random.seed(args.seed); torch.manual_seed(args.seed)
MODEL = "thinkingmachines/TML-d24-varloop-research"
os.makedirs(args.out, exist_ok=True)
def say(*a):
    line = " ".join(str(x) for x in a); print(line, flush=True)
    with open(args.out + "/train.log", "a") as f: f.write(line + "\n")

tok = transformers.AutoTokenizer.from_pretrained(MODEL)
qs = {}
for path in args.items.split(","):
    for it in json.load(open(path)): qs[it["id"]] = it
rows = []
for path in args.data.split(","):
    for r in map(json.loads, open(path)):
        if r["ok"] and r.get("finish") == "stop" and r["text"].strip(): rows.append(r)
random.shuffle(rows)
if args.limit: rows = rows[: args.limit]

def encode(r):
    it = qs[r["id"]]
    user = {"role": "user", "content": it["q"] + benchsuffix.SUFFIX.get(it["fam"], "")}
    full = tok.apply_chat_template([user, {"role": "assistant", "reasoning_content": r["reasoning"], "content": r["text"]}], tokenize=True, reasoning_effort="low")
    head = tok.apply_chat_template([user], tokenize=True, add_generation_prompt=True, reasoning_effort="low")
    full, head = [list(x["input_ids"]) if isinstance(x, dict) or hasattr(x, "keys") else list(x) for x in (full, head)]
    n = 0
    while n < min(len(full), len(head)) and full[n] == head[n]: n += 1   # the reply starts where the two renderings part
    return full, n
data = [e for e in map(encode, rows) if len(e[0]) <= args.max_len]
check, data = data[:24], data[24:]   # 24 verified answers kept out of training, used only to compare the loss before and after
say(f"examples: {len(data)} of {len(rows)} verified answers fit in {args.max_len} tokens; mean length {sum(len(e[0]) for e in data) / len(data):.0f}; reply starts at token {data[0][1]} in the first")
say("first example tail:", repr(tok.decode(data[0][0][data[0][1] - 6:data[0][1] + 40])))

cls = getattr(transformers, "Inkling2LoopForCausalLM", None) or transformers.AutoModelForMultimodalLM
model = cls.from_pretrained(MODEL, dtype=torch.bfloat16, device_map={"": 0})
cfg = model.config.text_config if hasattr(model.config, "text_config") else model.config
PASSES = [int(p) for p in str(args.train_passes).split(",")]
cfg.loop_num_passes = PASSES[0]
lo, hi = map(int, args.layers.split("-"))
def wanted(name, mod):
    m = re.search(r"layers\.(\d+)\.", name)
    return isinstance(mod, torch.nn.Linear) and m is not None and lo <= int(m.group(1)) <= hi and (not args.targets or re.search(args.targets, name))
targets = [n for n, m in model.named_modules() if wanted(n, m)]
say(f"adapters on {len(targets)} Linear modules in layers {lo}-{hi}; e.g. {targets[:6]}")
base_rows = {n: model.get_submodule(n).weight[0, :32].detach().float().cpu().clone() for n in targets}   # fingerprints, to find the same tensors in the checkpoint
if args.init:   # continue from an earlier round: its merged weights replace the base weights (fingerprints above stay those of the original checkpoint)
    from safetensors.torch import load_file as _lf
    _prev = _lf(args.init + "/merged_weights.safetensors")
    for n in targets: model.get_submodule(n).weight.data.copy_(_prev[n].to(model.get_submodule(n).weight.device))
    say("starting from the merged weights of", args.init)
def check_loss():
    model.eval(); tot = 0.0
    with torch.no_grad():
        for ids, n in check:
            x = torch.tensor([ids], device=0); labels = x.clone(); labels[:, :n] = -100
            tot += float(model(input_ids=x, labels=labels, use_cache=False).loss)
    model.train(); return round(tot / len(check), 4)
model = get_peft_model(model, LoraConfig(r=args.rank, lora_alpha=args.rank, lora_dropout=0.0, bias="none", target_modules=targets))
trainable = [p for p in model.parameters() if p.requires_grad]
say(f"trainable parameters: {sum(p.numel() for p in trainable) / 1e6:.1f}M; train passes {args.train_passes}")
try: model.gradient_checkpointing_enable()
except Exception as e: say("no gradient checkpointing:", repr(e)[:120])
opt = torch.optim.AdamW(trainable, lr=args.lr, weight_decay=0.001)
total = math.ceil(len(data) * args.epochs); warm = max(10, total // 20)
sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: min(1.0, (s + 1) / (warm / args.accum)) * max(0.05, 1 - s / (total / args.accum)))
say("loss on the 24 kept-out answers before training:", {p: (setattr(cfg, "loop_num_passes", p), check_loss())[1] for p in (1, 3)})
model.train(); t0 = time.time(); run = 0.0; skipped = 0
for step in range(total):
    ids, n = data[step % len(data)]
    if step % len(data) == 0 and step: random.shuffle(data)
    x = torch.tensor([ids], device=0); labels = x.clone(); labels[:, :n] = -100
    cfg.loop_num_passes = random.choice(PASSES)
    try:
        out = model(input_ids=x, labels=labels, use_cache=False)
        (out.loss / args.accum).backward(); run += float(out.loss)
    except torch.OutOfMemoryError:
        skipped += 1; opt.zero_grad(set_to_none=True); torch.cuda.empty_cache(); say(f"step {step + 1}: out of memory at {cfg.loop_num_passes} passes, {len(ids)} tokens; skipped ({skipped} so far)")
    if (step + 1) % args.accum == 0:
        torch.nn.utils.clip_grad_norm_(trainable, 1.0); opt.step(); sched.step(); opt.zero_grad(set_to_none=True)
    if (step + 1) % 40 == 0:
        say(f"step {step + 1}/{total} loss {run / 40:.4f} lr {sched.get_last_lr()[0]:.2e} {time.time() - t0:.0f}s gpu {torch.cuda.max_memory_allocated() / 2**30:.0f}GB"); run = 0.0
model.save_pretrained(args.out)
say("loss on the 24 kept-out answers after training (adapters separate):", {p: (setattr(cfg, "loop_num_passes", p), check_loss())[1] for p in (1, 3)})
model = model.merge_and_unload()
say("same, with adapters folded into the 16-bit weights:", {p: (setattr(cfg, "loop_num_passes", p), check_loss())[1] for p in (1, 3)})
from safetensors.torch import save_file
merged = {}
for n in targets:
    merged[n] = model.get_submodule(n).weight.detach().to(torch.bfloat16).cpu().contiguous(); merged[n + "::base_row"] = base_rows[n]
save_file(merged, args.out + "/merged_weights.safetensors")
json.dump(vars(args), open(args.out + "/args.json", "w"))
say("saved", args.out, f"{time.time() - t0:.0f}s")
