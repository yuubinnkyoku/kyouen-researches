#!/usr/bin/env python3
"""one-hundred-first host: full verification of the 100th host's
class-16513 battery kit inputs (rows 651-703).

Audit-only, published bytes only. Verifies, for every one of the 53
input files:

  - the input-manifest sha256 matches the fetched file bytes,
  - the CSV format is `target,0,5,lo,hi,legal,...` (identical to the
    97th kit input CSVs),
  - lo/hi/legal match the r528end facts CSV row,
  - the serving class is 16513 and the row is fresh (not in the
    r528-end chain).

Usage: verify-k100-16513-battery-inputs.py <k100-kit-input-dir> <r528end-facts-csv>
"""
import csv
import hashlib
import os
import sys

FAIL = []


def check(cond, msg):
    if not cond:
        FAIL.append(msg)
        print("FAIL:", msg)
    return cond


def main():
    d = sys.argv[1]
    facts_p = sys.argv[2]
    facts = {int(r["probe_order"]): r
             for r in csv.DictReader(open(facts_p))}

    man = {}
    for line in open(os.path.join(d, "input-manifest-651-703.txt")):
        line = line.strip()
        if not line:
            continue
        parts = line.split()
        man[parts[0]] = dict(p.split("=", 1) for p in parts[1:])
    check(len(man) == 53, "manifest entries %d != 53" % len(man))

    ok = 0
    for r in range(651, 704):
        f = "r%d.input.csv" % r
        p = os.path.join(d, f)
        if not check(os.path.exists(p), "row %d missing input file" % r):
            continue
        raw = open(p, "rb").read()
        check(man[f]["sha256"] == hashlib.sha256(raw).hexdigest(),
              "row %d manifest sha256 mismatch" % r)
        fields = raw.decode().strip().split(",")
        check(fields[:3] == ["target", "0", "5"],
              "row %d bad format prefix %s" % (r, ",".join(fields[:3])))
        fa = facts[r]
        check(fields[3] == fa["lo"] and fields[4] == fa["hi"]
              and fields[5] == fa["legal"],
              "row %d key/legal mismatch" % r)
        check(fa["serving_class"] == "16513",
              "row %d serving class %s" % (r, fa["serving_class"]))
        check(fa.get("in_chain_r528end", "0") == "0",
              "row %d already in chain" % r)
        ok += 1
    print("k100 16513 battery inputs: %d/53 rows verified "
          "(manifest sha256 + format + key/legal vs r528end facts + "
          "class 16513 + fresh)" % ok)
    print("FAILURES: %d" % len(FAIL))
    if not FAIL:
        print("K100 16513 BATTERY INPUTS FULL VERIFICATION PASS")
    else:
        sys.exit(1)


main()
