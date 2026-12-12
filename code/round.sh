#!/bin/bash
# usage: round.sh <name> <data.jsonl,...> <items.json,...> [extra distill.py args]
# One practice round, detached and self-contained: train the 1-pass mode on verified answers, fold the result into a servable
# checkpoint, serve it at 1, 2 and 3 passes, and run the whole bench at each depth. Progress in rounds/<name>/round.log.
set -u
W=${LOOPPROBE_HOME:-$(pwd)}; cd $W; name=$1; data=$2; items=$3; shift 3
R=$W/rounds/$name; mkdir -p $R; log() { echo "$(date -u +%FT%TZ) $*" >> $R/round.log; }
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0}
up() { curl -sf -m 5 http://127.0.0.1:$1/health > /dev/null; }
if [ ! -f adapters/$name/merged_weights.safetensors ]; then
  log "training"; CUDA_VISIBLE_DEVICES=${TRAIN_GPU:-0} ./venv-train/bin/python distill.py --data $data --items $items --out adapters/$name "$@" > $R/train.out 2>&1 || { log "TRAINING FAILED"; exit 1; }
fi
if [ ! -f models/$name/merged_from.json ]; then
  log "merging"; ./venv-train/bin/python merge_ckpt.py adapters/$name models/$name > $R/merge.out 2>&1 || { log "MERGE FAILED"; exit 1; }
fi
log "serving"; i=0
for d in 1 2 3; do
  gpu=$(echo ${EVAL_GPUS:-0 3 7} | cut -d" " -f$((i + 1))); port=$((18780 + d)); i=$((i + 1))
  MODEL=$W/models/$name GPU=$gpu setsid nohup ./serve_fast.sh m$d $port $d > logs/m$d.log 2>&1 < /dev/null &
  echo $! > logs/m$d.pid
done
for t in $(seq 1 120); do up 18781 && up 18782 && up 18783 && break; sleep 5; done
up 18781 && up 18782 && up 18783 || { log "SERVERS DID NOT COME UP"; exit 1; }
log "evaluating"
for d in 1 2 3; do
  { ${PY:-python} curve.py --port $((18780 + d)) --depth $d --items bench/items3.json --fams ${EVAL_FAMS:-bfs,needle,hop,arith,cmd,gsm,heval,mbpp,arc} --out $R/d$d.jsonl > $R/eval_d$d.out 2>&1
    [ -z "${EXTRA_ITEMS:-}" ] || ${PY:-python} curve.py --port $((18780 + d)) --depth $d --items $EXTRA_ITEMS --fams $EXTRA_FAMS --out $R/x$d.jsonl > $R/evalx_d$d.out 2>&1; } &
  evals="${evals:-} $!"
done
wait $evals   # only the evaluations; a bare wait would also wait on the servers
for d in 1 2 3; do kill -TERM $(cat logs/m$d.pid) 2>/dev/null; done
log "done"; date -u > $R/done
