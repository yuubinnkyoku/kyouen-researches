"""Subprocess wrapper capturing raw stdout/stderr/meta for an opencode run.
Usage: python run_opencode.py <tag> <prompt_file> [timeout_s]
Writes <tag>.stdout.txt, <tag>.stderr.txt, <tag>.meta.json in this directory.
"""
import json, os, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
OPENCODE = r"C:\Users\yuubi\AppData\Local\mise\installs\opencode\latest\opencode.exe"
MODEL = "opencode/deepseek-v4.1-flash-free#max"

def main():
    tag, prompt_file = sys.argv[1], sys.argv[2]
    timeout = int(sys.argv[3]) if len(sys.argv) > 3 else 300
    prompt = open(prompt_file, encoding="utf-8").read()
    out_path = os.path.join(HERE, tag + ".stdout.txt")
    err_path = os.path.join(HERE, tag + ".stderr.txt")
    meta_path = os.path.join(HERE, tag + ".meta.json")
    cmd = [OPENCODE, "run", "--standalone", "--auto", "-m", MODEL,
           "--format", "default", "--title", "deepseek-round2-" + tag, prompt]
    meta = {
        "tag": tag, "model": MODEL, "prompt_file": os.path.basename(prompt_file),
        "prompt_chars": len(prompt), "prompt_words": len(prompt.split()),
        "cwd": HERE, "cmd_head": cmd[:-1], "timeout_s": timeout,
        "started_unix": time.time(), "started_local": time.strftime("%Y-%m-%d %H:%M:%S%z"),
    }
    t0 = time.time()
    proc = subprocess.Popen(cmd, cwd=HERE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    timed_out = False
    try:
        out_b, err_b = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        timed_out = True
        # kill the whole tree so no orphaned opencode/child keeps running
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)],
                       capture_output=True)
        try:
            out_b, err_b = proc.communicate(timeout=15)
        except subprocess.TimeoutExpired:
            proc.kill()
            out_b, err_b = proc.communicate()
    wall = time.time() - t0
    with open(out_path, "wb") as f:
        f.write(out_b)
    with open(err_path, "wb") as f:
        f.write(err_b)
    meta.update({
        "wall_s": round(wall, 2), "timed_out": timed_out,
        "returncode": proc.returncode,
        "stdout_bytes": len(out_b), "stderr_bytes": len(err_b),
        "stdout_sha256": __import__("hashlib").sha256(out_b).hexdigest(),
        "stderr_sha256": __import__("hashlib").sha256(err_b).hexdigest(),
        "finished_local": time.strftime("%Y-%m-%d %H:%M:%S%z"),
    })
    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2)
    print(json.dumps(meta, indent=2))

if __name__ == "__main__":
    main()
