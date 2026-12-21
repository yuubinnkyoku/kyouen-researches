#!/usr/bin/env python3
"""verify_esc4725_harvest.py <kit-dir> <pinned-worklist.csv> -- self-contained
verification of the esc4725 battery harvest kit (1340z reclaim harvest).

Rows r2348-r2354 of the class-4725 residue, mode=full @60M esc battery
(bank _n11-4725-4137-residue-esc-0845z-20261214-bank/esc4725/, started by
the 0845z session ~09:48Z, r2350 resumed and completed by the 1221z
session 12:34:16Z, harvested by the 1320z session under the 1340z
orphan-reclaim claim 876f21f9).

Re-derives every claim from the kit's own raws plus the pinned probe
worklist (sha256
202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa):
per-row key/legal re-derivation (worklist lines 2349-2355), esc.log
START-line agreement, gate 4/4 node-exactness on replay fields 4-8 at
60M, third A/B pair node-identity (fields 1-8,10-, wallS excluded),
esc.done / esc.gate marker agreement with the raws, gate-vs-third
verdict agreement (WIN/LOSS conflict 0), log hygiene (no INDET
smoothing), and battery-level accounting (7/7 ESC_DONE).

Expected ledger (machine-read from the bank by the claiming session,
published in the 1340z claim):
  r2348  key 1729945206880731136:0 legal 101  gate 1 @34048432  third 1 @40628988
  r2349  key 1729945206880501760:0 legal  95  gate 1 @17645335  third 1 @21298718
  r2350  key 1729945206880600064:0 legal 101  gate 1 @45536595  third 1 @53482469
  r2351  key 1729945206880534528:0 legal  89  gate 2 @2905006    third 2 @3279600
  r2352  key 1729945211175436288:0 legal 94  gate 1 @11205156  third 1 @13118150
  r2353  key 1729945209027952640:0 legal  95  gate 1 @13439694  third 1 @15791476
  r2354  key 1729945206947577856:0 legal  86  gate 2 @2682463    third 2 @3019966

Prints ESC4725HARVEST_OK checks=<n> BAD=0 on success; BAD lines + exit 1
otherwise.
"""
import hashlib
import os
import re
import sys

WORKLIST_SHA256 = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
BIN_PIN16 = "36542394eb3f7ab0"
ROWS = ["2348", "2349", "2350", "2351", "2352", "2353", "2354"]
# expected: row -> (lo, legal, gate_result, gate_nodes, third_result, third_nodes)
EXP = {
    "2348": ("1729945206880731136", "101", "1", "34048432", "1", "40628988"),
    "2349": ("1729945206880501760", "95", "1", "17645335", "1", "21298718"),
    "2350": ("1729945206880600064", "101", "1", "45536595", "1", "53482469"),
    "2351": ("1729945206880534528", "89", "2", "2905006", "2", "3279600"),
    "2352": ("1729945211175436288", "94", "1", "11205156", "1", "13118150"),
    "2353": ("1729945209027952640", "95", "1", "13439694", "1", "15791476"),
    "2354": ("1729945206947577856", "86", "2", "2682463", "2", "3019966"),
}


def main():
    kit = sys.argv[1]
    worklist = sys.argv[2]
    checks = 0
    bad = []

    def ok(cond, label):
        nonlocal checks
        checks += 1
        if not cond:
            bad.append(label)

    def rd(p):
        with open(p, "rb") as f:
            return f.read()

    def rdt(p):
        return rd(p).decode("utf-8", errors="replace")

    def sha(p):
        return hashlib.sha256(rd(p)).hexdigest()

    raws = os.path.join(kit, "raws")

    # ---- S0: presence ----
    for row in ROWS:
        d = os.path.join(raws, "r" + row)
        for f in ["esc.log", f"r{row}.60000000.pp1.out", f"r{row}.60000000.pp2.out",
                  f"r{row}.60000000.pp3.out", f"r{row}.60000000.pp4.out",
                  f"r{row}.60000000.pp1.err", f"r{row}.60000000.pp2.err",
                  f"r{row}.60000000.pp3.err", f"r{row}.60000000.pp4.err",
                  f"r{row}.third.A.60000000", f"r{row}.third.B.60000000",
                  f"r{row}.esc.done", f"r{row}.esc.gate"]:
            ok(os.path.isfile(os.path.join(d, f)), f"S0 missing r{row}/{f}")

    # ---- S1: worklist re-derivation (pinned worklist lines 2349-2355) ----
    ok(sha(worklist) == WORKLIST_SHA256, "S1 pinned worklist sha256")
    wl = rdt(worklist).strip().split("\n")
    for i, row in enumerate(ROWS):
        line = wl[2348 + i]  # r2348 is data row 2348 => file line 2349
        f = line.split(",")
        ok(f[0] == row, f"S1 r{row} row id at file line {2349 + i}")
        ok(f[3] == "0", f"S1 r{row} hi=0")
        ok(f[5] == "4725", f"S1 r{row} serving class 4725")
        lo, legal, gr, gn, tr, tn = EXP[row]
        ok(f[2] == lo, f"S1 r{row} key lo == pinned worklist")
        ok(f[4] == legal, f"S1 r{row} legal == pinned worklist")

    # ---- S2/S3/S4/S5: per-row verification ----
    done_count = 0
    for row in ROWS:
        d = os.path.join(raws, "r" + row)
        lo, legal, gr, gn, tr, tn = EXP[row]
        log = rdt(os.path.join(d, "esc.log"))

        # S2: esc.log START lines agree with the pinned worklist key/legal
        starts = re.findall(r"R" + row + r"ESC_START mode=full bin=(\w{16}) key=(\d+):(\d+) legal=(\d+)", log)
        ok(len(starts) >= 1, f"S2 r{row} esc.log has START lines")
        for s in starts:
            ok(s[0] == BIN_PIN16, f"S2 r{row} START bin pin prefix")
            ok(s[1] == lo and s[2] == "0" and s[3] == legal,
               f"S2 r{row} START key/legal == pinned worklist")
        # log hygiene: DONE line, pair line, gate line; no INDET/bogus markers
        ok(f"R{row}ESC_DONE result={gr} agrees with gate {gr}" in log,
           f"S2 r{row} DONE line with verdict {gr} agreeing with gate")
        ok(f"R{row}ESC third@60000000 pair node-identical result={tr}" in log,
           f"S2 r{row} third pair line result={tr}")
        ok(f"R{row}ESC gate result={gr} nodes={gn}" in log,
           f"S2 r{row} gate line result={gr} nodes={gn}")
        for tok in ("INDET", "bogus", "HARD_ERROR", "FINDING", "CORRUPT", "PIN_FAIL"):
            ok(tok not in log, f"S2 r{row} no {tok} in esc.log")
        done_count += 1

        # S3: gate 4/4 node-exact on replay fields 4-8 at 60M
        sigs = []
        for i in (1, 2, 3, 4):
            p = os.path.join(d, f"r{row}.60000000.pp{i}.out")
            txt = rdt(p)
            repl = [l for l in txt.split("\n") if l.startswith("replay,")]
            ok(len(repl) == 1, f"S3 r{row} pp{i} exactly one replay line")
            f = repl[0].split(",")
            ok(f[0] == "replay" and f[1] == "0" and f[2] == "5", f"S3 r{row} pp{i} prefix/id/stones")
            ok(f[3] == legal, f"S3 r{row} pp{i} legal={legal} == worklist")
            ok(f[4] == "0", f"S3 r{row} pp{i} is_or=0")
            ok(f[5] == "60000000", f"S3 r{row} pp{i} budget=60M")
            ok(f[6] == gr, f"S3 r{row} pp{i} result={gr} == expected gate verdict")
            ok(f[7] == gn, f"S3 r{row} pp{i} nodes={gn} == expected gate nodes")
            ok(re.fullmatch(r"\d+(\.\d+)?", f[8]) is not None, f"S3 r{row} pp{i} wall_s numeric")
            ok(f[9] == lo and f[10] == "0", f"S3 r{row} pp{i} key lo/hi == worklist")
            ok("# replay_done rows=1" in txt, f"S3 r{row} pp{i} replay_done rows=1")
            ok(rd(os.path.join(d, f"r{row}.60000000.pp{i}.err")) == b"", f"S3 r{row} pp{i} empty stderr")
            sigs.append(",".join(f[3:8]))
        ok(len(set(sigs)) == 1, f"S3 r{row} gate 4/4 node-exact (fields 4-8 identical)")
        ok(sigs[0] == f"{legal},0,60000000,{gr},{gn}", f"S3 r{row} gate signature string")

        # S4: third A/B pair node-identical, fields vs expected
        ta = rdt(os.path.join(d, f"r{row}.third.A.60000000")).strip().split(",")
        tb = rdt(os.path.join(d, f"r{row}.third.B.60000000")).strip().split(",")
        for name, t in (("A", ta), ("B", tb)):
            ok(t[0] == "third", f"S4 r{row} third.{name} prefix")
            ok(t[1] == row, f"S4 r{row} third.{name} row id")
            ok(t[2] == "5", f"S4 r{row} third.{name} stones=5")
            ok(t[3] == legal and t[4] == legal, f"S4 r{row} third.{name} legal fields")
            ok(t[5] == tr, f"S4 r{row} third.{name} result={tr} == expected third verdict")
            ok(t[6] == tn, f"S4 r{row} third.{name} nodes={tn} == expected third nodes")
            ok(re.fullmatch(r"\d+(\.\d+)?", t[8]) is not None, f"S4 r{row} third.{name} wallS numeric")
            ok(t[9] == lo and t[10] == "0", f"S4 r{row} third.{name} key lo/hi == worklist")
            ok(t[11] == "clean", f"S4 r{row} third.{name} clean marker")
            ok(t[12] == "quads=95670", f"S4 r{row} third.{name} quads field")
            ok(t[14] == "memoPower=22", f"S4 r{row} third.{name} memoPower=22")
        ok(len(ta) == len(tb), f"S4 r{row} third A/B same field count")
        diff = [idx for idx in range(min(len(ta), len(tb))) if ta[idx] != tb[idx]]
        ok(diff == [8], f"S4 r{row} third A/B differ ONLY in wallS; diff fields: {diff}")
        # verdict agreement: gate vs third (WIN/LOSS conflict 0)
        ok(gr == tr, f"S5 r{row} gate verdict {gr} == third verdict {tr} (WIN/LOSS conflict 0)")

        # S5: markers
        esc_done = rdt(os.path.join(d, f"r{row}.esc.done")).strip()
        ok(esc_done == f"{tr} {tn} 60000000 esc (gate {gr}/{gn})",
           f"S5 r{row} esc.done marker exact")
        esc_gate = rdt(os.path.join(d, f"r{row}.esc.gate")).strip()
        ok(esc_gate == f"{gr} {gn} 60000000 esc", f"S5 r{row} esc.gate marker exact")

    # ---- S6: battery accounting ----
    ok(done_count == 7, "S6 7/7 rows processed")
    ok(len(ROWS) == 7, "S6 battery row count 7")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"ESC4725HARVEST_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"ESC4725HARVEST_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
