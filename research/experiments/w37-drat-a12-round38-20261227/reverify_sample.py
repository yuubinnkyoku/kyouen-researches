#!/usr/bin/env python3
"""Round38 a12 post-run independent re-check of a deterministic sample of stored proofs.

For each selected tuple: regenerate the exact CNF from encode.py, require its
SHA256 equals the worker-recorded cnf_sha256, decompress the retained .xz proof
and require both raw/xz hashes, then run a fresh drat-trim process and require
exit 0 + s VERIFIED.  Output: full/reverify_sample.json.

Round33 scratch optimization (unchanged from round32): the selected proofs are independent and each
fresh drat-trim is a separate subprocess, so the same per-proof checks run in a
bounded process pool (default up to 8 workers). Results are returned in the
same sorted selection order and the same output schema as round31.
"""
from __future__ import annotations
import concurrent.futures as cf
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

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import encode  # noqa: E402

FULL = HERE / "full"
DRAT = HERE / "drat-trim.exe"
TMP = FULL / "reverify_tmp"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def _reverify_one(task):
    idx, proof_file, cnf_sha256, proof_xz_sha256, proof_raw_sha256 = task
    t = time.perf_counter()
    rec = {"idx": idx}
    cn = TMP / ("idx%05d_p%d.cnf" % (idx, os.getpid()))
    pr = TMP / ("idx%05d_p%d.additions.drat" % (idx, os.getpid()))
    try:
        clauses, meta = encode.build_instance(12, idx, "mtotalizer")
        cnf_bytes = ("p cnf %d %d\n" % (meta["nv"], len(clauses)) +
                     "".join(" ".join(map(str, c)) + " 0\n" for c in clauses)).encode("ascii")
        rec["cnf_sha_matches_worker"] = sha(cnf_bytes) == cnf_sha256
        b = (HERE / proof_file).read_bytes()
        rec["xz_sha_matches"] = sha(b) == proof_xz_sha256
        raw = lzma.decompress(b)
        rec["raw_sha_matches"] = sha(raw) == proof_raw_sha256
        rec["raw_ends_empty_clause"] = raw.decode("ascii").splitlines()[-1] == "0"
        cn.write_bytes(cnf_bytes)
        pr.write_bytes(raw)
        c = subprocess.run([str(DRAT), str(cn), str(pr)], capture_output=True, text=True, timeout=240)
        rec["drat_exit"] = c.returncode
        rec["drat_verified"] = (c.returncode == 0 and re.search(r"^s VERIFIED\s*$", c.stdout, re.M) is not None)
        m = re.search(r"c verification time: ([\d.]+) seconds", c.stdout)
        rec["drat_time_s"] = float(m.group(1)) if m else None
        rec["wall_s"] = round(time.perf_counter() - t, 3)
        if not all([rec["cnf_sha_matches_worker"], rec["xz_sha_matches"], rec["raw_sha_matches"],
                    rec["raw_ends_empty_clause"], rec["drat_verified"], rec["drat_exit"] == 0]):
            rec["failed_checks"] = True
    except Exception as e:  # noqa: BLE001
        rec["error"] = repr(e)
    finally:
        for p in (cn, pr):
            try:
                p.unlink()
            except FileNotFoundError:
                pass
            except Exception:
                pass
    return rec


def main():
    with open(FULL / "results_sorted.tsv", "r", newline="") as f:
        lines = f.read().splitlines()
    hdr = lines[0].split("\t")
    rows = {int(d["idx"]): d for d in (dict(zip(hdr, l.split("\t"))) for l in lines[1:])}
    summary = json.loads((FULL / "results_summary_all.json").read_text())
    agg = summary["aggregate"]
    sel = set(range(0, 16807, 100))  # 169 rows spanning the full index range
    sel.update([0, 1, 2, 3, 4, 8, 16, 56, 60, 100, 632, 7890, 9219, 16806])
    sel.update(x[0] for x in agg["top_xz"][:10])
    sel.update(x[0] for x in agg["top_solve_s"][:10])
    sel.update(x[0] for x in agg["top_conflicts"][:10])
    sel.update(x[0] for x in agg["top_drat_time_s"][:10])
    sel = sorted(sel)
    shutil.rmtree(TMP, ignore_errors=True)
    TMP.mkdir(exist_ok=True)
    tasks = [(idx, rows[idx]["proof_file"], rows[idx]["cnf_sha256"],
              rows[idx]["proof_xz_sha256"], rows[idx]["proof_raw_sha256"]) for idx in sel]
    workers = min(8, len(tasks), os.cpu_count() or 1)
    t0 = time.time()
    print("reverify pool workers=%d selected=%d" % (workers, len(sel)), flush=True)
    with cf.ProcessPoolExecutor(max_workers=workers) as ex:
        out = list(ex.map(_reverify_one, tasks, chunksize=1))
    bad = []
    for rec in out:
        if rec.get("error") is not None or rec.get("failed_checks"):
            bad.append(rec)
    shutil.rmtree(TMP, ignore_errors=True)
    reverified_ok = sum(1 for r in out if r.get("drat_verified") and r.get("drat_exit") == 0
                        and r.get("cnf_sha_matches_worker") and r.get("xz_sha_matches")
                        and r.get("raw_sha_matches") and r.get("raw_ends_empty_clause"))
    res = {"selected": len(sel), "reverified_ok": reverified_ok,
           "bad": bad, "selection": "every 100th index (169) + preflight special/representative indices 0,1,2,3,4,8,16,56,60,100,632,7890,9219,16806 + top10 xz/solve/conflicts/drat-time",
           "rows": out, "elapsed_s": round(time.time() - t0, 2)}
    (FULL / "reverify_sample.json").write_text(json.dumps(res, indent=1) + "\n")
    print("REVERIFY SAMPLE RESULT", res["reverified_ok"], "/", len(sel), "bad", len(bad), "elapsed", res["elapsed_s"], flush=True)


if __name__ == "__main__":
    main()
