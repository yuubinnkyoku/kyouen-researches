#!/usr/bin/env python3
"""Post-run independent re-check of a deterministic sample of stored a21 proofs.

For each selected tuple: regenerate the exact CNF from encode.py, require its
SHA256 equals the worker-recorded cnf_sha256, decompress the retained .xz proof
and require both raw/xz hashes, then run a fresh drat-trim process and require
exit 0 + s VERIFIED.  Output: full/reverify_sample.json.

Round28: regenerates the target a=21 CNF (x bound 20, y bound 13).
"""
from __future__ import annotations
import hashlib
import json
import lzma
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import encode  # noqa: E402

FULL = HERE / "full"
DRAT = HERE / "drat-trim.exe"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    with open(FULL / "results_sorted.tsv", "r", newline="") as f:
        lines = f.read().splitlines()
    hdr = lines[0].split("\t")
    rows = {int(d["idx"]): d for d in (dict(zip(hdr, l.split("\t"))) for l in lines[1:])}
    summary = json.loads((FULL / "results_summary_all.json").read_text())
    agg = summary["aggregate"]
    sel = set(range(0, 16807, 100))  # 169 rows spanning the full index range
    sel.update([0, 1, 7855, 7873, 7874, 7886, 7890, 9219, 16806])
    sel.update(x[0] for x in agg["top_xz"][:10])
    sel.update(x[0] for x in agg["top_solve_s"][:10])
    sel.update(x[0] for x in agg["top_conflicts"][:10])
    sel.update(x[0] for x in agg["top_drat_time_s"][:10])
    sel = sorted(sel)
    tmp = FULL / "reverify_tmp"
    tmp.mkdir(exist_ok=True)
    out = []
    bad = []
    t0 = time.time()
    for n, idx in enumerate(sel):
        r = rows[idx]
        p = HERE / r["proof_file"]
        t = time.perf_counter()
        rec = {"idx": idx}
        try:
            clauses, meta = encode.build_instance(21, idx, "mtotalizer")
            rec["target"] = meta["target"]
            cnf_bytes = ("p cnf %d %d\n" % (meta["nv"], len(clauses)) +
                         "".join(" ".join(map(str, c)) + " 0\n" for c in clauses)).encode("ascii")
            rec["cnf_sha_matches_worker"] = sha(cnf_bytes) == r["cnf_sha256"]
            b = p.read_bytes()
            rec["xz_sha_matches"] = sha(b) == r["proof_xz_sha256"]
            raw = lzma.decompress(b)
            rec["raw_sha_matches"] = sha(raw) == r["proof_raw_sha256"]
            rec["raw_ends_empty_clause"] = raw.decode("ascii").splitlines()[-1] == "0"
            cn = tmp / ("idx%05d.cnf" % idx)
            pr = tmp / ("idx%05d.additions.drat" % idx)
            cn.write_bytes(cnf_bytes)
            pr.write_bytes(raw)
            c = subprocess.run([str(DRAT), str(cn), str(pr)], capture_output=True, text=True, timeout=240)
            rec["drat_exit"] = c.returncode
            rec["drat_verified"] = (c.returncode == 0 and re.search(r"^s VERIFIED\s*$", c.stdout, re.M) is not None)
            m = re.search(r"c verification time: ([\d.]+) seconds", c.stdout)
            rec["drat_time_s"] = float(m.group(1)) if m else None
            rec["wall_s"] = round(time.perf_counter() - t, 3)
            cn.unlink(); pr.unlink()
            if not all([rec["cnf_sha_matches_worker"], rec["xz_sha_matches"], rec["raw_sha_matches"],
                        rec["raw_ends_empty_clause"], rec["drat_verified"]]):
                bad.append(rec)
            out.append(rec)
        except Exception as e:  # noqa: BLE001
            rec["error"] = repr(e)
            bad.append(rec)
        if (n + 1) % 20 == 0 or n + 1 == len(sel):
            print("reverified %d/%d bad=%d elapsed=%.1fs" % (n + 1, len(sel), len(bad), time.time() - t0), flush=True)
    shutil.rmtree(tmp, ignore_errors=True)
    res = {"selected": len(sel), "reverified_ok": len(out) - len([b for b in bad if "error" not in b or b.get("drat_verified")]) if False else sum(1 for r in out if r.get("drat_verified") and r.get("cnf_sha_matches_worker") and r.get("xz_sha_matches") and r.get("raw_sha_matches")),
           "bad": bad, "selection": "every 100th index (169) + boundary/pilot/heavy-adjacent indices {0,1,7855,7873,7874,7886,7890,9219,16806} + top10 xz/solve/conflicts/drat-time",
           "rows": out, "elapsed_s": round(time.time() - t0, 2)}
    (FULL / "reverify_sample.json").write_text(json.dumps(res, indent=1) + "\n")
    print("REVERIFY SAMPLE RESULT", res["reverified_ok"], "/", len(sel), "bad", len(bad), "elapsed", res["elapsed_s"])


if __name__ == "__main__":
    main()
