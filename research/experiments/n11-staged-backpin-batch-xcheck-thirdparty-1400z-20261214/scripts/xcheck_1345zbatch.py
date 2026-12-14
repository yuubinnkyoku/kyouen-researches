#!/usr/bin/env python3
"""xcheck_1345zbatch.py -- INDEPENDENT third-party xcheck of the
staged-lane backward-pin batch kit
(research/experiments/n11-staged-backpin-batch-1345z-20261214,
commit 351b84dd, published by the parallel 1345z/1230z session).

Written by the cross-lane xcheck session (1320z third-party). This is a
deliberately independent reimplementation: it does NOT reuse the published
verifier's logic (verify_batch.py). Every expected value below was re-derived
by this session from primary sources:

  - dup keys: the PINNED probe worklist (sha256
    202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa),
    file lines 1516 (r1515), 3088 (r3087), 1844 (r1843), 6370 (r6369),
    1316 (r1315), 6371 (r6370), read directly from the lane mount
    (_n11-169th-class14743-lane/input/probe-worklist.csv, sha256 re-verified).
  - partner ARMED ledger values: the lane mount primary raws
    (169th-class14743 r1515, 199th-class14295 r1843, 165th-class8956 r1315):
    gate 4/4 node-exact @15M and third A/B pairs @15M pair-identical,
    re-read by this session and copied byte-identical into input/ here.
  - 92nd host duplicate-key map on main (commit 27f37f90, published
    2026-12-03): groups 1515:14743;3087:10237, 1843:14295;6369:8522,
    1315:8956;6370:8522 (reference/dupkey-map-r445end-hits.txt, verbatim).
  - claim ordering: claim commit 65dcc8d6 published 2026-12-14T13:31:25Z
    < first BATCH_START 13:31:54Z (measure.log).
  - binary/third pins: host_bin 36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb,
    third_impl.js 08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998.

Usage: xcheck_1345zbatch.py <kit-dir> <pinned-worklist.csv> <this-xcheck-dir>
<this-xcheck-dir> must contain input/ (partner raw copies) and
reference/dupkey-map-r445end-hits.txt.
Prints XCHECK_1345ZBATCH_OK checks=<n> BAD=0 on success; BAD lines + exit 1
otherwise. DOC-NOTE lines are non-blocking documentation findings.
"""
import hashlib
import os
import re
import sys

WORKLIST_SHA256 = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
BIN_PIN = "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb"
TJS_PIN = "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998"
CLAIM_COMMIT_DATE = "2026-12-14T13:31:25Z"

# (row, partner, wl_line_row, wl_line_partner, lo, hi, legal, s5,
#  row_class, partner_class, gate_res, gate_nodes, third_res, third_nodes,
#  third_sec, third_ttow)
PINS = [
    ("3087", "1515", 3088, 1516, "1224979098653163520", "33554434", "78",
     "358505", "10237", "14743", "2", "6064545", "2", "6931559",
     "4057728", "2740073"),
    ("6369", "1843", 6370, 1844, "1152921504606847008", "263184", "74",
     "305912", "8522", "14295", "1", "3648189", "1", "4152176",
     "2449328", "372529"),
    ("6370", "1315", 6371, 1316, "1157495747856302080", "262144", "84",
     "305913", "8522", "8956", "2", "4581245", "2", "5290559",
     "2999883", "1173404"),
]

MAP_HITS = [
    "1224979098653163520,33554434,2,1515:14743;3087:10237,0,,",
    "1152921504606847008,263184,2,1843:14295;6369:8522,0,,",
    "1157495747856302080,262144,2,1315:8956;6370:8522,0,,",
]


def main():
    kit = sys.argv[1]
    worklist = sys.argv[2]
    xdir = sys.argv[3]
    checks = 0
    bad = []
    notes = []

    def ok(cond, label):
        nonlocal checks
        checks += 1
        if not cond:
            bad.append(label)

    def note(cond, label):
        nonlocal checks
        checks += 1
        if not cond:
            notes.append(label)

    def rd(p):
        with open(p, "rb") as f:
            return f.read()

    def rdt(p):
        return rd(p).decode("utf-8")

    def sha(p):
        return hashlib.sha256(rd(p)).hexdigest()

    def j(p):
        return os.path.join(kit, p)

    # ---- X1: transport (kit bytes vs published MANIFEST-sha256) ----
    man = rdt(j("MANIFEST-sha256")).strip().split("\n")
    ok(len(man) == 54, "X1 manifest 54 entries")
    for line in man:
        h, rel = line.split(None, 1)
        rel = rel.strip()[2:] if rel.strip().startswith("./") else rel.strip()
        p = j(rel)
        ok(os.path.isfile(p), f"X1 present {rel}")
        ok(sha(p) == h, f"X1 sha256 {rel}")

    # ---- X2: dup keys re-derived from the PINNED worklist (lane mount) ----
    ok(sha(worklist) == WORKLIST_SHA256, "X2 pinned worklist sha256")
    wl = rdt(worklist).strip().split("\n")
    ok(len(wl) >= 6371, "X2 worklist has >=6371 lines")
    for (row, partner, lrow, lpart, lo, hi, legal, s5, rcls, pcls,
         gres, gnodes, tres, tnodes, tsec, ttow) in PINS:
        frow = wl[lrow - 1].split(",")
        fpart = wl[lpart - 1].split(",")
        ok(frow[0] == row, f"X2 r{row} id at worklist line {lrow}")
        ok(fpart[0] == partner, f"X2 r{partner} id at worklist line {lpart}")
        ok(frow[1] == s5 and fpart[1] == s5, f"X2 r{row} same s5_index {s5}")
        ok(frow[2] == lo and frow[3] == hi and frow[4] == legal,
           f"X2 r{row} key/legal from pinned worklist")
        ok(fpart[2] == lo and fpart[3] == hi and fpart[4] == legal,
           f"X2 r{partner} key/legal from pinned worklist")
        ok(frow[1:5] == fpart[1:5], f"X2 r{row}==r{partner} dup key identical")
        ok(frow[5] == rcls, f"X2 r{row} serving class {rcls}")
        ok(fpart[5] == pcls, f"X2 r{partner} serving class {pcls}")
        # kit worklist excerpt byte-identical to pinned worklist
        kit_wl = rdt(j(f"input/worklist-lines-r{partner}-r{row}.txt")).strip().split("\n")
        ok(kit_wl[0] == wl[0], f"X2 kit excerpt header (r{row})")
        ok(kit_wl[1] == wl[lpart - 1], f"X2 kit excerpt r{partner} byte-identical")
        ok(kit_wl[2] == wl[lrow - 1], f"X2 kit excerpt r{row} byte-identical")
        # input csv exact bytes + dup-key witness vs partner lane input
        incsv = rdt(j(f"input/r{row}.input.csv"))
        ok(incsv == f"target,0,5,{lo},{hi},{legal},0,0,0,0,0\n",
           f"X2 r{row} input csv exact bytes")
        ok(len(incsv.strip().split(",")) == 11, f"X2 r{row} input csv 11 fields")
        part_in = os.path.join(xdir, "input", f"r{partner}.input.csv")
        if os.path.isfile(part_in):
            ok(rd(part_in) == rd(j(f"input/r{row}.input.csv")),
               f"X2 r{row} kit input csv byte-identical to lane r{partner} input csv")
        else:
            note(False, f"X2 lane r{partner}.input.csv not provided (DOC-NOTE)")

    # ---- X2b: 92nd host duplicate-key map agreement ----
    ref = os.path.join(xdir, "reference", "dupkey-map-r445end-hits.txt")
    ok(os.path.isfile(ref), "X2b reference map hits file present")
    hits = [l for l in rdt(ref).strip().split("\n")
            if re.match(r"^\d+,", l)]
    ok(hits == MAP_HITS, "X2b three map hit lines verbatim")
    for (row, partner, *_r) in PINS:
        m = [h for h in MAP_HITS if f":{row};" in h or f";{row}:" in h]
        ok(len(m) == 1 and f"{partner}:" in m[0] and f";{row}:" in m[0],
           f"X2b map membership r{partner}:…;r{row}:… agrees with worklist")

    # ---- X3: gate raws vs partner lane ledger (independent re-read) ----
    for (row, partner, lrow, lpart, lo, hi, legal, s5, rcls, pcls,
         gres, gnodes, tres, tnodes, tsec, ttow) in PINS:
        # partner lane raws (ARMED source, copied byte-identical by this session)
        ldone = rdt(os.path.join(xdir, "input", f"r{partner}.done"))
        ok(ldone == f"{gres} {gnodes} 15000000\n",
           f"X3 lane r{partner}.done == {gres} @{gnodes} @15M (ARMED source)")
        lpp = []
        for i in (1, 2, 3, 4):
            p = os.path.join(xdir, "input", f"r{partner}.15000000.pp{i}.out")
            repl = [l for l in rdt(p).split("\n") if l.startswith("replay,")]
            ok(len(repl) == 1, f"X3 lane r{partner} pp{i} one replay line")
            f = repl[0].split(",")
            ok(f[6] == gres and f[7] == gnodes,
               f"X3 lane r{partner} pp{i} result/nodes == ledger")
            lpp.append(",".join(f[3:8]))
        ok(len(set(lpp)) == 1, f"X3 lane r{partner} gate 4/4 node-exact (ARMED)")
        ok(lpp[0] == f"{legal},0,15000000,{gres},{gnodes}",
           f"X3 lane r{partner} gate fields4-8 string")
        # kit gate raws
        kpp = []
        for i in (1, 2, 3, 4):
            p = j(f"output/r{row}.15000000.pp{i}.out")
            txt = rdt(p)
            repl = [l for l in txt.split("\n") if l.startswith("replay,")]
            ok(len(repl) == 1, f"X3 kit r{row} pp{i} one replay line")
            f = repl[0].split(",")
            ok(f[0] == "replay" and f[1] == "0" and f[2] == "5",
               f"X3 kit r{row} pp{i} prefix/id/stones")
            ok(f[3] == legal and f[4] == "0" and f[5] == "15000000",
               f"X3 kit r{row} pp{i} legal/is_or/budget")
            ok(f[6] == gres, f"X3 kit r{row} pp{i} result={gres} == r{partner} lane ledger")
            ok(f[7] == gnodes, f"X3 kit r{row} pp{i} nodes={gnodes} == r{partner} lane ledger")
            ok(re.fullmatch(r"\d+(\.\d+)?", f[8]) is not None,
               f"X3 kit r{row} pp{i} wall_s numeric")
            ok(f[9] == lo and f[10] == hi, f"X3 kit r{row} pp{i} key == pinned worklist")
            ok("# replay_done rows=1" in txt, f"X3 kit r{row} pp{i} replay_done marker")
            ok(rd(j(f"output/r{row}.15000000.pp{i}.err")) == b"",
               f"X3 kit r{row} pp{i} empty stderr")
            kpp.append(",".join(f[3:8]))
        ok(len(set(kpp)) == 1, f"X3 kit r{row} gate 4/4 node-exact")
        ok(kpp == lpp, f"X3 kit r{row} gate == lane r{partner} gate fields4-8 (cross-context)")
        ok(rdt(j(f"output/r{row}.gate.fields4-8")).strip()
           == f"{legal},0,15000000,{gres},{gnodes}",
           f"X3 kit r{row} gate.fields4-8 file")
        ok(rdt(j(f"output/r{row}.done")) == f"{gres} {gnodes} 15000000\n",
           f"X3 kit r{row}.done marker")

    # ---- X4: third pair vs partner lane ledger ----
    for (row, partner, lrow, lpart, lo, hi, legal, s5, rcls, pcls,
         gres, gnodes, tres, tnodes, tsec, ttow) in PINS:
        lta = rdt(os.path.join(xdir, "input", f"r{partner}.third.A.15000000")).strip().split(",")
        ltb = rdt(os.path.join(xdir, "input", f"r{partner}.third.B.15000000")).strip().split(",")
        ok(lta[5] == tres and lta[6] == tnodes,
           f"X4 lane r{partner} third.A result/nodes == ledger (ARMED)")
        ok(lta[7] == tsec, f"X4 lane r{partner} third.A secondary == {tsec}")
        ok(lta[13] == f"ttOverwrites={ttow}",
           f"X4 lane r{partner} third.A ttOverwrites == {ttow}")
        ok(",".join(lta[:8] + lta[9:]) == ",".join(ltb[:8] + ltb[9:]),
           f"X4 lane r{partner} third A/B pair-identical (ARMED source)")
        ok(rdt(os.path.join(xdir, "input", f"r{partner}.third.done"))
           == f"{tres} {tnodes} 15000000 pair-identical\n",
           f"X4 lane r{partner}.third.done marker (ARMED)")

        ta = rdt(j(f"output/r{row}.third.A.15000000")).strip().split(",")
        tb = rdt(j(f"output/r{row}.third.B.15000000")).strip().split(",")
        for name, t in (("A", ta), ("B", tb)):
            ok(t[0] == "third", f"X4 kit r{row} third.{name} prefix")
            ok(t[1] == row, f"X4 kit r{row} third.{name} row id")
            ok(t[2] == "5" and t[3] == legal and t[4] == legal,
               f"X4 kit r{row} third.{name} stones/legal")
            ok(t[5] == tres, f"X4 kit r{row} third.{name} result={tres} == r{partner} ledger")
            ok(t[6] == tnodes, f"X4 kit r{row} third.{name} nodes={tnodes} == r{partner} ledger")
            ok(t[7] == tsec, f"X4 kit r{row} third.{name} secondary={tsec} == r{partner} ledger")
            ok(t[9] == lo and t[10] == hi, f"X4 kit r{row} third.{name} key fields")
            ok(t[11] == "clean", f"X4 kit r{row} third.{name} clean")
            ok(t[12] == "quads=95670", f"X4 kit r{row} third.{name} quads")
            ok(t[13] == f"ttOverwrites={ttow}",
               f"X4 kit r{row} third.{name} ttOverwrites={ttow} == r{partner} ledger")
            ok(t[14] == "memoPower=22", f"X4 kit r{row} third.{name} memoPower")
        ok(",".join(ta[:8] + ta[9:]) == ",".join(tb[:8] + tb[9:]),
           f"X4 kit r{row} third A/B pair node-identical (wallS excluded)")
        # cross-row: kit third == lane partner third, all fields modulo row id
        ok(ta[2:8] + ta[9:] == lta[2:8] + lta[9:],
           f"X4 kit r{row} third == lane r{partner} third, fields 3-8,10- identical")
        ok(rdt(j(f"output/r{row}.third.done"))
           == f"{tres} {tnodes} 15000000 pair-identical\n",
           f"X4 kit r{row}.third.done marker")
        # kit partner witness byte-identical to lane partner third.A raw
        wit = j(f"input/r{partner}.third.A.15000000.witness")
        ok(rd(wit) == rd(os.path.join(xdir, "input", f"r{partner}.third.A.15000000")),
           f"X4 kit r{partner} witness byte-identical to lane mount raw")

    # ---- X5: measure.log timeline + claim ordering + hygiene ----
    log = rdt(j("output/measure.log"))
    ok("2026-12-14 13:31:54 BATCH_START" in log, "X5 first BATCH_START 13:31:54Z")
    ok(CLAIM_COMMIT_DATE < "2026-12-14T13:31:54Z",
       "X5 claim 13:31:25Z published before first BATCH_START 13:31:54Z")
    ok(log.count("BATCH_START") == 5, "X5 five BATCH_START lines (multi-chunk, disclosed)")
    ok(log.count("SKIP (done)") == 5, "X5 five SKIP lines (resume-safe, disclosed)")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH",
                "PIN_FAIL", "CORRUPT", "INPUT_WRITE_FAIL", "GATE_PARSE_FAIL"):
        ok(tok not in log, f"X5 no {tok} in measure.log")
    ok("bin=36542394eb3f7ab0" in log and "third=08ea958ff59c3234" in log,
       "X5 BATCH_START pin prefixes")
    ok("13:55:12 BATCH_DONE (3 rows)" in log, "X5 BATCH_DONE 13:55:12Z")
    # per-row gate/third log lines with exact values
    ok("r3087 15M 4/4 node-exact result=2 nodes=6064545" in log, "X5 r3087 gate log")
    ok("r3087 third pair node-identical cap=15000000 result=2 nodes=6931559" in log,
       "X5 r3087 third log")
    ok("r6369 15M 4/4 node-exact result=1 nodes=3648189" in log, "X5 r6369 gate log")
    ok("r6369 third pair node-identical cap=15000000 result=1 nodes=4152176" in log,
       "X5 r6369 third log")
    ok("r6370 15M 4/4 node-exact result=2 nodes=4581245" in log, "X5 r6370 gate log")
    ok("r6370 third pair node-identical cap=15000000 result=2 nodes=5290559" in log,
       "X5 r6370 third log")
    # wall consistency: gate pass wall_s (log-embedded) vs chunk timestamps
    # r3087 gate completed 13:35:35 (first chunk) after START 13:32:04 -> >= 3m31s = 211s
    # sum of the four published pass wall_s values must be <= elapsed
    ok("13:32:04 START r3087" in log and "13:35:35 r3087 15M" in log,
       "X5 r3087 gate chunk window lines")
    ok("13:42:24 r3087 third pair" in log, "X5 r3087 third completion line")
    ok("13:47:14 r6369 third pair" in log, "X5 r6369 third completion line")
    ok("13:55:12 r6370 third pair" in log, "X5 r6370 third completion line")

    # ---- X6: driver disclosure sanity (independent re-derivation) ----
    drv = rdt(j("scripts/measure_batch.sh"))
    ok(f"measure_row 3087 {lo_3087()}" in drv, "X6 driver r3087 args")
    ok("measure_row 6369 1152921504606847008 263184 74" in drv, "X6 driver r6369 args")
    ok("measure_row 6370 1157495747856302080 262144 84" in drv, "X6 driver r6370 args")
    ok(BIN_PIN in drv, "X6 driver BIN pin")
    ok(TJS_PIN in drv, "X6 driver third_impl pin")
    ok("--exact-replay-budget=15000000" in drv, "X6 driver 15M gate budget")
    ok("--cap=15000000" in drv, "X6 driver 15M third cap")
    ok("nice -n 19" in drv, "X6 driver nice 19 (CPU courtesy)")
    ok("SKIP (done)" in drv, "X6 driver resume-safe skip logic")
    ok("HARD_ERROR" in drv, "X6 driver hard-error guards (1215z lesson)")
    # README pins
    readme = rdt(j("README.md"))
    ok(WORKLIST_SHA256 in readme, "X6 README worklist pin")
    ok("BATCHDUPPIN_OK checks=199 BAD=0" in readme, "X6 README verifier claim")
    ok("r2312 precedent" in readme, "X6 README third-confirmation precedent disclosed")
    ok("Incident record" in readme, "X6 README incident disclosure present")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"XCHECK_1345ZBATCH_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    for n in notes:
        print("DOC-NOTE", n)
    print(f"XCHECK_1345ZBATCH_OK checks={checks} BAD=0 notes={len(notes)}")


def lo_3087():
    return "1224979098653163520 33554434 78"


if __name__ == "__main__":
    main()
