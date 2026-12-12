"""Run model-written drill programs (a task maker and an answer checker) inside the same guard rails as runcode.py.

A drill program defines make(rng) -> (question, answer) and check(answer, reply) -> bool. Both are model-written, so they
only ever run in the guarded child process: static screen first, then resource limits and disabled file/process calls.
"""
import json, os, subprocess, sys, tempfile
import runcode

TYPES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "invent", "types")

MAKE = '''
import json as _j, random as _r, sys as _s
_out = []
for _seed in _j.load(_s.stdin):
    try:
        _q, _a = make(_r.Random(_seed)); _out.append([str(_q), str(_a)])
    except Exception:
        _out.append(None)
print("\\n" + _j.dumps(_out))
'''
CHECK = '''
import json as _j, sys as _s
_out = []
for _a, _reply in _j.load(_s.stdin):
    try: _out.append(bool(check(_a, _reply)))
    except Exception: _out.append(False)
print("\\n" + _j.dumps(_out))
'''


def _run(code, driver, payload, timeout=30):
    """None when the program is screened out, crashes, or times out; otherwise the driver's JSON result."""
    if runcode.BLOCKED.search(code): return None
    with tempfile.TemporaryDirectory() as d:
        try:
            r = subprocess.run([sys.executable, "-I", "-c", runcode.GUARD + code + "\n" + driver], cwd=d, timeout=timeout,
                               input=json.dumps(payload).encode(), capture_output=True, env={"PATH": "/usr/bin:/bin"})
        except subprocess.TimeoutExpired:
            return None
    if r.returncode != 0: return None
    try: return json.loads(r.stdout.decode(errors="replace").strip().split("\n")[-1])
    except Exception: return None


def make(code, seeds):
    """[(question, answer) or None per seed]; small batches so one slow program cannot eat the CPU limit."""
    out = []
    for i in range(0, len(seeds), 25):
        got = _run(code, MAKE, seeds[i:i + 25])
        out += got if isinstance(got, list) and len(got) == len(seeds[i:i + 25]) else [None] * len(seeds[i:i + 25])
    return out


def check(code, pairs):
    """[bool per (answer, reply)]; a broken checker marks everything wrong."""
    got = _run(code, CHECK, pairs)
    return got if isinstance(got, list) and len(got) == len(pairs) else [False] * len(pairs)


def code_for(fam):
    return open(os.path.join(TYPES, fam[len("inv-"):] + ".py")).read()


def score(item, text):
    return check(code_for(item["fam"]), [[item["ans"], text]])[0]
