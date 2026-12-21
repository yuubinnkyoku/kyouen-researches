#!/usr/bin/env python3
"""verify_pinhz3.py <kit-dir> -- self-contained verification of the
pin-horizon forward side measurement batch 3 (1600z kit, 6 rows).

Re-derives every claim from the kit's own files (no lane mount, no
network), for the six future pin obligations discharged as the
third-cheapest batch of the series (1530z kit 2aa7bc5a, 1540z kit
23739adc):
  r21162 == r1668 (row class 33069, UNSTAGED; partner class 16008,
      measured by the 171st-class16008 lane)
  r48489 == r2012 (row class 20080, UNSTAGED; partner class 22637,
      measured by the 210th-class22637 lane)
  r3622 == r1185 (row class 6547, UNSTAGED; partner class 34948,
      measured by the 163rd-class34948 lane)
  r52556 == r2109 (row class 23961, UNSTAGED; partner class 23960,
      measured by the 212th-class23960 lane)
  r36048 == r953 (row class 23337, UNSTAGED; partner class 23482,
      measured by the 154th-class23482 lane)
  r10164 == r768 (row class 13616, UNSTAGED; partner class 10968,
      measured by the 153rd-class10968 lane)
Direction note: the PARTNER carries the completed-lane ledger and the
side-measured rows belong to unstaged/far-future lanes; this kit
discharges the pin obligations early. When those lanes are eventually
staged and run, their own measurements must reproduce these values.
Checks per pin: dup-key identity from the pinned worklist lines,
gate 4-pass node-exactness at 15M against the partner ledger, third
A/B pair identity at 15M, cross-row third ledger agreement with the
partner witness (all fields modulo row id, wallS excluded), done
markers, and log hygiene (including the in-driver GATE_PARTNER_MATCH
/ THIRD_PARTNER_MATCH confirmations and the absence of
PINHZ_CONFLICT).

Claim log: research/log/2026-12-14-n11-pinhorizon3-side-claim-1600z.md
(commit 4452ee77, published before measurement start).

Prints PINHZ3_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

PINS = [
    # row, partner, wl_file, witness, lo, hi, legal, s5, row_class,
    # partner_class, gate_f48, third_res, third_nodes, third_sec, ttow
    ("21162", "1668", "worklist-lines-r1668-r21162.txt",
     "r1668.third.A.15000000.witness", "1154047404513705984",
     "71303168", "80", "540481", "33069", "16008",
     "80,0,15000000,2,1868186", "2", "2100283", "1277709", "2453"),
    ("48489", "2012", "worklist-lines-r2012-r48489.txt",
     "r2012.third.A.15000000.witness", "1155173304688971776",
     "16", "96", "664453", "20080", "22637",
     "96,0,15000000,2,1883580", "2", "2138153", "1239545", "1774"),
    ("3622", "1185", "worklist-lines-r1185-r3622.txt",
     "r1185.third.A.15000000.witness", "1152921779484754945",
     "70368744177664", "92", "224784", "6547", "34948",
     "92,0,15000000,2,1892047", "2", "2148485", "1287969", "1823"),
    ("52556", "2109", "worklist-lines-r2109-r52556.txt",
     "r2109.third.A.15000000.witness", "1152921504673955840",
     "16843776", "106", "763374", "23961", "23960",
     "106,0,15000000,2,1916446", "2", "2163152", "1287265", "1996"),
    ("36048", "953", "worklist-lines-r953-r36048.txt",
     "r953.third.A.15000000.witness", "1152925971641270272",
     "16", "88", "750244", "23337", "23482",
     "88,0,15000000,2,1917480", "2", "2174863", "1285073", "2875"),
    ("10164", "768", "worklist-lines-r768-r10164.txt",
     "r768.third.A.15000000.witness", "1152925919833292832",
     "0", "88", "348928", "13616", "10968",
     "88,0,15000000,2,1927245", "2", "2195092", "1288862", "4327"),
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
    files = ["output/measure.log", "scripts/measure_pinhz3.sh",
             "scripts/verify_pinhz3.py", "README.md", "MANIFEST-sha256"]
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
        ok(rp[1] == s5, f"S1 {row} s5_index value {s5}")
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
    ok(log.count("PINHZ3_START") >= 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 PINHZ3_START line with pin prefixes")
    for (row, partner, _wlf, _wit, _lo, _hi, _legal, _s5, _rcls, _pcls,
         gate_f48, tres, tnodes, _tsec, _ttow) in PINS:
        ok(f"r{row} 15M 4/4 node-exact result={tres} nodes={gate_f48.split(',')[4]}"
           in log, f"S6 r{row} gate log line")
        ok(f"r{row} third pair node-identical cap=15000000 result={tres} nodes={tnodes}"
           in log, f"S6 r{row} third log line")
        ok(f"r{row} GATE_PARTNER_MATCH [{gate_f48}]" in log,
           f"S6 r{row} in-driver GATE_PARTNER_MATCH confirmation")
        ok(f"r{row} THIRD_PARTNER_MATCH" in log,
           f"S6 r{row} in-driver THIRD_PARTNER_MATCH confirmation")
    ok("PINHZ3_DONE (6 rows)" in log, "S6 PINHZ3_DONE line")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH",
                "PIN_FAIL", "PINHZ3_CONFLICT", "DEADLINE_STOP", "SKIP"):
        ok(tok not in log, f"S6 no {tok}")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_pinhz3.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap (matches partner caps)")
    for args in ("measure_row 21162 1154047404513705984 71303168 80",
                 "measure_row 48489 1155173304688971776 16 96",
                 "measure_row 3622 1152921779484754945 70368744177664 92",
                 "measure_row 52556 1152921504673955840 16843776 106",
                 "measure_row 36048 1152925971641270272 16 88",
                 "measure_row 10164 1152925919833292832 0 88"):
        ok(args in drv, f"S7 driver {args.split()[1]} args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")
    ok("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
       "S7 driver third_impl pin")
    ok("202992f5" in drv,
       "S7 driver header cites pinned worklist (short prefix; full pin in claim log)")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ3_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ3_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
