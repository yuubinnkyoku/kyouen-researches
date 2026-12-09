#!/usr/bin/env python3
"""verify_battery_2100z.py -- self-contained verifier for the r2182+r7695
third-60M battery kit (2100z, 2026-12-09).

Re-parses ONLY the kit's own files (engine, inputs, outputs, log) and
checks them against the values pre-registered in
research/log/2026-12-09-n11-r2182-r7695-third60m-prereg-2035z.md
(commit e02d8502, pushed BEFORE launch):

  V1  engine sha256 == 08ea958ff59c3234... (fleet pin)
  V2  input csv target lines carry the pre-registered lo/hi/legal
  V3  per row: A and B each parse as one `third,...` line, 15 fields
  V4  A == B on fields 1-8,10- (pair node-identity; wallS field 9 and
      nothing else may differ)
  V5  decisive form: field6 == gate verdict (r2182: 2, r7695: 1),
      field7 <= 60000000, field12 == 'clean'
  V6  key echo: fields 10,11 == lo,hi; fields 4,5 == legal
  V7  log: START line pins engine sha; 4 done lines; per-row
      PAIR_VERDICT identical; THIRD60M_ALL_COMPLETE present

Exit 0 iff VERIFY_BAD == 0. No verdict is consumed; rows remain
adoption-pending scratch; WIN/LOSS adjudication is chain-owner only.
11x11 empty board UNKNOWN.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.dirname(HERE)

OK = 0
BAD = 0


def check(cond, label):
    global OK, BAD
    print(("OK  " if cond else "BAD ") + label)
    if cond:
        OK += 1
    else:
        BAD += 1


ROWS = {
    2182: dict(lo="1315086275564273664", hi="8", legal="95", gate_verdict="2",
               gate_nodes="26230967", gate_cap="30000000"),
    7695: dict(lo="1153203254461464576", hi="544", legal="108", gate_verdict="1",
               gate_nodes="25869677", gate_cap="30000000"),
}
ENGINE_SHA = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
CAP = "60000000"


def main():
    eng = open(os.path.join(KIT, "third", "third_impl.js"), "rb").read()
    check(hashlib.sha256(eng).hexdigest() == ENGINE_SHA, "V1.engine_sha256_fleet_pin")

    for row, want in ROWS.items():
        csv = open(os.path.join(KIT, "input", f"r{row}.input.csv")).read().strip()
        fields = csv.split(",")
        check(fields[0] == "target" and fields[3] == want["lo"]
              and fields[4] == want["hi"] and fields[5] == want["legal"],
              f"V2.r{row}_input_csv_target_line")

        recs = {}
        for side in ("A", "B"):
            path = os.path.join(KIT, "output", f"r{row}.third.{side}.{CAP}")
            lines = [l for l in open(path).read().splitlines() if l.strip()]
            check(len(lines) == 1 and lines[0].startswith("third,"),
                  f"V3.r{row}_{side}_single_third_line")
            f = lines[0].split(",")
            check(len(f) == 15, f"V3.r{row}_{side}_15_fields")
            recs[side] = f
        a, b = recs["A"], recs["B"]
        check(a[0:8] == b[0:8] and a[9:] == b[9:],
              f"V4.r{row}_pair_identical_fields_1-8,10-")
        check(a[5] == want["gate_verdict"],
              f"V5.r{row}_field6==gate_verdict ({a[5]})")
        check(int(a[6]) <= int(CAP), f"V5.r{row}_nodes_within_cap ({a[6]})")
        check(a[11] == "clean", f"V5.r{row}_clean_termination")
        check(a[9] == want["lo"] and a[10] == want["hi"],
              f"V6.r{row}_key_echo_lo_hi")
        check(a[3] == want["legal"] and a[4] == want["legal"],
              f"V6.r{row}_legal_echo")

    log = open(os.path.join(KIT, "output", "third60m.log")).read()
    check("THIRD60M_START" in log and ENGINE_SHA[:16] in log,
          "V7.log_start_engine_pin")
    check(log.count(" done: third,") == 4, "V7.log_four_done_lines")
    check(log.count("PAIR_VERDICT identical") == 2,
          "V7.log_two_pair_identical_verdicts")
    check("THIRD60M_ALL_COMPLETE" in log, "V7.log_all_complete")

    print(f"== TOTAL VERIFY_OK={OK} VERIFY_BAD={BAD}")
    if BAD:
        sys.exit(1)


if __name__ == "__main__":
    main()
