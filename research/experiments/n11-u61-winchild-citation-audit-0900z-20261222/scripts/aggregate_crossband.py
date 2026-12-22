#!/usr/bin/env python3
"""aggregate_crossband.py -- deterministic aggregation of the u61 cross-band
dual-key pre-measurement audit (0900z, 2026-12-22).

Inputs (published in this kit):
  input/crossband76.json            -- the 76 cross-band dual keys (machine-
                                       extracted from the published u61
                                       children CSV; new61 class + partner
                                       classes per key)
  input/search-results/*.json   -- raw GitHub code-search path lists per
                                       key (7 batches, 76 keys total), fetched
                                       2026-12-22 ~10:20-10:30Z at HEAD
                                       374bfeeb (pre-8825-battery commits)
  input/verdict-rows-fetched.csv -- exact verdict rows fetched from the
                                       partner kits' costchild-verdict CSVs
                                       (24 rows) plus 3 raws-read entries for
                                       in-flight kits (6475/3717, verdict CSV
                                       pending). Used to (a) confirm exact-
                                       row membership for verdict-CSV content
                                       hits (rules out substring false
                                       positives, e.g. 287045) and (b) attach
                                       the verdict to each measured key.

Output:
  output/crossband-classification.csv -- one row per key:
    kid, new61_classes, partner_classes, legal, classification, evidence
  classification:
    RAW_PUBLISHED      per-key gate/third raw files OR kit concatenated
                        raw files (raw-gate-passes.txt / raw-third.txt)
                        published in a partner kit; verdict row published
                        in that kit's costchild-verdict CSV (or raws
                        directly readable for in-flight kits)
    SESSION_RECORD_ONLY only a session-record CSV row exists (raws lost)
    UNMEASURED          no published measurement evidence

The verdicts and raw rows for the measured keys were fetched and verified
separately (output/verdict-rows-fetched.txt, output/raw-rows-win.txt); this
script classifies the search-path evidence only. Run:
  python3 scripts/aggregate_crossband.py   (from the kit root)
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IN = os.path.join(ROOT, "input")
OUT = os.path.join(ROOT, "output")


def main() -> None:
    with open(os.path.join(IN, "crossband76.json")) as f:
        cross = json.load(f)
    batches = []
    srdir = os.path.join(IN, "search-results")
    for name in sorted(os.listdir(srdir)):
        with open(os.path.join(srdir, name)) as f:
            batches.extend(json.load(f))
    assert len(cross) == 76, f"expected 76 cross-band keys, got {len(cross)}"
    assert len(batches) == 76, f"expected 76 search results, got {len(batches)}"
    bykid = {b["kid"]: b for b in batches}
    assert set(bykid) == {k["kid"] for k in cross}, "kid set mismatch"

    # exact verdict rows fetched from partner kits (rules out substring hits)
    verdict_rows = {}
    with open(os.path.join(IN, "verdict-rows-fetched.csv")) as f:
        for line in f.read().splitlines()[1:]:
            parts = line.split(",", 2)
            if len(parts) == 3:
                verdict_rows[parts[0]] = parts[2]

    rows = []
    n_class = {"RAW_PUBLISHED": 0, "SESSION_RECORD_ONLY": 0, "UNMEASURED": 0}
    for k in cross:
        kid = k["kid"]
        paths = bykid[kid]["meas"]
        fn_gate = [p for p in paths if re.search(r"/gate-" + kid + r"\.txt$", p)]
        fn_third = [p for p in paths if re.search(r"/third-" + kid + r"\.txt$", p)]
        fn_done = [p for p in paths if re.search(r"/done-" + kid + r"\.txt$", p)]
        verdict = [p for p in paths if "costchild-verdict" in p]
        session = [p for p in paths if "battery-record" in p or "pre-reset" in p]
        if fn_gate or fn_third or fn_done:
            cls = "RAW_PUBLISHED"
            ev = ";".join(fn_gate + fn_third + fn_done + verdict)
        elif verdict:
            # content-only hit: require an exact fetched verdict row,
            # otherwise it is a substring false positive (e.g. 287045)
            if kid in verdict_rows:
                cls = "RAW_PUBLISHED"
                ev = ";".join(verdict)
            else:
                cls = "UNMEASURED"
                ev = "verdict-CSV content hit without exact row (substring false positive)"
        elif session:
            cls = "SESSION_RECORD_ONLY"
            ev = ";".join(session)
        else:
            cls = "UNMEASURED"
            ev = ""
        n_class[cls] += 1
        vd = verdict_rows.get(kid, "")
        vd_short = ""
        if vd:
            vf = vd.split(",")
            # standard rows: ...,cap,verdict,nodes,third_verdict,... at fixed
            # offsets after the key; raws-read entries carry "res=N" text
            m = re.search(r"(\d+),(\d+),(?=\d+,)", vd) if len(vf) > 8 else None
            res = None
            if "gate 4/4 res=" in vd:
                res = re.search(r"res=(\d+)", vd).group(1)
            else:
                # find verdict col: 4th field from end pattern cap,verdict,nodes
                for i, f_ in enumerate(vf):
                    if f_ in ("15000000", "30000000") and i + 2 < len(vf) \
                            and vf[i + 1] in ("0", "1", "2"):
                        res = vf[i + 1]
                        break
            vd_short = ("WIN(1)" if res == "1" else
                        "LOSS(2)" if res == "2" else
                        "INDET(0)" if res == "0" else "?")
        rows.append((kid, " ".join(k["new61"]), " ".join(k["partners"]),
                     k["legal"], cls, vd_short, ev))

    os.makedirs(OUT, exist_ok=True)
    out_path = os.path.join(OUT, "crossband-classification.csv")
    with open(out_path, "w", newline="\n") as f:
        f.write("kid,new61_classes,partner_classes,legal,classification,verdict,evidence\n")
        for r in rows:
            f.write(",".join(r) + "\n")
    n_win = sum(1 for r in rows if r[5] == "WIN(1)")
    print(f"rows={len(rows)} " + " ".join(f"{k}={v}" for k, v in n_class.items())
          + f" WIN={n_win}")
    print(f"wrote {out_path}")


if __name__ == "__main__":
    sys.exit(main())
