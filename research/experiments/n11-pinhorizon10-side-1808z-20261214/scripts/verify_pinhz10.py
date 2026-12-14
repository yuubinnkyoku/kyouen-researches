#!/usr/bin/env python3
"""verify_pinhz10.py <kit-dir> -- self-contained verification of the
pin-horizon forward side batch 10 measurement (1808z kit, 6 rows).

Re-derives every claim from the kit's own files (no lane mount, no
network), for the six future pin obligations selected from the
1515z dup-audit pin-horizon decomposition (kit 454bcc55 / addendum
49d56e5a) and claimed in
research/log/2026-12-14-n11-pinhorizon10-side-claim-1808z.md
(commit 46db306a, published strictly before PINHZ10_START
18:20:57Z; claim-before-measure holds):
  r54440 == r2093  (row class 23283, UNSTAGED; partner class 23960,
      measured by the 212th-class23960 lane)
  r56425 == r2077  (row class 21934, UNSTAGED; partner class 23960,
      measured by the 212th-class23960 lane)
  r54236 == r2106  (row class 23965, UNSTAGED; partner class 23960,
      measured by the 212th-class23960 lane)
  r9030  == r1613  (row class 34306, UNSTAGED; partner class 15453,
      measured by the 170th-class15453 lane; WIN-form partner)
  r44425 == r2080  (row class 22239, UNSTAGED; partner class 23960,
      measured by the 212th-class23960 lane)
  r48495 == r926   (row class 20080, UNSTAGED; partner class 23482,
      measured by the 154th-class23482 lane)
All six dup groups are exactly-2-member (verified against the
pinned worklist lines shipped in input/, exact string comparison
per the 1731z awk-precision erratum 83cf1608). Direction note: the
PARTNER carries the completed-lane ledger and the side-measured
rows belong to unstaged/far-future lanes; this kit discharges the
pin obligations early. When those lanes are eventually staged and
run, their own measurements must reproduce these values.

INCIDENT (disclosed in README): the first driver invocation ran
with a BANK path constant that still pointed at the batch-9 bank
(a sed substitution slip: 'pinhz9'->'pinhz10' does not match
'pinhorizon9' inside the path constant; the pre-fix variant is
shipped as scripts/measure_pinhz10-prefix-bankbug.sh and its only
diff from the shipped driver is that BANK line). Effect: file
LOCATION only -- every raw was produced by the pinned binaries
against the correct per-row inputs. The 300 s bash budget killed
the first invocation during r48495's third pass; the six rows'
files were then moved to the correct batch-10 bank, the measure.log
was split at the PINHZ10_START marker, the batch-9 bank was
restored to byte-identity with the already-published batch-9 kit
(machine-verified), the driver BANK line was fixed, and the
resume-safe driver completed r48495's third pair from the existing
gate raws (per-pass skip; no gate re-measurement -- the r48495
gate log line appears twice, once from the first invocation and
once from the resume re-parse). S6 below enforces this exact
disclosed log shape.

Checks per pin: dup-key identity from the pinned worklist lines
(exactly-2-member enforced), gate 4-pass node-exactness at 15M
against the partner ledger, third A/B pair identity at 15M,
cross-row third ledger agreement with the partner witness (all
fields modulo row id, wallS excluded), done markers, and log
hygiene (in-driver GATE_PARTNER_MATCH / THIRD_PARTNER_MATCH
confirmations, absence of PINHZ10_CONFLICT, single START, the
disclosed resume shape).

Prints PINHZ10_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

# row, partner, wl_file, witness, wl_members, lo, hi, legal, s5,
# row_class, partner_class, gate_f48, tres, tnodes, tsec, ttow
PINS = [
    ("54440", "2093", "worklist-lines-for-r54440.txt",
     "r2093.third.A.15000000.witness", ("2093", "54440"),
     "1152921513263890432", "66560", "107", "749777", "23283", "23960",
     "107,0,15000000,2,2915752", "2", "3327426", "1901285", "88620"),
    ("56425", "2077", "worklist-lines-for-r56425.txt",
     "r2077.third.A.15000000.witness", ("2077", "56425"),
     "1152921504673956352", "66560", "108", "709161", "21934", "23960",
     "108,0,15000000,2,2929917", "2", "3354211", "1912806", "93078"),
    ("54236", "2106", "worklist-lines-for-r54236.txt",
     "r2106.third.A.15000000.witness", ("2106", "54236"),
     "1157425172953694210", "268435456", "104", "763370", "23965", "23960",
     "104,0,15000000,2,2975005", "2", "3398943", "1937457", "96596"),
    ("9030", "1613", "worklist-lines-for-r9030.txt",
     "r1613.third.A.15000000.witness", ("1613", "9030"),
     "1153202979583557888", "4311744512", "88", "521190", "34306", "15453",
     "88,0,15000000,1,2985233", "1", "3434613", "1897423", "99264"),
    ("44425", "2080", "worklist-lines-for-r44425.txt",
     "r2080.third.A.15000000.witness", ("2080", "44425"),
     "1152921504673964032", "66560", "103", "719300", "22239", "23960",
     "103,0,15000000,2,2991377", "2", "3401547", "1968255", "96068"),
    ("48495", "926", "worklist-lines-for-r48495.txt",
     "r926.third.A.15000000.witness", ("926", "48495"),
     "1155173373408444416", "16", "96", "664704", "20080", "23482",
     "96,0,15000000,2,3007142", "2", "3452407", "1948523", "115566"),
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
    files = ["output/measure.log", "scripts/measure_pinhz10.sh",
             "scripts/measure_pinhz10-prefix-bankbug.sh",
             "scripts/verify_pinhz10.py", "README.md", "MANIFEST-sha256"]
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
        ok(len(members) == 2,
           f"S1 {row} group is exactly-2-member (no third member)")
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

    # ---- S6: measurement log hygiene (disclosed incident shape) ----
    log = rdt("output/measure.log")
    ok(log.count("PINHZ10_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 single PINHZ10_START with pin prefixes")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH",
                "PIN_FAIL", "PINHZ10_CONFLICT", "DEADLINE_STOP",
                "GATE_PARSE_FAIL", "INPUT_WRITE_FAIL", "CORRUPT"):
        ok(tok not in log, f"S6 no {tok} anywhere in the log")
    for (row, partner, _wlf, _wit, _m, _lo, _hi, _legal, _s5, _rcls, _pcls,
         gate_f48, tres, tnodes, _tsec, _ttow) in PINS:
        gnodes = gate_f48.split(",")[4]
        n_gate = log.count(f"r{row} 15M 4/4 node-exact result={tres} nodes={gnodes}")
        expected_gate = 2 if row == "48495" else 1
        ok(n_gate == expected_gate,
           f"S6 r{row} gate log line count {n_gate} (r48495 twice: first invocation + resume re-parse, disclosed)")
        ok(log.count(f"r{row} third pair node-identical cap=15000000 result={tres} nodes={tnodes}") == 1,
           f"S6 r{row} third log line")
        ok(log.count(f"r{row} GATE_PARTNER_MATCH [{gate_f48}]") == expected_gate,
           f"S6 r{row} in-driver GATE_PARTNER_MATCH confirmation count")
        ok(f"r{row} THIRD_PARTNER_MATCH" in log,
           f"S6 r{row} in-driver THIRD_PARTNER_MATCH confirmation")
    ok(log.count("PINHZ10_DONE (6 rows)") == 2,
       "S6 exactly two PINHZ10_DONE markers (completion + final resume re-run)")
    # resume segment: 5 SKIPs before r48495's completion, then 6 SKIPs in the final tail
    first_done = log.index("PINHZ10_DONE (6 rows)")
    for (row, *_rest) in PINS:
        ok(f"r{row} SKIP (done)" in log,
           f"S6 r{row} SKIP present (resume-safe confirmation)")
    skip_lines = [l for l in log.split("\n") if "SKIP (done)" in l]
    ok(len(skip_lines) == 11,
       f"S6 SKIP line count {len(skip_lines)} == 11 (5 mid-log resume + 6 final re-run)")
    # ordering: claim before start is enforced by the pinned commit time; here enforce start before all row lines
    ok(log.strip().split("\n")[0].startswith("2026-12-14 18:20:57 PINHZ10_START"),
       "S6 log starts with the PINHZ10_START line")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_pinhz10.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap (matches partner caps)")
    ok("measure_row 54440 1152921513263890432 66560 107" in drv, "S7 driver r54440 args")
    ok("measure_row 56425 1152921504673956352 66560 108" in drv, "S7 driver r56425 args")
    ok("measure_row 54236 1157425172953694210 268435456 104" in drv, "S7 driver r54236 args")
    ok("measure_row 9030 1153202979583557888 4311744512 88" in drv, "S7 driver r9030 args")
    ok("measure_row 44425 1152921504673964032 66560 103" in drv, "S7 driver r44425 args")
    ok("measure_row 48495 1155173373408444416 16 96" in drv, "S7 driver r48495 args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")
    ok("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
       "S7 driver third_impl pin")
    ok("2026-12-14-n11-pinhorizon10-side-claim-1808z.md" in drv,
       "S7 driver cites the claim log (worklist pin pinned there)")
    # incident regression check: shipped driver must point at the batch-10 bank
    ok("BANK=/home/user/knowledge/kyouen-research/_n11-pinhorizon10-side-1808z-20261214-bank" in drv,
       "S7 driver BANK constant points at the batch-10 bank (incident regression check)")
    pre = rdt("scripts/measure_pinhz10-prefix-bankbug.sh")
    ok("BANK=/home/user/knowledge/kyouen-research/_n11-pinhorizon9-side-1808z-20261214-bank" in pre,
       "S7 pre-fix variant BANK constant points at the batch-9 bank (provenance)")
    # the two drivers differ only in the BANK line
    dl = [l for l in drv.split("\n")]
    pl = [l for l in pre.split("\n")]
    diffs = [(a, b) for a, b in zip(dl, pl) if a != b]
    ok(len(diffs) == 1 and diffs[0][0].startswith("BANK=") and diffs[0][1].startswith("BANK="),
       f"S7 pre-fix variant differs from the shipped driver only in the BANK line (found {len(diffs)} diffs)")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ10_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ10_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
