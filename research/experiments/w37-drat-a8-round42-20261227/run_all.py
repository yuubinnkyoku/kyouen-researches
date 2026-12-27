#!/usr/bin/env python3
"""Round42 full a8 proof run: all 16807 normalized crosser tuples.

For each tuple idx:
   1. build the exact fixed-tuple CNF from encode.build_instance(8, idx);
  2. run PySAT CaDiCaL 1.9.5 with proof logging (single-threaded per worker);
  3. require UNSAT and extract CaDiCaL's text DRAT trace;
  4. drop 'd ' deletion lines (deletion-free DRAT; additions only), xz-compress
     and store the proof under full/proofs/;
  5. verify the stored deletion-free proof with an independently compiled
     drat-trim on the exact DIMACS CNF that CaDiCaL saw;
  6. write one results.tsv row with hashes, timings, solver stats and drat-trim
     VERIFIED status.  Temporary CNFs/proofs are removed after checking; the
     compressed proof is retained as evidence.

Bounded worker pool (default 12; override --workers) recycled fresh per chunk.  Supports --resume.
Any SAT, unknown, or unverified row raises an immediate ALERT.
"""
from __future__ import annotations
import argparse
import atexit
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
import tempfile
import time

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import encode  # noqa: E402
from pysat.solvers import Cadical195  # noqa: E402

FULL = HERE / "full"
PROOFS = FULL / "proofs"
TMPROOT = FULL / "tmp"
DRAT = HERE / "drat-trim.exe"
TARGET = 8
N_TUPLES = 16807

COLUMNS = [
    "idx", "crossers", "c12_count", "nv", "base_nv", "nclauses", "base_clauses",
    "status", "conflicts", "decisions", "propagations", "restarts",
    "solve_s", "proof_total_lines", "proof_add_lines", "proof_del_lines",
    "proof_mode", "proof_raw_bytes", "proof_xz_bytes", "proof_raw_sha256",
    "proof_xz_sha256", "cnf_sha256", "drat_status", "drat_exit",
    "drat_time_s", "drat_core_clauses", "drat_clauses", "drat_core_lemmas",
    "drat_lemmas", "drat_res_steps", "drat_rat_core", "drat_redundant_lits",
    "worker_wall_s", "proof_file",
]

_TMPDIR = None


def _get_tmpdir():
    global _TMPDIR
    if _TMPDIR is None:
        TMPROOT.mkdir(parents=True, exist_ok=True)
        _TMPDIR = tempfile.mkdtemp(prefix="w%d_" % os.getpid(), dir=str(TMPROOT))
    return Path(_TMPDIR)


def _cleanup_tmp():
    global _TMPDIR
    if _TMPDIR is not None:
        shutil.rmtree(_TMPDIR, ignore_errors=True)
        _TMPDIR = None


atexit.register(_cleanup_tmp)


def _sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def _write_cnf(path, clauses, nv):
    with open(path, "w", newline="\n") as f:
        f.write("p cnf %d %d\n" % (nv, len(clauses)))
        f.writelines(" ".join(map(str, c)) + " 0\n" for c in clauses)


def _parse_drat(stdout):
    out = {}
    m = re.search(r"c (\d+) of (\d+) clauses in core", stdout)
    if m:
        out["drat_core_clauses"], out["drat_clauses"] = int(m.group(1)), int(m.group(2))
    m = re.search(r"c (\d+) of (\d+) lemmas in core using (\d+) resolution steps", stdout)
    if m:
        out["drat_core_lemmas"], out["drat_lemmas"], out["drat_res_steps"] = map(int, m.groups())
    m = re.search(r"c (\d+) RAT lemmas in core; (\d+) redundant literals", stdout)
    if m:
        out["drat_rat_core"], out["drat_redundant_lits"] = map(int, m.groups())
    m = re.search(r"c verification time: ([\d.]+) seconds", stdout)
    if m:
        out["drat_time_s"] = float(m.group(1))
    return out


def _run_drat(cnf_path, proof_path, timeout=240):
    t = time.perf_counter()
    try:
        p = subprocess.run([str(DRAT), str(cnf_path), str(proof_path)],
                           capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return {"drat_status": "TIMEOUT", "drat_exit": -999, "stdout": "", "stderr": ""}
    dt = time.perf_counter() - t
    stdout, stderr = p.stdout, p.stderr
    verified = (p.returncode == 0 and re.search(r"^s VERIFIED\s*$", stdout, re.M) is not None)
    d = _parse_drat(stdout)
    d.update({"drat_status": "VERIFIED" if verified else "NOT_VERIFIED",
              "drat_exit": p.returncode, "drat_time_s": d.get("drat_time_s", dt),
              "drat_wall_s": dt})
    return d


def process_one(idx):
    """Worker: solve one fixed tuple with proof logging, verify, persist proof."""
    t_all = time.perf_counter()
    row = {k: "" for k in COLUMNS}
    row["idx"] = idx
    row["status"] = "ERROR"
    tmp = _get_tmpdir()
    s = None
    cnf_path = tmp / ("a8_idx%05d.cnf" % idx)
    add_path = tmp / ("a8_idx%05d.additions.drat" % idx)
    full_path = tmp / ("a8_idx%05d.full.drat" % idx)
    try:
        clauses, meta = encode.build_instance(TARGET, idx, "mtotalizer")
        row.update({
            "crossers": ",".join(map(str, meta["crossers"])),
            "c12_count": meta["c12_count"], "nv": meta["nv"],
            "base_nv": meta["base_nv"], "nclauses": meta["nclauses"],
            "base_clauses": meta["base_clauses"],
        })
        s = Cadical195(bootstrap_with=clauses, with_proof=True)
        t = time.perf_counter()
        r = s.solve()
        solve_s = time.perf_counter() - t
        stats = s.accum_stats()
        row.update({k: stats.get(k, "") for k in
                    ("conflicts", "decisions", "propagations", "restarts")})
        row["solve_s"] = round(solve_s, 4)

        if r is True:
            # Unexpected: an encoded trade for a8.  Record model and alert.
            P, N = encode.decode_model(s.get_model(), meta)
            alert = {"idx": idx, "crossers": meta["crossers"], "P": P, "N": N,
                     "note": "SAT model from fixed-tuple encoding; inspect encoding before any claim"}
            (FULL / ("ALERT_SAT_idx%05d.json" % idx)).write_text(json.dumps(alert, indent=1) + "\n")
            row["status"] = "SAT_UNEXPECTED"
            return row
        if r is not False:
            row["status"] = "UNKNOWN_UNEXPECTED"
            return row

        proof = s.get_proof()
        assert isinstance(proof, list) and len(proof) > 0, idx
        add_lines = [l for l in proof if not l.startswith("d ")]
        del_lines = [l for l in proof if l.startswith("d ")]
        # Round42: target8 instances are mostly refuted by unit propagation, and
        # CaDiCaL may append trailing 'd ...' cleanup deletions after the empty
        # clause.  The additions-only trace must therefore end in the empty
        # clause, not the raw trace's last line.  (Round41 happened to have no
        # trailing deletions; the old proof[-1] assertion was too strict.)
        assert add_lines and add_lines[-1] == "0", (idx, add_lines[-5:], proof[-5:])
        row["proof_total_lines"] = len(proof)
        row["proof_add_lines"] = len(add_lines)
        row["proof_del_lines"] = len(del_lines)

        _write_cnf(cnf_path, clauses, meta["nv"])
        cnf_bytes = cnf_path.read_bytes()
        row["cnf_sha256"] = _sha256_bytes(cnf_bytes)

        add_bytes = ("\n".join(add_lines) + "\n").encode("ascii")
        add_path.write_bytes(add_bytes)
        v = _run_drat(cnf_path, add_path)
        mode = "deletion_free"
        chosen_raw = add_bytes
        chosen_proof_path = None
        if v["drat_status"] != "VERIFIED":
            # Fallback: retain and verify CaDiCaL's full trace with deletions.
            full_bytes = ("\n".join(proof) + "\n").encode("ascii")
            full_path.write_bytes(full_bytes)
            v2 = _run_drat(cnf_path, full_path)
            if v2["drat_status"] == "VERIFIED":
                v = v2
                mode = "full_with_deletions"
                chosen_raw = full_bytes
            else:
                # Preserve both rejected proof candidates for diagnosis.
                rej = PROOFS / "REJECTED"
                rej.mkdir(parents=True, exist_ok=True)
                (rej / ("a8_idx%05d.additions.drat.xz" % idx)).write_bytes(lzma.compress(add_bytes, preset=6))
                (rej / ("a8_idx%05d.full.drat.xz" % idx)).write_bytes(lzma.compress(full_bytes, preset=6))
                row.update({k: v.get(k, "") for k in
                            ("drat_status", "drat_exit", "drat_time_s")})
                row["status"] = "PROOF_FAIL"
                (FULL / ("ALERT_PROOF_FAIL_idx%05d.json" % idx)).write_text(json.dumps(
                    {"idx": idx, "stdout": v.get("stdout", ""), "stderr": v.get("stderr", "")}, indent=1) + "\n")
                return row

        row["proof_mode"] = mode
        row["proof_raw_bytes"] = len(chosen_raw)
        xz = lzma.compress(chosen_raw, preset=6)
        row["proof_xz_bytes"] = len(xz)
        row["proof_raw_sha256"] = _sha256_bytes(chosen_raw)
        row["proof_xz_sha256"] = _sha256_bytes(xz)
        if mode == "deletion_free":
            proof_name = "a8_idx%05d.additions.drat.xz" % idx
        else:
            proof_name = "a8_idx%05d.full.drat.xz" % idx
        final_path = PROOFS / proof_name
        tmp_out = PROOFS / (proof_name + ".tmp%d" % os.getpid())
        tmp_out.write_bytes(xz)
        os.replace(tmp_out, final_path)
        row["proof_file"] = "full/proofs/" + proof_name
        row.update({k: v.get(k, "") for k in
                    ("drat_status", "drat_exit", "drat_time_s", "drat_core_clauses",
                     "drat_clauses", "drat_core_lemmas", "drat_lemmas", "drat_res_steps",
                     "drat_rat_core", "drat_redundant_lits")})
        # d["drat_time_s"] was replaced by wall time if parser found none; keep
        # actual checker-reported time when present.
        row["status"] = "UNSAT_VERIFIED"
        return row
    except Exception as e:  # noqa: BLE001
        row["status"] = "EXCEPTION"
        try:
            (FULL / ("ALERT_EXCEPTION_idx%05d.json" % idx)).write_text(
                json.dumps({"idx": idx, "error": repr(e)}, indent=1) + "\n")
        except Exception:
            pass
        return row
    finally:
        if s is not None:
            try:
                s.delete()
            except Exception:
                pass
        for p in (cnf_path, add_path, full_path):
            try:
                p.unlink()
            except FileNotFoundError:
                pass
            except Exception:
                pass
        row["worker_wall_s"] = round(time.perf_counter() - t_all, 4)


def _fmt_row(row):
    return "\t".join(str(row.get(c, "")) for c in COLUMNS)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=12)
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--end", type=int, default=N_TUPLES)
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--progress-every", type=int, default=25)
    ap.add_argument("--chunk-size", type=int, default=300,
                    help="tuples per fresh process-pool generation; bounds tasks per worker lifetime")
    ap.add_argument("--retry-rounds", type=int, default=2)
    args = ap.parse_args()
    assert 1 <= args.workers <= 32
    assert 1 <= args.chunk_size <= 1200
    FULL.mkdir(exist_ok=True)
    PROOFS.mkdir(exist_ok=True)
    # Clean only stale temporary scratch from any prior abrupt stop. Proofs are never touched.
    shutil.rmtree(TMPROOT, ignore_errors=True)
    TMPROOT.mkdir(exist_ok=True)
    results_path = FULL / "results.tsv"
    done = set()
    if args.resume and results_path.exists():
        with open(results_path, newline="") as f:
            hdr = f.readline().rstrip("\n").split("\t")
            assert hdr == COLUMNS, "existing results header mismatch"
            for line in f:
                if not line.strip():
                    continue
                parts = line.rstrip("\n").split("\t")
                d = dict(zip(hdr, parts))
                try:
                    i = int(d["idx"])
                except Exception:
                    continue
                if d.get("status") == "UNSAT_VERIFIED" and (HERE / d["proof_file"]).exists():
                    done.add(i)
        # Compact any duplicate or non-verified historical rows while keeping verified rows.
        seen = set()
        kept = []
        with open(results_path, newline="") as f:
            f.readline()
            for line in f:
                if not line.strip():
                    continue
                parts = line.rstrip("\n").split("\t")
                d = dict(zip(COLUMNS, parts))
                try:
                    i = int(d["idx"])
                except Exception:
                    continue
                if i in done and i not in seen and d.get("status") == "UNSAT_VERIFIED":
                    kept.append(line.rstrip("\n"))
                    seen.add(i)
        results_path.write_text("\t".join(COLUMNS) + "\n" + "\n".join(kept) + "\n", newline="\n")
        print("resume: %d verified rows already present (results compacted)" % len(done), flush=True)
        results_file = open(results_path, "a", newline="\n")
    else:
        results_file = open(results_path, "w", newline="\n")
        results_file.write("\t".join(COLUMNS) + "\n")
        results_file.flush()
        done = set()
    todo = [i for i in range(args.start, args.end) if i not in done]
    print("ROUND42 FULL RUN start=%d end=%d todo=%d workers=%d chunk_size=%d time=%s" % (
        args.start, args.end, len(todo), args.workers, args.chunk_size, time.strftime("%Y-%m-%d %H:%M:%S")), flush=True)
    t0 = time.time()
    n_done = 0
    n_bad = 0
    bytes_xz = 0
    bytes_raw = 0
    bad_rows = []
    pending = list(todo)
    # Fresh pool per chunk: at most chunk_size tasks total per pool generation
    # (300/12 = 25 average tasks per worker lifetime), avoiding Windows per-process
    # handle/temp accumulation seen after ~490 adjacent proof-logged solves in one worker.
    for retry_round in range(args.retry_rounds + 1):
        if not pending:
            break
        if retry_round > 0:
            print("RETRY ROUND %d pending=%d" % (retry_round, len(pending)), flush=True)
        next_pending = []
        nchunks = (len(pending) + args.chunk_size - 1) // args.chunk_size
        for ci in range(nchunks):
            chunk = pending[ci * args.chunk_size:(ci + 1) * args.chunk_size]
            got = {}
            pool_broken = None
            try:
                with cf.ProcessPoolExecutor(max_workers=args.workers) as ex:
                    futs = {ex.submit(process_one, i): i for i in chunk}
                    for fut in cf.as_completed(futs):
                        idx = futs[fut]
                        try:
                            row = fut.result()
                        except Exception as e:  # noqa: BLE001
                            if pool_broken is None:
                                pool_broken = repr(e)
                                print("ALERT CHUNK %d/%d POOL EXCEPTION idx=%s %r" % (ci + 1, nchunks, idx, e), flush=True)
                            continue
                        if row["status"] != "UNSAT_VERIFIED":
                            n_bad += 1
                            bad_rows.append({"idx": idx, "status": row["status"]})
                            print("ALERT idx=%d status=%s" % (idx, row["status"]), flush=True)
                            continue
                        results_file.write(_fmt_row(row) + "\n")
                        results_file.flush()
                        got[idx] = row
                        n_done += 1
                        bytes_xz += int(row["proof_xz_bytes"])
                        bytes_raw += int(row["proof_raw_bytes"])
                        if n_done % args.progress_every == 0 or n_done == len(todo):
                            el = time.time() - t0
                            rate = n_done / el if el > 0 else 0
                            eta = (len(todo) - n_done) / rate if rate > 0 else float("inf")
                            print("PROGRESS done=%d/%d bad=%d elapsed=%.1fs rate=%.2f/s eta=%.0fs stored_xz_this_run=%.1fMiB raw_this_run=%.1fMiB last_idx=%d pool_gen=%d" % (
                                n_done, len(todo), n_bad, el, rate, eta, bytes_xz / 1048576, bytes_raw / 1048576, idx, ci + 1), flush=True)
            except Exception as e:  # noqa: BLE001
                pool_broken = repr(e)
                print("ALERT CHUNK %d/%d OUTER EXCEPTION %r" % (ci + 1, nchunks, e), flush=True)
            finally:
                shutil.rmtree(TMPROOT, ignore_errors=True)
                TMPROOT.mkdir(parents=True, exist_ok=True)
            missing_chunk = [i for i in chunk if i not in got]
            if missing_chunk:
                print("CHUNK %d/%d incomplete got=%d retry_pending=%d pool_broken=%r" % (
                    ci + 1, nchunks, len(got), len(missing_chunk), pool_broken), flush=True)
                next_pending.extend(missing_chunk)
        pending = next_pending
    results_file.close()
    shutil.rmtree(TMPROOT, ignore_errors=True)
    el = time.time() - t0
    summary = {"todo": len(todo), "verified_this_run": n_done, "bad_attempts": n_bad,
               "bad_rows": bad_rows[:50], "bad_rows_count": len(bad_rows),
               "still_missing": pending[:100], "still_missing_count": len(pending),
               "elapsed_s": el, "workers": args.workers,
               "chunk_size": args.chunk_size,
               "stored_xz_bytes_this_run": bytes_xz, "raw_bytes_this_run": bytes_raw}
    (FULL / ("run_summary_%s.json" % time.strftime("%Y%m%d_%H%M%S"))).write_text(json.dumps(summary, indent=1) + "\n")
    print("ROUND42 FULL RUN END %s" % json.dumps({k: v for k, v in summary.items() if k != "bad_rows"}), flush=True)


if __name__ == "__main__":
    main()
