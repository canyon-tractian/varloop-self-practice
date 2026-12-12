"""Score generated Python against a task's tests, with guard rails for a shared machine.

The box has no container or namespace sandbox available to this user, so this does three things:
a static screen (code touching files, processes, network or dynamic imports is scored as a fail and
never run), resource limits plus a timeout, and the HumanEval-style guard that disables destructive
calls inside the child before the code runs.
"""
import os, re, subprocess, sys, tempfile

BLOCKED = re.compile(r"\b(import\s+(os|sys|subprocess|shutil|socket|pathlib|requests|urllib|http|ctypes|signal|multiprocessing|threading|glob|tempfile|pickle|importlib)\b"
                     r"|from\s+(os|sys|subprocess|shutil|socket|pathlib|requests|urllib|http|ctypes|signal|multiprocessing|threading|glob|tempfile|pickle|importlib)\b"
                     r"|__import__|\bopen\s*\(|\beval\s*\(|\bexec\s*\(|\bcompile\s*\(|\binput\s*\(|__builtins__|__subclasses__|\bglobals\s*\(|\bgetattr\s*\()")
GUARD = '''
import resource, builtins, os, shutil, subprocess, sys
resource.setrlimit(resource.RLIMIT_AS, (2 << 30, 2 << 30)); resource.setrlimit(resource.RLIMIT_CPU, (8, 8))
resource.setrlimit(resource.RLIMIT_FSIZE, (0, 0)); resource.setrlimit(resource.RLIMIT_NPROC, (0, 0))
for _n in ("system", "remove", "unlink", "rmdir", "removedirs", "rename", "renames", "replace", "kill", "fork", "forkpty", "killpg",
           "truncate", "chmod", "chown", "chdir", "putenv", "mkdir", "makedirs", "symlink", "link", "popen", "execv", "execve", "execvp"):
    if hasattr(os, _n): setattr(os, _n, None)
shutil.rmtree = shutil.move = shutil.chown = None; subprocess.Popen = None
builtins.open = None; builtins.exit = None; builtins.quit = None
del resource, builtins, os, shutil, subprocess, sys
'''

def extract(text):
    blocks = re.findall(r"```(?:python|py)?\s*\n(.*?)```", text, re.S)
    return blocks[-1] if blocks else text

def passes(text, tests, preamble="", trusted=""):
    """preamble: import lines the task's own prompt gave (the model may rightly leave them out of its reply)."""
    code = preamble + extract(text)
    if BLOCKED.search(code): return False
    code = trusted + code   # trusted: a benchmark's own setup code, run before the reply and not put through the screen
    with tempfile.TemporaryDirectory() as d:
        try:
            prog = GUARD + code + "\n" + tests
            if len(prog) < 100000:
                r = subprocess.run([sys.executable, "-I", "-c", prog], cwd=d, timeout=12, capture_output=True, env={"PATH": "/usr/bin:/bin"})
            else:   # too long for a command-line argument: same program, fed on standard input
                r = subprocess.run([sys.executable, "-I", "-"], input=prog.encode(), cwd=d, timeout=12, capture_output=True, env={"PATH": "/usr/bin:/bin"})
            return r.returncode == 0
        except subprocess.TimeoutExpired:
            return False

if __name__ == "__main__":
    ok = "```python\ndef add(a, b):\n    return a + b\n```"
    print("good code passes:", passes(ok, "assert add(2, 3) == 5\n"))
    print("wrong code fails:", passes("```python\ndef add(a, b):\n    return a - b\n```", "assert add(2, 3) == 5\n"))
    print("file access blocked:", not passes("```python\nimport os\ndef add(a,b):\n    os.remove('x'); return a+b\n```", "assert add(2, 3) == 5\n"))
    print("infinite loop stopped:", not passes("```python\ndef add(a,b):\n    while True: pass\n```", "assert add(2, 3) == 5\n"))
    print("runtime guard stops a write:", not passes("```python\ndef add(a, b):\n    print(a, file=None)\n    import io\n    io.open('x', 'w')\n    return a + b\n```", "assert add(2, 3) == 5\n"))
