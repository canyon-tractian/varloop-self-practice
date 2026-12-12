# varloop-self-practice

Code and model-written tasks for the paper *Autonomous Self-Optimization of a Variable-Loop Transformer*
([paper/main.pdf](paper/main.pdf)).

A variable-loop model (`thinkingmachines/TML-d24-varloop-research`) writes its own practice tasks and the programs that
check them, solves them at higher depth or by repeated sampling, and trains a small adapter on the answers that pass.
One round improves first-try accuracy at unchanged inference cost. A second round does not add to it.

## Contents

| Path | What it is |
|---|---|
| `code/invent.py` | The model writes reasoning drills: a generator and a checker program for each |
| `code/codehard.py` | The model writes hard programming problems with a brute-force reference as the judge, then searches for solutions |
| `code/night2.py`, `code/night3.py` | Second-round variants: more attempts, repair loops, fresh problems at the model's failure level |
| `code/runcode.py`, `code/invlib.py` | The sandbox that runs model-written code |
| `code/distill.py`, `code/merge_ckpt.py`, `code/round.sh` | Train the adapter on checked answers, merge it, serve and score |
| `code/curve.py`, `code/benchlib.py`, `code/serve_fast.sh` | Serving and scoring |
| `tasks/drills/` | The model's drill ideas, the drill programs that passed validation, and the selection |
| `tasks/hard_night1/` | 436 hard problems the model set for itself (statement, brute force, input generators) |
| `tasks/hard_night3/` | 827 fresh problems written by the model after one round of practice |

## Safety

Everything under `tasks/` is code written by a language model. Run it only through the sandbox in `code/runcode.py` and
`code/invlib.py`. Do not import or execute those files directly.

## Running

Requirements: SGLang with support for this model for serving; PyTorch, Transformers and PEFT for training.

```
export LOOPPROBE_HOME=/path/to/a/working/directory   # data and outputs go here; copy code/ into it
export PY=python                                     # interpreter with the serving stack
```

One round on hard problems:

1. Start servers: `serve_fast.sh <name> <port> <passes>`
2. Write problems: `codehard.py ideas`, `codehard.py write`, `codehard.py build`
3. Search: `codehard.py sample --n 8`, then `codehard.py data --per 4`
4. Train, merge, serve, score: `round.sh <name> hard/train.jsonl hard/problems.json --epochs 6 --train-passes 1,3 --max-len 4096`

The scripts are the ones used for the paper with machine-specific paths replaced by the variables above; they have not
been rerun in this form. `round.sh` also scores a side benchmark from `bench/items3.json`, which is not included; point it
at your own items file or remove that step.

## License

Apache 2.0.
