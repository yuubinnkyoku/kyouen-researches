#!/usr/bin/env python3
"""Small parameter screen for rtabu / original tabu / SA. Writes logs only."""
from __future__ import annotations
import subprocess, sys, time, re
from pathlib import Path
from collections import Counter

BASE = Path(__file__).resolve().parent.parent
EXE = BASE / "bin" / "randwalk2.exe"
GEOM = BASE / "data" / "geom.txt"
LOGS = BASE / "logs"

# (label, mode, secs, tasks, params...)
CONFIGS = [
    ("r_t8_12_c0", "rtabu", 4.0, 24, ["8", "12", "0", "183001", "16", "0"]),
    ("r_t8_12_c1", "rtabu", 4.0, 24, ["8", "12", "0", "183101", "16", "1.0"]),
    ("r_t8_12_c2", "rtabu", 4.0, 24, ["8", "12", "0", "183201", "16", "2.0"]),
    ("r_t4_8_c0", "rtabu", 4.0, 24, ["4", "8", "0", "183301", "16", "0"]),
    ("r_t2_5_c0", "rtabu", 4.0, 24, ["2", "5", "0", "183401", "16", "0"]),
    ("r_t12_20_c0", "rtabu", 4.0, 24, ["12", "20", "0", "183501", "16", "0"]),
    ("r_t20_30_c0", "rtabu", 4.0, 24, ["20", "30", "0", "183601", "16", "0"]),
    ("r_t8_12_v1_c0", "rtabu", 4.0, 24, ["8", "12", "1", "183701", "16", "0"]),
    ("r_t5_15_c0", "rtabu", 4.0, 24, ["5", "15", "0", "183801", "16", "0"]),
    ("r_t30_40_c0", "rtabu", 4.0, 24, ["30", "40", "0", "183901", "16", "0"]),
]


def main():
    out = []
    for label, mode, secs, tasks, params in CONFIGS:
        tsv = LOGS / f"tune_{label}.tsv"
        err = LOGS / f"tune_{label}.err"
        cmd = [str(EXE), mode, str(GEOM), str(tsv), str(secs), str(tasks), *params]
        t0 = time.time()
        with open(err, "w") as fe:
            subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=fe, check=False)
        wall = time.time() - t0
        hits = []
        if tsv.exists():
            for ln in tsv.read_text().splitlines():
                if ln.startswith("HIT\t"):
                    p = ln.split("\t")
                    hits.append((int(p[2]), int(p[3]), int(p[4]), float(p[5]), float(p[6]), p[7]))
        el = err.read_text(errors="replace") if err.exists() else ""
        restarts = len(re.findall(r"^RESTART\t", el, re.M))
        hitrst = len(re.findall(r"^RESTART\t.*\thit=1\t", el, re.M))
        stat = [ln for ln in el.splitlines() if ln.startswith("STAT\t")]
        m = re.search(r"ALLDONE\t.*wall=([0-9.]+)", el)
        # parse steps totals
        steps = 0
        if mode == "rtabu":
            for ln in stat:
                mm = re.search(r"steps=(\d+)", ln)
                if mm: steps += int(mm.group(1))
        hit_time = sorted(x[5] for x in hits)
        msg = (f"{label:16s} mode={mode} tasks={tasks} secs={secs} wall={wall:.2f} rawHits={len(hits)} "
               f"distinct={len(set(x[5] for x in hits))} restarts={restarts} hitRestarts={hitrst} steps={steps} "
               f"hitTaskElapsed={sorted(round(x[4],2) for x in hits)}")
        print(msg, flush=True)
        out.append(msg)
    (BASE / "out" / "tune_summary.txt").write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
