"""Watch ../independent_sat/results_long.jsonl without touching the parent's job.

Appends one JSON snapshot per poll to poll_log.jsonl:
  t (ISO local), n (records), uniq_orbits, counts per status, max seconds, file mtime/size.

Read-only on the parent's file; writes only into this directory.

usage: python poll.py [--interval 60] [--stop-at 86] [--max-minutes 120]
"""
import argparse
import collections
import datetime
import json
import os
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.abspath(os.path.join(HERE, "..", "independent_sat", "results_long.jsonl"))
OUT = os.path.join(HERE, "poll_log.jsonl")


def snapshot():
    now = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    if not os.path.exists(SRC):
        return {"t": now, "exists": False, "n": 0}
    st = os.stat(SRC)
    recs, bad = [], 0
    with open(SRC, "r", encoding="utf-8") as f:
        for ln in f:
            ln = ln.strip()
            if not ln:
                continue
            try:
                recs.append(json.loads(ln))
            except Exception:
                bad += 1
    by = {}
    for r in recs:
        by[r.get("orbit")] = r           # last record per orbit wins
    cnt = collections.Counter(r.get("status") for r in by.values())
    return {
        "t": now,
        "exists": True,
        "n": len(recs),
        "uniq_orbits": len(by),
        "counts": dict(sorted(cnt.items())),
        "bad_lines": bad,
        "max_seconds": max([r.get("seconds", 0) for r in by.values()] + [0]),
        "max_conflicts": max([r.get("conf_budget_used", 0) for r in by.values()] + [0]),
        "orbits": sorted(by),
        "mtime": datetime.datetime.fromtimestamp(st.st_mtime).astimezone().isoformat(
            timespec="seconds"),
        "size": st.st_size,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--interval", type=float, default=60.0)
    ap.add_argument("--stop-at", type=int, default=86)
    ap.add_argument("--max-minutes", type=float, default=180.0)
    a = ap.parse_args()
    t_end = time.time() + 60.0 * a.max_minutes
    while True:
        s = snapshot()
        with open(OUT, "a", encoding="utf-8") as f:
            f.write(json.dumps(s) + "\n")
        print("[%s] n=%s uniq=%s %s" % (s["t"], s.get("n"), s.get("uniq_orbits"),
                                        s.get("counts")), flush=True)
        if s.get("uniq_orbits", 0) >= a.stop_at:
            print("STOP: reached %d orbits" % a.stop_at, flush=True)
            break
        if time.time() > t_end:
            print("STOP: max-minutes", flush=True)
            break
        time.sleep(a.interval)


if __name__ == "__main__":
    main()
