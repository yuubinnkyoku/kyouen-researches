#!/usr/bin/env python3
"""verify_batch.py <kit-dir> -- self-contained verification of the
staged-lane backward-pin batch side measurement (1345z kit, 3 rows).

Re-derives every claim from the kit's own files (no lane mount, no
network), for each of the three dup pins:
  r3087 == r1515 (class 10237 lane; partner class 14743,
      169th-class14743 lane ledger)
  r6369 == r1843 (class 8522 lane; partner class 14295,
      199th-class14295 lane ledger)
  r6370 == r1315 (class 8522 lane; partner class 8956,
      165th-class8956 lane ledger)
Checks per pin: dup-key identity from the pinned worklist lines,
gate 4-pass node-exactness at 15M against the partner ledger, third
A/B pair identity, cross-row third ledger agreement with the
partner witness, done markers, and log hygiene.

Claim log: research/log/2026-12-14-n11-staged-backpin-batch-claim-1345z.md
(commit 65dcc8d6, published before measurement start).

Prints BATCHDUPPIN_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

PINS = [
    # row, partner, wl_file, witness, lo, hi, legal, s5, row_class,
    # partner_class, gate_f48, third_res, third_nodes, third_sec, ttow
    ("3087", "1515", "worklist-lines-r1515-r3087.txt",
     "r1515.third.A.15000000.witness", "1224979098653163520",
     "33554434", "78", "358505", "10237", "14743",
     "78,0,15000000,2,6064545", "2", "6931559", "4057728", "2740073"),
    ("6369", "1843", "worklist-lines-r1843-r6369.txt",
     "r1843.third.A.15000000.witness", "1152921504606847008",
     "263184", "74", "305912", "8522", "14295",
     "74,0,15000000,1,3648189", "1", "4152176", "2449328", "372529"),
    ("6370", "1315", "worklist-lines-r1315-r6370.txt",
     "r1315.third.A.15000000.witness", "1157495747856302080",
     "262144", "84", "305913", "8522", "8956",
     "84,0,15000000,2,4581245", "2", "5290559", "2999883", "1173404"),
]

def main():
    kit = sys.argv[1]
    checks = 0
    bad = []

    def ok(cond, label):
        nonlocal checks
        checks += 1
        if not cond:
            bad.append(label)

    def rd(p):
        with open(os.path.join(kit, p), "rb") as f:
            return f.read()

    def rdt(p):
        return rd(p).decode("utf-8")

    # ---- S0: presence ----
    files = ["output/measure.log", "scripts/measure_batch.sh",
             "scripts/verify_batch.py", "README.md", "MANIFEST-sha256"]
    for (row, partner, wlf, wit, *_rest) in PINS:
        files.append(f"input/r{row}.input.csv")
        files.append(f"input/{wlf}")
        files.append(f"input/{wit}")
        files.append(f"output/r{row}.done")
        files.append(f"output/r{row}.third.done")
        files.append(f"output/r{row}.gate.fields4-8")
        files.append(f"output/r{row}.third.A.15000000")
        files.append(f"output/r{row}.third.B.15000000")
        for i in (1, 2, 3, 4):
            files.append(f"output/r{row}.15000000.pp{i}.out")
            files.append(f"output/r{row}.15000000.pp{i}.err")
    for p in files:
        ok(os.path.isfile(os.path.join(kit, p)), f"S0 missing {p}")

    for (row, partner, wlf, wit, lo, hi, legal, s5, rcls, pcls,
         gate_f48, tres, tnodes, tsec, ttow) in PINS:
        # ---- S1: dup-key identity from the pinned worklist lines ----
        wl = rdt(f"input/{wlf}").strip().split("\n")
        ok(len(wl) == 3 and wl[0].startswith("probe_order,"),
           f"S1 {row} worklist header")
        rows = {}
        for line in wl[1:]:
            f = line.strip().split(",")
            rows[f[0]] = f
        ok(set(rows) == {partner, row}, f"S1 {row} worklist rows {{{partner},{row}}}")
        rp, rr = rows[partner], rows[row]
        ok(rp[2] == lo and rp[3] == hi and rp[4] == legal, f"S1 {partner} key/legal")
        ok(rr[2] == lo and rr[3] == hi and rr[4] == legal, f"S1 {row} key/legal")
        ok(rp[2:5] == rr[2:5], f"S1 {row} dup key lo/hi/legal identical")
        ok(rp[1] == rr[1], f"S1 {row} same s5_index ({s5})")
        ok(rp[5] == pcls and rr[5] == rcls, f"S1 {row} serving classes {pcls}/{rcls}")
        incsv = rdt(f"input/r{row}.input.csv")
        ok(incsv == f"target,0,5,{lo},{hi},{legal},0,0,0,0,0\n",
           f"S1 {row} input csv bytes")

        # ---- S2: gate raws ----
        def gate_fields(path):
            txt = rdt(path)
            lines = [l for l in txt.split("\n") if l.startswith("replay,")]
            if len(lines) != 1:
                return None, None
            f = lines[0].split(",")
            return ",".join(f[3:8]), f

        g = []
        for i in (1, 2, 3, 4):
            p = f"output/r{row}.15000000.pp{i}.out"
            f48, f = gate_fields(p)
            ok(f48 == gate_f48, f"S2 {row} pp{i} fields4-8 == {partner} ledger")
            ok(f is not None and f[9] == lo and f[10] == hi,
               f"S2 {row} pp{i} key in replay line")
            ok("# replay_done" in rdt(p), f"S2 {row} pp{i} replay_done marker")
            ok(rd(f"output/r{row}.15000000.pp{i}.err") == b"",
               f"S2 {row} pp{i} empty stderr")
            g.append(f48)
        ok(len(set(g)) == 1, f"S2 {row} gate 4/4 node-exact")

        # ---- S3: partner ledger agreement ----
        ok(set(g) == {gate_f48},
           f"S3 {row} gate node-exact agreement with {partner} ledger (dup pin)")

        # ---- S4: third pair ----
        def third_fields(path):
            return rdt(path).strip().split(",")

        ta = third_fields(f"output/r{row}.third.A.15000000")
        tb = third_fields(f"output/r{row}.third.B.15000000")
        ok(len(ta) >= 15 and ta[0] == "third", f"S4 {row} third.A shape")
        ok(ta[1] == row and tb[1] == row, f"S4 {row} row id")
        ok(ta[2] == "5" and ta[3] == legal and ta[4] == legal,
           f"S4 {row} stones/legal fields")
        ok(ta[5] == tres, f"S4 {row} third result={tres}")
        ok(ta[6] == tnodes, f"S4 {row} third nodes={tnodes} == {partner} ledger")
        ok(ta[7] == tsec, f"S4 {row} third secondary={tsec} == {partner} ledger")
        ok(ta[9] == lo and ta[10] == hi, f"S4 {row} third key fields")
        ok(ta[11] == "clean", f"S4 {row} third clean marker")
        ok(ta[12] == "quads=95670", f"S4 {row} quads field")
        ok(ta[13] == f"ttOverwrites={ttow}" and ta[14] == "memoPower=22",
           f"S4 {row} tt/memo fields == {partner} ledger ttOverwrites")
        ok(",".join(ta[:8] + ta[9:]) == ",".join(tb[:8] + tb[9:]),
           f"S4 {row} third A/B pair node-identical (fields 1-8,10-, wallS excluded)")

        # ---- S4b: cross-row third ledger agreement (partner witness) ----
        w = third_fields(f"input/{wit}")
        ok(w[0] == "third" and w[1] == partner, f"S4b {row} witness row id {partner}")
        ok(w[2:8] + w[9:] == ta[2:8] + ta[9:],
           f"S4b {row} cross-row third ledger: all fields identical modulo row id (wallS excluded)")

        # ---- S5: markers ----
        resn = gate_f48.split(",")[3]
        ok(rdt(f"output/r{row}.done") == f"{resn} {gate_f48.split(',')[4]} 15000000\n",
           f"S5 {row} done marker")
        ok(rdt(f"output/r{row}.third.done") ==
           f"{tres} {tnodes} 15000000 pair-identical\n", f"S5 {row} third.done marker")
        ok(rdt(f"output/r{row}.gate.fields4-8").strip() == gate_f48,
           f"S5 {row} gate fields file")

    # ---- S6: measurement log hygiene ----
    log = rdt("output/measure.log")
    ok(log.count("BATCH_START") >= 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 BATCH_START line with pin prefixes")
    ok("r3087 15M 4/4 node-exact result=2 nodes=6064545" in log, "S6 r3087 gate log line")
    ok("r3087 third pair node-identical cap=15000000 result=2 nodes=6931559" in log,
       "S6 r3087 third log line")
    ok("r6369 15M 4/4 node-exact result=1 nodes=3648189" in log, "S6 r6369 gate log line")
    ok("r6369 third pair node-identical cap=15000000 result=1 nodes=4152176" in log,
       "S6 r6369 third log line")
    ok("r6370 15M 4/4 node-exact result=2 nodes=4581245" in log, "S6 r6370 gate log line")
    ok("r6370 third pair node-identical cap=15000000 result=2 nodes=5290559" in log,
       "S6 r6370 third log line")
    ok("BATCH_DONE (3 rows)" in log, "S6 BATCH_DONE line")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH", "PIN_FAIL"):
        ok(tok not in log, f"S6 no {tok}")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_batch.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap")
    ok("measure_row 3087 1224979098653163520 33554434 78" in drv, "S7 driver r3087 args")
    ok("measure_row 6369 1152921504606847008 263184 74" in drv, "S7 driver r6369 args")
    ok("measure_row 6370 1157495747856302080 262144 84" in drv, "S7 driver r6370 args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"BATCHDUPPIN_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"BATCHDUPPIN_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
