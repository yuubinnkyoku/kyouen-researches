"""Bounded one-shot opencode capture for round 7 scouting.

Usage: python run_opencode.py <tag> <model> [timeout_s]
Reads prompt.md beside this script; writes raw stdout/stderr and meta only here.
"""
import hashlib
import json
import os
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
OPENCODE = r"C:\Users\yuubi\AppData\Local\mise\installs\opencode\latest\opencode.exe"


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def main() -> int:
    if len(sys.argv) not in (3, 4):
        print(__doc__, file=sys.stderr)
        return 2
    tag = sys.argv[1]
    model = sys.argv[2]
    timeout = float(sys.argv[3]) if len(sys.argv) == 4 else 240.0
    prompt_name = os.environ.get("OPENCODE_PROMPT_FILE", "prompt.md")
    prompt_path = HERE / prompt_name
    prompt = prompt_path.read_text(encoding="utf-8")
    out_path = HERE / f"{tag}.stdout.jsonl"
    err_path = HERE / f"{tag}.stderr.txt"
    meta_path = HERE / f"{tag}.meta.json"
    cmd = [
        OPENCODE, "run", "--auto", "-m", model,
        "--format", "json", "--title", f"ai-round7-{tag}", prompt,
    ]
    t0 = time.monotonic()
    started_utc = datetime.now(timezone.utc).isoformat()
    started_local = datetime.now().astimezone().isoformat()
    timed_out = False
    kill_note = None
    with out_path.open("wb") as out_f, err_path.open("wb") as err_f:
        p = subprocess.Popen(
            cmd, cwd=str(HERE), stdin=subprocess.DEVNULL,
            stdout=out_f, stderr=err_f,
            creationflags=getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0),
        )
        try:
            rc = p.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            timed_out = True
            k = subprocess.run(
                ["taskkill", "/F", "/T", "/PID", str(p.pid)],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
            kill_note = f"taskkill exit {k.returncode}"
            try:
                rc = p.wait(timeout=15)
            except subprocess.TimeoutExpired:
                p.kill()
                rc = p.wait(timeout=15)
                kill_note += "; p.kill fallback"
    wall = round(time.monotonic() - t0, 3)
    out_b = out_path.read_bytes()
    err_b = err_path.read_bytes()
    meta = {
        "tag": tag,
        "model": model,
        "command_head": cmd[:-1],
        "command_prompt_arg": "<PROMPT>",
        "cwd": str(HERE),
        "prompt_file": prompt_name,
        "prompt_chars": len(prompt),
        "prompt_words": len(prompt.split()),
        "prompt_sha256": sha256_bytes(prompt.encode("utf-8")),
        "started_utc": started_utc,
        "started_local": started_local,
        "finished_utc": datetime.now(timezone.utc).isoformat(),
        "timeout_s": timeout,
        "wall_s": wall,
        "timed_out": timed_out,
        "kill_note": kill_note,
        "returncode": rc,
        "stdout_bytes": len(out_b),
        "stderr_bytes": len(err_b),
        "stdout_sha256": sha256_bytes(out_b),
        "stderr_sha256": sha256_bytes(err_b),
    }
    meta_path.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(meta, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
