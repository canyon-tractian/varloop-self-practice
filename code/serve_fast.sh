#!/bin/bash
# usage: serve_fast.sh <name> <port> <passes> [extra flags] -- stock (unpatched) variable-loop server with compiled graphs, GPU from $GPU (default 0)
name=$1; port=$2; passes=$3; shift 3
export HF_HUB_OFFLINE=${HF_HUB_OFFLINE:-0} CUDA_VISIBLE_DEVICES=${GPU:-0}
exec sglang serve --model-path ${MODEL:-thinkingmachines/TML-d24-varloop-research} --served-model-name m \
  --inkling2-loop-num-passes $passes \
  --tp 1 --ep 1 --attention-backend fa4 --bf16-gemm-backend torch --dtype bfloat16 \
  --page-size 128 --context-length 16384 --max-total-tokens 65536 --max-running-requests 8 \
  --reasoning-parser inkling --host 127.0.0.1 --port $port "$@"
