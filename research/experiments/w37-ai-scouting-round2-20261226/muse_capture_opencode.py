"""Run one opencode CLI call, capturing raw stdout/stderr and metadata.

Usage: python capture_opencode.py <name> <timeout_seconds> <prompt_file>
Writes only inside the directory containing this script.
"""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from datetime import datetime, timezone

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
MODEL = "opencode/muse-ember-1.1-free#max"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    if len(sys.argv) != 4:
        print(__doc__, file=sys.stderr)
        return 2
    name, timeout_s, prompt_file = sys.argv[1], float(sys.argv[2]), Path(sys.argv[3])
    prompt = prompt_file.read_text(encoding="utf-8")
    (HERE / f"{name}.prompt.txt").write_text(prompt, encoding="utf-8")
    out_path = HERE / f"{name}.stdout.txt"
    err_path = HERE / f"{name}.stderr.txt"
    meta_path = HERE / f"{name}.meta.json"
    cmd = [
        "opencode", "run", "--standalone", "--auto",
        "-m", MODEL, "--format", "default", prompt,
    ]
    t0 = time.monotonic()
    started = datetime.now(timezone.utc).isoformat()
    timed_out = False
    kill_note = None
    with out_path.open("wb") as out_f, err_path.open("wb") as err_f:
        p = subprocess.Popen(
            cmd, cwd=str(REPO), stdin=subprocess.DEVNULL,
            stdout=out_f, stderr=err_f,
            creationflags=getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0),
        )
        try:
            rc = p.wait(timeout=timeout_s)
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
    elapsed = round(time.monotonic() - t0, 3)
    meta = {
        "name": name,
        "command": ["opencode", "run", "--standalone", "--auto", "-m", MODEL,
                    "--format", "default", "<PROMPT>"],
        "cwd": str(REPO),
        "model": MODEL,
        "started_utc": started,
        "elapsed_s": elapsed,
        "timeout_s": timeout_s,
        "timed_out": timed_out,
        "kill_note": kill_note,
        "returncode": rc,
        "stdout_bytes": out_path.stat().st_size,
        "stderr_bytes": err_path.stat().st_size,
        "stdout_sha256": sha256(out_path),
        "stderr_sha256": sha256(err_path),
        "prompt_sha256": sha256(HERE / f"{name}.prompt.txt"),
    }
    meta_path.write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(meta, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
