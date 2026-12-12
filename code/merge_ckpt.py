"""Write a servable copy of the checkpoint with trained attention weights folded in.
usage: merge_ckpt.py <adapter dir with merged_weights.safetensors> <new model dir>
Each trained tensor is matched to its checkpoint tensor by shape and by the first 32 values of its first row before training."""
import glob, json, os, sys, torch
from safetensors import safe_open
from safetensors.torch import load_file, save_file
adapter, out = sys.argv[1], sys.argv[2]
snap = glob.glob(__import__("os").path.expanduser(__import__("os").environ.get("HF_HOME", "~/.cache/huggingface")) + "/hub/models--thinkingmachines--TML-d24-varloop-research/snapshots/*/")[0]
src = snap + "model-00001-of-00001.safetensors"
with safe_open(src, "pt") as f: meta = f.metadata()
ckpt = load_file(src); merged = load_file(adapter + "/merged_weights.safetensors")
by_shape = {}
for k, v in ckpt.items():
    if v.dtype == torch.bfloat16 and v.dim() == 2: by_shape.setdefault(tuple(v.shape), []).append(k)
done = {}
for name in [k for k in merged if not k.endswith("::base_row")]:
    w, fp = merged[name], merged[name + "::base_row"]
    hits = [k for k in by_shape.get(tuple(w.shape), []) if torch.equal(ckpt[k][0, :32].float(), fp)]
    assert len(hits) == 1, (name, tuple(w.shape), hits)
    change = float((w.float() - ckpt[hits[0]].float()).abs().mean() / ckpt[hits[0]].float().abs().mean())
    ckpt[hits[0]] = w; done[name] = [hits[0], round(change, 5)]
os.makedirs(out, exist_ok=True)
for f in os.listdir(snap):
    if f.startswith(".") or f == "model-00001-of-00001.safetensors": continue
    if not os.path.exists(os.path.join(out, f)): os.symlink(os.path.realpath(snap + f), os.path.join(out, f))
save_file(ckpt, os.path.join(out, "model-00001-of-00001.safetensors"), metadata=meta)
json.dump(done, open(os.path.join(out, "merged_from.json"), "w"), indent=1)
ch = [v[1] for v in done.values()]
print(f"replaced {len(done)} tensors; mean relative change {sum(ch) / len(ch):.5f} (min {min(ch):.5f}, max {max(ch):.5f}); e.g. {list(done.items())[:3]}")
