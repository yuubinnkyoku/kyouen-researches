#!/usr/bin/env python3
"""verify_pinhz29.py <kit-dir> -- self-contained verification of the
pin-horizon forward side batch 29 measurement (2245z kit, 6 rows).

Re-derives every claim from the kit's own files (no lane mount, no
network), for the six future pin obligations across four groups
selected by the primary-source re-derivation protocol (batch 12
claim 5b95f633, continued through batch 28 claim 57bca96a by the
2139z session), claimed in
research/log/2026-12-14-n11-pinhorizon29-side-claim-2245z.md
(commit 593d2bd6, published 22:58:10Z, strictly before PINHZ29_START
22:58:42Z; claim-before-measure holds):
  r37537 == r2224  (row class 3593, UNSTAGED; partner class 6203,
      measured by the 173rd-class6203 lane; LOSS-form expected)
  r49758 == r2224  (row class 3560, UNSTAGED; same 3-member group
      as r37537, closed in one batch per the b15/b19 precedent)
  r46165 == r739   (row class 31284, UNSTAGED; partner class 31600,
      measured by the 150th-class31600 lane; LOSS-form expected)
  r46243 == r739   (row class 31587, UNSTAGED; same 3-member group
      as r46165)
  r20928 == r1052  (row class 31896, UNSTAGED; partner class 30565,
      measured by the 160th-class30565 lane; WIN-form expected)
  r3508  == r1183  (row class 3392, UNSTAGED; partner class 34948,
      measured by the 163rd-class34948 lane; LOSS-form expected)
Group sizes are enforced per the disclosure: the r2224 and r739
groups are exactly-3-member, the r1052 and r1183 groups
exactly-2-member (verified against the pinned worklist lines
shipped in input/, exact string comparison per the 1731z
awk-precision erratum 83cf1608 -- integer keys beyond 2^53 are
compared as strings only). Direction note: the PARTNER carries the
completed-lane ledger and the side-measured rows belong to
unstaged/far-future lanes; this kit discharges the pin obligations
early. When those lanes are eventually staged and run, their own
measurements must reproduce these values.

LOG SHAPE (disclosed): the measurement ran as a single clean pass
(one PINHZ29_START, six rows measured in order, one PINHZ29_DONE),
followed by a resume re-run pass in which all six rows SKIP (done)
and a second PINHZ29_DONE is appended. No log line is edited or
removed. S6 therefore enforces: exactly one PINHZ29_START banner,
all per-row required lines present, zero bad tokens anywhere in the
whole log, each row's last SKIP (done) line strictly after its
THIRD_PARTNER_MATCH line, at most three PINHZ29_DONE lines, and the
post-done tail consisting only of SKIP/DONE lines with every row's
SKIP present.

Prints PINHZ29_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

# row, partner, wl_file, witness, wl_members, lo, hi, legal, s5,
# row_class, partner_class, gate_f48, tres, tnodes, tsec, ttow
PINS = [
    ("37537", "2224", "worklist-lines-for-r37537.txt",
     "r2224.third.A.15000000.witness", ("2224", "37537", "49758"),
     "1153484454560268290", "2129920", "84", "125701", "3593", "6203",
     "84,0,15000000,2,7119610", "2", "8174485", "4561138", "3980271"),
    ("49758", "2224", "worklist-lines-for-r49758.txt",
     "r2224.third.A.15000000.witness", ("2224", "37537", "49758"),
     "1153484454560268290", "2129920", "84", "125701", "3560", "6203",
     "84,0,15000000,2,7119610", "2", "8174485", "4561138", "3980271"),
    ("46165", "739", "worklist-lines-for-r46165.txt",
     "r739.third.A.15000000.witness", ("739", "46165", "46243"),
     "1152921505160511488", "32768", "82", "919203", "31284", "31600",
     "82,0,15000000,2,7279786", "2", "8404629", "4645910", "4210379"),
    ("46243", "739", "worklist-lines-for-r46243.txt",
     "r739.third.A.15000000.witness", ("739", "46165", "46243"),
     "1152921505160511488", "32768", "82", "919203", "31587", "31600",
     "82,0,15000000,2,7279786", "2", "8404629", "4645910", "4210379"),
    ("20928", "1052", "worklist-lines-for-r20928.txt",
     "r1052.third.A.15000000.witness", ("1052", "20928"),
     "1152923772349583360", "134217728", "88", "897016", "31896", "30565",
     "88,0,15000000,1,7302418", "1", "8481084", "4617725", "4286830"),
    ("3508", "1183", "worklist-lines-for-r3508.txt",
     "r1183.third.A.15000000.witness", ("1183", "3508"),
     "1153484454560269313", "70368744177664", "92", "116049", "3392", "34948",
     "92,0,15000000,2,7480822", "2", "8781343", "4720804", "4587054"),
]

# disclosed group sizes per the claim (1731z erratum: string keys only)
GROUP_SIZE = {"37537": 3, "49758": 3, "46165": 3, "46243": 3,
              "20928": 2, "3508": 2}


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
    files = ["output/measure.log", "scripts/measure_pinhz29.sh",
             "scripts/verify_pinhz29.py", "README.md", "MANIFEST-sha256"]
    seen = set()
    for (row, partner, wlf, wit, members, *_rest) in PINS:
        for p in (f"input/r{row}.input.csv", f"input/{wlf}",
                  f"input/{wit}", f"output/r{row}.done",
                  f"output/r{row}.third.done",
                  f"output/r{row}.gate.fields4-8",
                  f"output/r{row}.third.A.15000000",
                  f"output/r{row}.third.B.15000000"):
            if p not in seen:
                files.append(p)
                seen.add(p)
        for i in (1, 2, 3, 4):
            for p in (f"output/r{row}.15000000.pp{i}.out",
                      f"output/r{row}.15000000.pp{i}.err"):
                if p not in seen:
                    files.append(p)
                    seen.add(p)
    for p in files:
        ok(os.path.isfile(os.path.join(kit, p)), f"S0 missing {p}")

    for (row, partner, wlf, wit, members, lo, hi, legal, s5, rcls,
         pcls, gate_f48, tres, tnodes, tsec, ttow) in PINS:
        # ---- S1: dup-key identity from the pinned worklist lines ----
        wl = rdt(f"input/{wlf}").strip().split("\n")
        ok(len(wl) == 1 + len(members)
           and wl[0].startswith("probe_order,"),
           f"S1 {row} worklist header/line count ({len(members)} members)")
        rows = {}
        for line in wl[1:]:
            f = line.strip().split(",")
            rows[f[0]] = f
        ok(set(rows) == set(members),
           f"S1 {row} worklist rows {set(members)}")
        ok(len(members) == GROUP_SIZE[row],
           f"S1 {row} group exactly-{GROUP_SIZE[row]}-member per the claim disclosure")
        rp, rr = rows[partner], rows[row]
        ok(rp[2] == lo and rp[3] == hi and rp[4] == legal,
           f"S1 {partner} key/legal")
        ok(rr[2] == lo and rr[3] == hi and rr[4] == legal,
           f"S1 {row} key/legal")
        ok(rp[2:5] == rr[2:5], f"S1 {row} dup key lo/hi/legal identical")
        ok(rp[1] == rr[1], f"S1 {row} same s5_index ({s5})")
        ok(rp[1] == s5, f"S1 {row} s5_index value {s5}")
        ok(rp[5] == pcls and rr[5] == rcls,
           f"S1 {row} serving classes {pcls}/{rcls}")
        for m in members:
            ok(rows[m][2:5] == [lo, hi, legal],
               f"S1 {row} member {m} key/legal in group file")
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

    # ---- S6: measurement log hygiene (disclosed single-pass + resume shape) ----
    log = rdt("output/measure.log")
    ok(log.count("PINHZ29_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 single PINHZ29_START with pin prefixes")
    for (row, partner, _wlf, _wit, _m, _lo, _hi, _legal, _s5, _rcls, _pcls,
         gate_f48, tres, tnodes, _tsec, _ttow) in PINS:
        ok(f"r{row} 15M 4/4 node-exact result={tres} nodes={gate_f48.split(',')[4]}"
           in log, f"S6 r{row} gate log line")
        ok(f"r{row} third pair node-identical cap=15000000 result={tres} nodes={tnodes}"
           in log, f"S6 r{row} third log line")
        ok(f"r{row} GATE_PARTNER_MATCH [{gate_f48}]" in log,
           f"S6 r{row} in-driver GATE_PARTNER_MATCH confirmation")
        ok(f"r{row} THIRD_PARTNER_MATCH" in log,
           f"S6 r{row} in-driver THIRD_PARTNER_MATCH confirmation")
        ok(1 <= log.count(f"START r{row} ") <= 2,
           f"S6 r{row} has 1-2 START lines (2 = disclosed mid-run resume)")
        last_skip = log.rfind(f"r{row} SKIP (done)")
        last_match = log.rfind(f"r{row} THIRD_PARTNER_MATCH")
        ok(last_skip > last_match >= 0,
           f"S6 r{row} last SKIP (done) after its THIRD_PARTNER_MATCH")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH",
                "PIN_FAIL", "PINHZ29_CONFLICT", "DEADLINE_STOP",
                "GATE_PARSE_FAIL", "INPUT_WRITE_FAIL", "CORRUPT"):
        ok(tok not in log, f"S6 no {tok} anywhere in the log")
    ok(1 <= log.count("PINHZ29_DONE (6 rows)") <= 3, "S6 PINHZ29_DONE count 1-3")
    first_done = log.index("PINHZ29_DONE (6 rows)")
    tail = log[first_done + len("PINHZ29_DONE (6 rows)"):]
    tail_lines = [l for l in tail.split("\n") if l.strip()]
    ok(all((("SKIP (done)" in l) or l.endswith("PINHZ29_DONE (6 rows)"))
           for l in tail_lines),
       "S6 post-done tail is only SKIP/DONE resume re-run lines")
    for (row, *_rest) in PINS:
        ok(f"r{row} SKIP (done)" in tail,
           f"S6 r{row} SKIP appears in the resume tail")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_pinhz29.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap (matches partner caps)")
    ok("measure_row 37537 1153484454560268290 2129920 84" in drv, "S7 driver r37537 args")
    ok("measure_row 49758 1153484454560268290 2129920 84" in drv, "S7 driver r49758 args")
    ok("measure_row 46165 1152921505160511488 32768 82" in drv, "S7 driver r46165 args")
    ok("measure_row 46243 1152921505160511488 32768 82" in drv, "S7 driver r46243 args")
    ok("measure_row 20928 1152923772349583360 134217728 88" in drv, "S7 driver r20928 args")
    ok("measure_row 3508 1153484454560269313 70368744177664 92" in drv, "S7 driver r3508 args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")
    ok("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
       "S7 driver third_impl pin")
    ok("2026-12-14-n11-pinhorizon29-side-claim-2245z.md" in drv,
       "S7 driver cites the claim log (worklist pin pinned there)")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ29_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ29_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
