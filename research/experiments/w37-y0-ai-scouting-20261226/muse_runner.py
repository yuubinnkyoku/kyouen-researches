"""Small wrapper that records exact argv, exit code, timing and raw streams
for an `opencode run` invocation. Usage:
  python runner.py --prompt prompt_brainstorm.md --out raw_brainstorm --timeout 480
"""
import argparse
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MODEL = "opencode/muse-ember-1.1-free#max"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompt", required=True)
    ap.add_argument("--out", required=True, help="prefix under scratch/opencode-muse-novel")
    ap.add_argument("--timeout", type=int, default=480)
    args = ap.parse_args()

    here = os.path.dirname(os.path.abspath(__file__))
    out_prefix = os.path.join(here, args.out)
    with open(args.prompt, "r", encoding="utf-8") as fh:
        prompt = fh.read()
    exe = shutil.which("opencode")
    if not exe:
        raise SystemExit("opencode not found on PATH")
    argv = [exe, "run", "--standalone", "--auto", "-m", MODEL, "--format", "default", prompt]
    shown = ["opencode", "run", "--standalone", "--auto", "-m", MODEL, "--format", "default", f"<contents of {os.path.relpath(args.prompt)}>"]

    started = dt.datetime.now().astimezone()
    t0 = time.time()
    timed_out = False
    proc = subprocess.Popen(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=subprocess.DEVNULL)
    try:
        out, err = proc.communicate(timeout=args.timeout)
        code = proc.returncode
    except subprocess.TimeoutExpired:
        timed_out = True
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            out, err = proc.communicate(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
            out, err = proc.communicate()
        code = proc.returncode
    elapsed = time.time() - t0
    ended = dt.datetime.now().astimezone()
    with open(out_prefix + ".stdout.txt", "wb") as fh:
        fh.write(out)
    with open(out_prefix + ".stderr.txt", "wb") as fh:
        fh.write(err)
    meta = {
        "argv_model": MODEL,
        "argv_display": shown,
        "prompt_file": os.path.relpath(args.prompt),
        "prompt_sha256": __import__("hashlib").sha256(prompt.encode("utf-8")).hexdigest(),
        "cwd": os.getcwd(),
        "started": started.isoformat(),
        "ended": ended.isoformat(),
        "elapsed_s": round(elapsed, 3),
        "timed_out": timed_out,
        "exit_code": code,
        "stdout_bytes": len(out),
        "stderr_bytes": len(err),
    }
    with open(out_prefix + ".meta.json", "w", encoding="utf-8") as fh:
        json.dump(meta, fh, indent=2, ensure_ascii=False)
    print(json.dumps(meta, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
