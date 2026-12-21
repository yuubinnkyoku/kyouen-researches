#!/usr/bin/env python3
"""Closeout window structural audit 13 (174th host kit).

Standalone verifier: recomputes every structural gate of the closeout
window (c05e2e41, e648e910] from the two published data files in this
experiment directory (output/window-audit-data-174.json and
output/blob-results-174.jsonl) and prints one PASS/FAIL line per gate.
Audit-only: no measurement, no verdict consumption; the standard 11x11
empty board remains UNKNOWN. All rows in any lane remain adoption-pending
scratch; WIN/LOSS rulings belong to the chain owner only.

Usage:  python3 closeout-window-structural-audit-13-one-hundred-seventy-fourth-host.py \
            [--data DIR] [--tamper T1|T2|T3|T4|T5]
DIR defaults to the directory containing this script's parent output/.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EXPECTED = {
    "n_commits": 17,
    "total_additions": 24462,
    "total_deletions": 23,
    "total_paths": 258,
    "status_added": 241,
    "status_modified": 17,
    "blob_n": 241,
    "blob_sha_exact": 241,
    "blob_line_exact": 241,
    "blob_bytes": 852342,
    "blob_non_ok": 0,
    "raw_nulls": 0,
    "merges": 0,
    "multi_ns": 0,
    "ts_reversals": 0,
    "ts_ties": 0,
}
BOUNDARY = "c05e2e412f96362edb9708970ff5bfbe3e901cff"
END = "e648e910230fd7623f555589b4543e960906af63"


def load(data_dir, tamper=None):
    with open(os.path.join(data_dir, "window-audit-data-174.json")) as f:
        data = json.load(f)
    blobs = []
    with open(os.path.join(data_dir, "blob-results-174.jsonl")) as f:
        for line in f:
            line = line.strip()
            if line:
                blobs.append(json.loads(line))
    if tamper == "T1" and blobs:
        blobs[0]["sha_match"] = False
    elif tamper == "T2" and data["commits"]:
        k = sorted(data["commit_records"])[0]
        data["commit_records"][k]["stats"]["additions"] = (
            (data["commit_records"][k]["stats"]["additions"] or 0) + 1
        )
    elif tamper == "T3" and len(data["commits"]) > 1:
        c = data["commits"]
        c[0]["date"], c[1]["date"] = c[1]["date"], c[0]["date"]
        data["commit_records"][c[0]["sha"]]["date"] = c[0]["date"]
        data["commit_records"][c[1]["sha"]]["date"] = c[1]["date"]
    elif tamper == "T4" and blobs:
        blobs = blobs[:-1]
    elif tamper == "T5":
        data["blob_verification"]["bytes_verified"] += 1
    return data, blobs


def main():
    args = sys.argv[1:]
    data_dir = os.path.join(os.path.dirname(HERE), "output")
    tamper = None
    i = 0
    while i < len(args):
        if args[i] == "--data":
            data_dir = args[i + 1]
            i += 2
        elif args[i] == "--tamper":
            tamper = args[i + 1]
            i += 2
        else:
            print("unknown arg", args[i])
            return 2
    data, blobs = load(data_dir, tamper)

    failures = []
    out = []

    def gate(name, ok, detail):
        out.append(f"{'PASS' if ok else 'FAIL'} {name} {detail}")
        if not ok:
            failures.append(name)

    # [1] window shape
    shas = [c["sha"] for c in data["commits"]]
    gate("1.window", len(shas) == EXPECTED["n_commits"] and
         len(set(shas)) == EXPECTED["n_commits"] and
         data["window"]["boundary_excluded"] == BOUNDARY and
         data["window"]["end_inclusive"] == END,
         f"n={len(shas)} boundary={data['window']['boundary_excluded'][:8]} end={data['window']['end_inclusive'][:8]}")

    # [2] addsSum == stats.additions per commit
    adds_bad, dels_bad, raw_nulls, merges, multi_ns, log_less = [], [], 0, [], [], []
    tot_add = tot_del = tot_files = 0
    status_counts = {}
    added_pairs = []
    for c in data["commits"]:
        r = data["commit_records"][c["sha"]]
        st = r["stats"] or {}
        a_stat = st.get("additions") or 0
        d_stat = st.get("deletions") or 0
        tot_add += a_stat
        tot_del += d_stat
        tot_files += r["n_files"]
        fadd = fdel = rn = 0
        nss = set()
        has_log = False
        for f in r["files"]:
            name, status, a, d = f
            status_counts[status] = status_counts.get(status, 0) + 1
            if a is None:
                rn += 1
            else:
                fadd += a
            if d is not None:
                fdel += d
            if status == "added":
                added_pairs.append((c["sha"], name, a))
            if name.startswith("research/experiments/"):
                nss.add("/".join(name.split("/")[:3]))
            elif name.startswith("research/log/"):
                has_log = True
        raw_nulls += rn
        if fadd != a_stat:
            adds_bad.append(c["sha"][:8])
        if fdel != d_stat:
            dels_bad.append(c["sha"][:8])
        if len(nss) > 1:
            multi_ns.append(c["sha"][:8])
        if not has_log:
            log_less.append(c["sha"][:8])
    gate("2.addsSum", not adds_bad and raw_nulls == EXPECTED["raw_nulls"],
         f"addsSum==additions {EXPECTED['n_commits'] - len(adds_bad)}/{EXPECTED['n_commits']} raw_nulls={raw_nulls}")
    gate("3.delsSum", not dels_bad,
         f"delsSum==deletions {EXPECTED['n_commits'] - len(dels_bad)}/{EXPECTED['n_commits']}")

    # [4] timestamp chain (chronological order as published)
    ts_viol, ties = [], []
    prev = None
    for c in data["commits"]:
        d = c["date"]
        if prev is not None:
            if d < prev:
                ts_viol.append(c["sha"][:8])
            elif d == prev:
                ties.append(c["sha"][:8])
        prev = d
    gate("4.timestamps", not ts_viol and len(ties) == EXPECTED["ts_ties"],
         f"reversals={len(ts_viol)} ties={len(ties)} (strictly increasing)")

    # [5] merges / namespaces
    merge_commits = [c["sha"][:8] for c in data["commits"]
                     if c.get("msg_first_line", "").startswith("Merge")]
    gate("5.linear", len(merge_commits) == EXPECTED["merges"] and len(multi_ns) == EXPECTED["multi_ns"],
         f"merges={len(merge_commits)} multi_ns={len(multi_ns)}")

    # [6] totals
    gate("6.totals",
         tot_add == EXPECTED["total_additions"] and tot_del == EXPECTED["total_deletions"] and
         tot_files == EXPECTED["total_paths"] and
         status_counts.get("added") == EXPECTED["status_added"] and
         status_counts.get("modified") == EXPECTED["status_modified"],
         f"add={tot_add} del={tot_del} paths={tot_files} added={status_counts.get('added')} modified={status_counts.get('modified')}")

    # [7] blob coverage: every added path has exactly one blob record and vice versa
    blob_pairs = [(b["csha"], b["path"]) for b in blobs]
    added_set = {(sha[:8], name) for sha, name, _ in added_pairs}
    blob_set = set(blob_pairs)
    cov_ok = (len(blobs) == len(added_pairs) == EXPECTED["blob_n"] and
              len(blob_pairs) == len(blob_set) and blob_set == added_set)
    gate("7.coverage", cov_ok,
         f"added_paths={len(added_pairs)} blob_records={len(blobs)} unique={len(blob_set)} set_equal={blob_set == added_set}")

    # [8] blob sha + line exactness
    sha_ok = sum(1 for b in blobs if b.get("sha_match"))
    line_ok = sum(1 for b in blobs if b.get("line_match"))
    non_ok = sum(1 for b in blobs if b.get("status") != "OK")
    gate("8.blob", sha_ok == EXPECTED["blob_sha_exact"] and
         line_ok == EXPECTED["blob_line_exact"] and non_ok == EXPECTED["blob_non_ok"],
         f"sha_exact={sha_ok}/{len(blobs)} line_exact={line_ok}/{len(blobs)} non_ok={non_ok}")

    # [9] blob byte total
    bytes_total = sum(b.get("bytes", 0) for b in blobs)
    gate("9.bytes", bytes_total == EXPECTED["blob_bytes"], f"bytes={bytes_total}")

    # [10] self-claim consistency with the data header
    bv = data["blob_verification"]
    gate("10.selfclaim",
         bv["n_files"] == len(blobs) and bv["sha_exact"] == sha_ok and
         bv["line_exact"] == line_ok and bv["bytes_verified"] == bytes_total and
         bv["non_ok"] == non_ok,
         f"header n={bv['n_files']} sha={bv['sha_exact']} line={bv['line_exact']} bytes={bv['bytes_verified']}")

    # [11] log-less commits are the disclosed legal lane pattern (multi-part
    # publishes land their log in the final commit); count only, no gate on 0.
    out.append(f"INFO log_less_commits={len(log_less)} (legal multi-part lane pattern, disclosed)")

    for line in out:
        print(line)
    print(f"FAILURES: {len(failures)}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
