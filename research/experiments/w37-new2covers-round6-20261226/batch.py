"""Parallel batch launcher for ls6.exe jobs. Usage: python batch.py manifest.json [workers]"""
import concurrent.futures, json, os, subprocess, sys, time

SCR = os.path.dirname(os.path.abspath(__file__))
EXE = os.path.join(SCR, "ls6.exe")


def run_job(job):
    args = [EXE] + job["args"]
    log = os.path.join(SCR, job["log"])
    os.makedirs(os.path.dirname(log), exist_ok=True)
    if "--prefix" in args:
        pref = args[args.index("--prefix") + 1]
        os.makedirs(os.path.dirname(os.path.join(SCR, pref)), exist_ok=True)
    t0 = time.time()
    timeout = job.get("seconds", 30) + 15
    try:
        with open(log, "w") as f:
            p = subprocess.run(args, stdout=f, stderr=subprocess.STDOUT, timeout=timeout, cwd=SCR)
        rc = p.returncode
    except subprocess.TimeoutExpired:
        rc = "TIMEOUT"
    return job["id"], rc, round(time.time() - t0, 2), log


def main():
    manifest = json.load(open(sys.argv[1]))
    workers = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    jobs = manifest["jobs"] if isinstance(manifest, dict) else manifest
    t0 = time.time()
    done = 0
    hits = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(run_job, j): j for j in jobs}
        for fut in concurrent.futures.as_completed(futs):
            jid, rc, el, log = fut.result()
            done += 1
            txt = open(log, errors="replace").read()
            found = [ln for ln in txt.splitlines() if ("FOUND" in ln or "VALID" in ln)]
            if found:
                hits.append((jid, found))
                print("HIT", jid, found[:3], flush=True)
            if rc not in (0,):
                print("WARN", jid, "rc", rc, "elapsed", el, flush=True)
            if done % 8 == 0 or done == len(jobs):
                print("progress", done, "/", len(jobs), "wall", round(time.time() - t0, 1), flush=True)
    print("BATCH DONE wall", round(time.time() - t0, 1), "hits", len(hits))


if __name__ == "__main__":
    main()
