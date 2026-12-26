#!/usr/bin/env python3
"""Second small screen: restart cap and tenure under cap. Writes logs only."""
from __future__ import annotations
import subprocess, time, re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
EXE = BASE / "bin" / "randwalk2.exe"
GEOM = BASE / "data" / "geom.txt"
LOGS = BASE / "logs"

CONFIGS = [
    ("c015_t8_12", 0.15, 4.0, 32, ["8", "12", "0", "184001", "16", "0.15"]),
    ("c025_t8_12", 0.25, 4.0, 32, ["8", "12", "0", "184101", "16", "0.25"]),
    ("c050_t8_12", 0.50, 4.0, 32, ["8", "12", "0", "184201", "16", "0.50"]),
    ("c075_t8_12", 0.75, 4.0, 32, ["8", "12", "0", "184301", "16", "0.75"]),
    ("c100_t8_12", 1.00, 4.0, 32, ["8", "12", "0", "184401", "16", "1.00"]),
    ("c150_t8_12", 1.50, 4.0, 32, ["8", "12", "0", "184501", "16", "1.50"]),
    ("c050_t4_8", 0.50, 4.0, 32, ["4", "8", "0", "184601", "16", "0.50"]),
    ("c050_t10_16", 0.50, 4.0, 32, ["10", "16", "0", "184701", "16", "0.50"]),
]


def main():
    out = []
    for label, cap, secs, tasks, params in CONFIGS:
        tsv = LOGS / f"tune2_{label}.tsv"
        err = LOGS / f"tune2_{label}.err"
        cmd = [str(EXE), "rtabu", str(GEOM), str(tsv), str(secs), str(tasks), *params]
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
        steps = sum(int(x) for x in re.findall(r"^STAT\t.*steps=(\d+)", el, re.M))
        msg = (f"{label:16s} cap={cap} tasks={tasks} secs={secs} wall={wall:.2f} rawHits={len(hits)} "
               f"distinct={len(set(x[5] for x in hits))} restarts={restarts} steps={steps} "
               f"restartHitRate={len(hits)/max(restarts,1):.4f} hitsPerCoreSec={len(hits)/(tasks*secs):.4f} "
               f"times={sorted(round(x[4],2) for x in hits)}")
        print(msg, flush=True)
        out.append(msg)
    (BASE / "out" / "tune2_summary.txt").write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
