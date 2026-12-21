#!/usr/bin/env python3
# Closeout window structural audit 12 (172nd host, nominal at build time) --
# verifier for the window (337bffb8, c05e2e41] on yuubinnkyoku/kyouen-researches.
#
# This script is audit-only: it re-derives every structural check from the
# published data file (output/window-audit-data-172.json) and the blob-level
# sample results (output/blob-sample-results-172.jsonl), compares them with
# the PIN constants below, runs five tamper controls on in-memory copies, and
# prints a deterministic capture. Exit code is non-zero on any gate failure.
#
# Collection transport (2026-12-07 ~06:06Z): github_app list_commits
# (date order, fields sha/commit) walking back from the window end to the
# boundary commit 337bffb8 (excluded), then get_commit detail=stats with
# perPage=100 and page-walk while pages come back full (pagination-aware;
# no commit in this window needed a second page -- max n_files 151 came back
# in one page, pages==1 for all 265).
#
# Epistemic state: standard 11x11 empty board UNKNOWN; no verdicts consumed;
# this kit performs no measurement and adjudicates nothing.

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "output", "window-audit-data-172.json")
BLOB = os.path.join(HERE, "..", "output", "blob-sample-results-172.jsonl")

# ---------------- PINs (measured 2026-12-07, transport above) ----------------
PIN = {
    "n_commits": 265,
    "window_after": "337bffb87f474a502573844c4ae2ec8107ee5f0b",
    "window_first": "eecc03d37241b0411df45029ea1656ce2c9d1fa0",
    "window_last": "c05e2e412f96362edb9708970ff5bfbe3e901cff",
    "total_additions": 2415129,
    "total_deletions": 1063,
    "total_paths": 2202,
    "status_counts": {"added": 2005, "modified": 184, "removed": 4, "renamed": 9},
    "adds_sum_ok": 265,
    "dels_sum_ok": 265,
    "raw_null_files": [
        ["b7066c12", "research/experiments/w37-quotient-exact-20261206/output/logs/p3_01.log", "added"],
        ["e8964514", "research/experiments/w37-quotient-exact-20261206/output/logs/p3_01.log", "removed"],
        ["d4ca2ad1", "research/knowledge/items/K1739-orbit-quotient-exact-enumeration.md", "renamed"],
        ["878a895c", "research/experiments/w37-involution-classes-20261207/output/census_rerun.log", "removed"],
        ["dc5c92da", "research/knowledge/items/K1780-polar-pairing-identity-movoid.md", "removed"],
        ["dc5c92da", "research/knowledge/items/K1781-polar-pairing-verification-spectrum-invariant.md", "removed"],
    ],
    "ts_reversals": 0,
    "ts_ties": [["cda6ae3d", "14297e3c", "2026-12-06T16:42:38Z"]],
    "merges": [
        ["3c3cedf1", 7754], ["8a45e9f8", 62680], ["311efaa9", 195],
        ["0cb1d5ef", 497], ["d2c6af1c", 48797], ["1b06d85e", 5],
        ["38c6f0cb", 938], ["0cbb1dd2", 908],
    ],
    "multi_ns": [
        ["3c3cedf1", ["research/experiments/n11-148th-kit6-second-host-verification-one-hundred-fiftieth-host",
                       "research/experiments/n11-149th-kit10-second-host-verification-one-hundred-fiftieth-host",
                       "research/experiments/n11-149th-kit8-second-host-verification-one-hundred-fiftieth-host",
                       "research/experiments/n11-149th-kit9-second-host-verification-one-hundred-fiftieth-host",
                       "research/experiments/n11-closeout-window-structural-audit-10-one-hundred-fiftieth-host",
                       "research/experiments/n11-closeout-window-structural-audit-11-one-hundred-fifty-first-host"]],
        ["2efba8d1", ["research/experiments/n11-149th-kit7-second-host-verification-one-hundred-fiftieth-host",
                       "research/experiments/n11-149th-kit8-second-host-verification-one-hundred-fiftieth-host"]],
    ],
    "blob_fetches": 142,
    "blob_ok": 139,
    "blob_schema_fail": 1,
    "blob_empty_text": 2,
    "blob_line_ok": 112,
    "blob_line_na": 27,
    "blob_transport_fail": [
        ["b7066c12", "research/experiments/w37-quotient-exact-20261206/output/logs/p3_01.log"],
        ["ec00f5b0", "research/experiments/w37-involution-classes-20261207/output/runs/class4-m2.log"],
        ["ec00f5b0", "research/experiments/w37-involution-classes-20261207/output/runs/outer-m2.log"],
    ],
    "blob_bytes_verified": 1590141,
}


def load():
    with open(DATA, "r", encoding="utf-8") as f:
        data = json.load(f)
    recs = [json.loads(l) for l in open(BLOB, "r", encoding="utf-8") if l.strip()]
    return data, recs


def check(data, blob, pin):
    """Re-derive every quantity from data+blob; return (lines, failures)."""
    fails = []
    L = []
    cs = data["commits"]

    def gate(name, ok, detail=""):
        L.append(("PASS " if ok else "FAIL ") + name + ((" :: " + detail) if detail else ""))
        if not ok:
            fails.append(name)

    gate("1.data.parses.265.unique",
         len(cs) == pin["n_commits"] and len({c["sha"] for c in cs}) == pin["n_commits"],
         f"n={len(cs)}")
    gate("2.window.bounds",
         data["window"]["after"] == pin["window_after"]
         and cs[0]["sha"] == pin["window_first"]
         and cs[-1]["sha"] == pin["window_last"],
         f"first={cs[0]['sha'][:8]} last={cs[-1]['sha'][:8]}")

    adds_ok = dels_ok = 0
    raw_nulls = []
    tot_a = tot_d = tot_p = 0
    sc = {}
    for c in cs:
        fa = fd = 0
        for f in c["files"]:
            p, st, a, d = f
            sc[st] = sc.get(st, 0) + 1
            if a is None:
                raw_nulls.append([c["sha"][:8], p, st])
            else:
                fa += a
            if d is not None:
                fd += d
        if fa == c["additions"]:
            adds_ok += 1
        if fd == c["deletions"]:
            dels_ok += 1
        tot_a += c["additions"]; tot_d += c["deletions"]; tot_p += c["n_files"]
    gate("3.addsSum==stats.additions", adds_ok == pin["adds_sum_ok"], f"{adds_ok}/{len(cs)}")
    gate("4.delsSum==stats.deletions", dels_ok == pin["dels_sum_ok"], f"{dels_ok}/{len(cs)}")
    gate("5.window.totals",
         tot_a == pin["total_additions"] and tot_d == pin["total_deletions"] and tot_p == pin["total_paths"],
         f"add={tot_a} del={tot_d} paths={tot_p}")
    gate("6.status.counts", sc == pin["status_counts"], json.dumps(sc, sort_keys=True))
    rn = sorted(raw_nulls)
    gate("7.rawnull.files.exact",
         rn == sorted(pin["raw_null_files"]), f"{len(rn)} files")

    ties = []
    revs = 0
    prev = None
    for c in cs:
        if prev is not None:
            if c["date"] < prev["date"]:
                revs += 1
            elif c["date"] == prev["date"]:
                ties.append([prev["sha"][:8], c["sha"][:8], c["date"]])
        prev = c
    gate("8.timestamps.no.reversal", revs == pin["ts_reversals"], f"reversals={revs}")
    gate("9.timestamps.ties.exact", ties == pin["ts_ties"], f"ties={ties}")

    merges = [[c["sha"][:8], c["additions"]] for c in cs if c["msg"].startswith("Merge")]
    gate("10.merges.exact", merges == pin["merges"], f"n={len(merges)}")

    multi = []
    for c in cs:
        nss = sorted({"/".join(f[0].split("/")[:3]) for f in c["files"]
                      if f[0].startswith("research/experiments/")})
        if len(nss) > 1:
            multi.append([c["sha"][:8], nss])
    gate("11.multi.experiment.ns", multi == pin["multi_ns"], f"n={len(multi)}")

    n = len(blob)
    ok = [r for r in blob if r.get("blob_match") is True]
    sf = [r for r in blob if r.get("error")]
    et = [r for r in blob if r.get("blob_match") is False]
    lok = [r for r in ok if r.get("line_check") == "OK"]
    lna = [r for r in ok if r.get("line_check") == "n/a"]
    tf = sorted([[r["commit"], r["path"]] for r in sf + et])
    bytes_v = sum(r.get("bytes", 0) for r in ok)
    gate("12.blob.sample.counts",
         n == pin["blob_fetches"] and len(ok) == pin["blob_ok"]
         and len(sf) == pin["blob_schema_fail"] and len(et) == pin["blob_empty_text"]
         and len(lok) == pin["blob_line_ok"] and len(lna) == pin["blob_line_na"]
         and bytes_v == pin["blob_bytes_verified"],
         f"fetches={n} ok={len(ok)} lineOK={len(lok)}")
    gate("13.blob.transport.fail.exact", tf == sorted(pin["blob_transport_fail"]), f"n={len(tf)}")
    L.append(f"SUMMARY failures={len(fails)}")
    return L, fails


def main():
    data, blob = load()
    L, fails = check(data, blob, PIN)
    print("# closeout window structural audit 12 (172nd host kit, nominal)")
    print("# window (337bffb8, c05e2e41] -- 265 commits, audit-only, 11x11 UNKNOWN")
    for l in L:
        print(l)

    # ---- tamper controls (in-memory copies; published files never touched) ----
    def ctrl(name, fn, expect):
        d2 = json.loads(json.dumps(data))
        b2 = [json.loads(json.dumps(r)) for r in blob]
        p2 = json.loads(json.dumps(PIN))
        fn(d2, b2, p2)
        _, f2 = check(d2, b2, p2)
        exact = sorted(f2) == sorted(expect)
        print(("CTRL-PASS " if exact else "CTRL-FAIL ") + name +
              f" fired={sorted(f2)}")

    def t1(d, b, p):
        d["commits"][10]["files"][0][2] = (d["commits"][10]["files"][0][2] or 0) + 1
    ctrl("T1.tamper.one.additions", t1, ["3.addsSum==stats.additions"])

    def t2(d, b, p):
        d["commits"][5]["date"], d["commits"][6]["date"] = d["commits"][6]["date"], d["commits"][5]["date"]
    ctrl("T2.swap.two.dates", t2, ["8.timestamps.no.reversal"])

    def t3(d, b, p):
        del d["commits"][100]
    ctrl("T3.delete.one.commit", t3, ["1.data.parses.265.unique", "3.addsSum==stats.additions",
                                      "4.delsSum==stats.deletions", "5.window.totals", "6.status.counts"])

    def t4(d, b, p):
        p["total_additions"] += 1
    ctrl("T4.tamper.pin.total", t4, ["5.window.totals"])

    def t5(d, b, p):
        for r in b:
            if r.get("blob_match") is True:
                r["blob_match"] = False
                break
    ctrl("T5.flip.one.blob.match", t5, ["12.blob.sample.counts", "13.blob.transport.fail.exact"])

    # T6: no-op restore must leave the verdict unchanged
    d6 = json.loads(json.dumps(data))
    _, f6 = check(d6, [json.loads(json.dumps(r)) for r in blob], json.loads(json.dumps(PIN)))
    print(("CTRL-PASS " if f6 == fails else "CTRL-FAIL ") + "T6.noop.restore" +
          f" failures={len(f6)}")

    rc = 1 if fails else 0
    print(f"RC={rc}")
    sys.exit(rc)


if __name__ == "__main__":
    main()
