#!/usr/bin/env python3
"""verify_pinhz34.py <kit-dir> -- self-contained verification of the
pin-horizon forward side batch 34 measurement (claims d9f110ea
(2345z continuation, 2026-12-16T01:25:06Z) and orphan-reclaim
536b151b (0145z continuation, 2026-12-16T02:11Z), 6 rows: the six
cheapest 15M qualifying rows of the post-batch-33 open obligation
set).

Re-derives every claim from the kit's own files (no lane mount, no
network), for the six future pin obligations across six
exactly-2-member groups selected by the primary-source re-derivation
protocol (original claim d9f110ea, open set 16 groups / 17 far rows
re-derived from the whole-mount marker walk; reclaim claim:
research/log/2026-12-16-n11-pinhorizon34-side-reclaim-0145z.md,
commit 536b151b8820b14ca5a4a4bf7fdebb60cf591350, published strictly
before the reclaim measurement invocation was launched
(claim-before-measure holds; the PINHZ34_RECLAIM_START banner
records the driver's first reclaim log write time):
  r44301 == r1037  (row class 23434, UNSTAGED; partner class 30565,
      measured by the 160th-class30565 lane; WIN-form expected)
  r15854 == r1011  (row class 26881, UNSTAGED; partner class 25835,
      measured by the 156th-class25835 lane; LOSS-form expected)
  r48688 == r1600  (row class 15446, UNSTAGED; partner class 15453,
      measured by the 170th-class15453 lane; WIN-form expected)
  r61005 == r742   (row class 31604, UNSTAGED; partner class 31600,
      measured by the 150th-class31600 lane; WIN-form expected)
  r9147  == r1568  (row class 34767, UNSTAGED; partner class 15453,
      measured by the 170th-class15453 lane; WIN-form expected)
  r11142 == r1787  (row class 8861, UNSTAGED; partner class 11641,
      measured by the 174th-class11641 lane; WIN-form expected)
Group sizes are enforced per the disclosure (verified against the
pinned worklist lines shipped in input/, exact string comparison
per the 1731z awk-precision erratum 83cf1608 -- integer keys beyond
2^53 are compared as strings only). Direction note: the PARTNER
carries the completed-lane ledger and the side-measured rows belong
to unstaged/far-future lanes; this kit discharges the pin
obligations early. When those lanes are eventually staged and run,
their own measurements must reproduce these values. With batch 35
(claim 8294b3a2, kit f75a6d4e + eff30afd) these six rows complete
the entire 15M qualifying half of the post-batch-33 open obligation
set; the 30M half (8 far rows, 0132z session, claim 696fdf1d) was in
flight concurrently and is not covered by this kit.

EXECUTION SHAPE (disclosed, enforced by S6): TWO sessions share the
append-only bank log. The original 2345z continuation session
started PINHZ34_START at 2026-12-16 01:25:22Z and completed
r44301/r15854/r48688 (one ~300s-cap kill mid r15854 third, resumed
01:30:12) before dying orphaned mid r61005 gate pass 2 at
01:34-01:35Z (pp2 truncated at 181 bytes, no replay_done). The 0145z
continuation session reclaimed (PINHZ34_RECLAIM_START 02:13:23Z,
claim 536b151b): r44301/r15854/r48688 SKIP, r61005 resumed at pp2
and completed, r9147 measured (killed once mid third.B by the
~290s execution cap, resumed 02:18:19), r11142 measured fresh. A
final resume re-run SKIPs all six rows and appends the second
PINHZ34_DONE (02:22:06Z, rc=0). No log line was edited or removed.
All raws in output/ are byte-copies of the append-only bank
originals (cmp-verified at staging).

FILE-LOSS INCIDENT DISCLOSURE (r61005 pp2): after the reclaim
completion, the bank files r61005.15000000.pp2.out/.err (written
02:13Z by the reclaim driver, valid "# replay_done" raws whose
fields 4-8 equal the partner ledger and which the 02:14:34 gate
aggregation consumed) were found missing from the knowledge mount at
staging time (~02:30Z; unexplained mount-level loss, no other file
affected, bank otherwise 77/79 files). They were regenerated with
the driver's exact pass command (same pinned host_bin, same
input.csv, same 15M budget): the regenerated pp2 reproduces
"85,0,15000000,1,11566423" with "# replay_done" and empty stderr,
and the 4-pass node-exact agreement was re-verified from the four
on-disk raws. The kit ships the regenerated pp2 (disclosed here and
in the README); every S2 check below is content-based and passes on
it. The measure.log is the original append-only log and still
records the 02:14:34 aggregation that consumed the original pp2.

Prints PINHZ34_OK checks=<n> BAD=0 on success; one BAD line per
failure and exit 1 otherwise.
"""
import sys
import os

# row, partner, wl_file, witness, wl_members, lo, hi, legal, s5,
# row_class, partner_class, gate_f48, tres, tnodes, tsec, ttow
PINS = [
    ("44301", "1037", "worklist-lines-for-r44301.txt",
     "r1037.third.A.15000000.witness", ("1037", "44301"),
     "1152921505143717888", "1082368", "82", "752770", "23434", "30565",
     "82,0,15000000,1,11138285", "1", "12961987", "7061828", "8767683"),
    ("15854", "1011", "worklist-lines-for-r15854.txt",
     "r1011.third.A.15000000.witness", ("1011", "15854"),
     "1152921504607928320", "67584", "82", "810370", "26881", "25835",
     "82,0,15000000,2,11337927", "2", "13377002", "7346112", "9182698"),
    ("48688", "1600", "worklist-lines-for-r48688.txt",
     "r1600.third.A.15000000.witness", ("1600", "48688"),
     "1155454779397243136", "16777216", "88", "520555", "15446", "15453",
     "88,0,15000000,1,11526355", "1", "13552513", "7182206", "9358209"),
    ("61005", "742", "worklist-lines-for-r61005.txt",
     "r742.third.A.15000000.witness", ("742", "61005"),
     "1152921509455462400", "32768", "85", "922258", "31604", "31600",
     "85,0,15000000,1,11566423", "1", "13639124", "7266481", "9444820"),
    ("9147", "1568", "worklist-lines-for-r9147.txt",
     "r1568.third.A.15000000.witness", ("1568", "9147"),
     "1153202979583557889", "16777216", "88", "493942", "34767", "15453",
     "88,0,15000000,1,11579026", "1", "13702161", "7560615", "9507857"),
    ("11142", "1787", "worklist-lines-for-r11142.txt",
     "r1787.third.A.15000000.witness", ("1787", "11142"),
     "1152921779484819456", "4100", "90", "273740", "8861", "11641",
     "90,0,15000000,1,11598999", "1", "13796540", "7124186", "9602236"),
]

# disclosed group sizes per the claim (1731z erratum: string keys only)
GROUP_SIZE = {"44301": 2, "15854": 2, "48688": 2, "61005": 2, "9147": 2,
              "11142": 2}

# disclosed START-line counts per row (S6): original session
# (01:25:22 banner) + reclaim (02:13:23 banner). r15854 was killed
# once mid third in the original session (second START 01:30:12);
# r61005 was orphaned mid gate pass 2 (reclaim re-START 02:13:23);
# r9147 was killed once mid third.B by the ~290s execution cap in
# the reclaim (second START 02:18:20).
START_COUNTS = {"44301": 1, "15854": 2, "48688": 1, "61005": 2, "9147": 2,
                "11142": 1}

# disclosed gate-aggregation line counts per row (S6): the resume
# re-aggregates completed gate passes for rows killed between gate
# completion and third completion (r15854 in the original session,
# r9147 in the reclaim); r61005's reclaim session ran its remaining
# gate passes in one go (one aggregation).
GATE_LINE_COUNTS = {"44301": 1, "15854": 2, "48688": 1, "61005": 1,
                    "9147": 2, "11142": 1}

# disclosed SKIP (done) counts per row (S6): original-session resume
# (01:30:12: r44301 only), reclaim invocation 1 (02:13:23: r44301/
# r15854/r48688), reclaim invocation 2 (02:18:19: + r61005), final
# all-SKIP re-run (02:22:06: all six).
SKIP_COUNTS = {"44301": 4, "15854": 3, "48688": 3, "61005": 2, "9147": 1,
               "11142": 1}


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
    files = ["output/measure.log", "scripts/measure_pinhz34.sh",
             "scripts/verify_pinhz34.py", "README.md", "MANIFEST-sha256"]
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

    # ---- S6: measurement log hygiene (disclosed two-session
    # multi-invocation resume shape: original 2345z session +
    # 0145z orphan reclaim) ----
    log = rdt("output/measure.log")
    ok(log.count("PINHZ34_START") == 1 and "bin=36542394eb3f7ab0" in log
       and "third=08ea958ff59c3234" in log, "S6 single PINHZ34_START with pin prefixes")
    ok(log.startswith("2026-12-16 01:25:22 PINHZ34_START"),
       "S6 original-session START banner date")
    ok(log.count("PINHZ34_RECLAIM_START") == 1 and "536b151b" in log,
       "S6 single PINHZ34_RECLAIM_START citing the reclaim claim")
    for (row, partner, _wlf, _wit, _m, _lo, _hi, _legal, _s5, _rcls, _pcls,
         gate_f48, tres, tnodes, _tsec, _ttow) in PINS:
        gnodes = gate_f48.split(",")[4]
        ok(log.count(f"r{row} 15M 4/4 node-exact result={tres} nodes={gnodes}")
           == GATE_LINE_COUNTS[row],
           f"S6 r{row} gate log line count {GATE_LINE_COUNTS[row]} (disclosed resume shape)")
        ok(log.count(f"r{row} third pair node-identical cap=15000000 result={tres} nodes={tnodes}")
           == 1, f"S6 r{row} third log line exactly once")
        ok(log.count(f"r{row} GATE_PARTNER_MATCH [{gate_f48}]")
           == GATE_LINE_COUNTS[row],
           f"S6 r{row} in-driver GATE_PARTNER_MATCH count {GATE_LINE_COUNTS[row]}")
        ok(log.count(f"r{row} THIRD_PARTNER_MATCH") == 1,
           f"S6 r{row} in-driver THIRD_PARTNER_MATCH exactly once")
        ok(log.count(f"START r{row} ") == START_COUNTS[row],
           f"S6 r{row} has exactly {START_COUNTS[row]} START lines (disclosed resume shape)")
        ok(log.count(f"r{row} SKIP (done)") == SKIP_COUNTS[row],
           f"S6 r{row} SKIP count {SKIP_COUNTS[row]} (mid-run resumes + tail)")
        last_skip = log.rfind(f"r{row} SKIP (done)")
        last_match = log.rfind(f"r{row} THIRD_PARTNER_MATCH")
        ok(last_skip > last_match >= 0,
           f"S6 r{row} last SKIP (done) after its THIRD_PARTNER_MATCH")
    # measurement order: ascending partner gate node count, each row's
    # first START precedes the next row's first START
    firsts = [log.find(f"START r{row} ") for (row, *_r) in PINS]
    ok(all(x >= 0 for x in firsts) and firsts == sorted(firsts),
       "S6 rows measured in the claimed cheapest-first order")
    # every re-START (resume) follows a SKIP block of the rows
    # already done at that point (no orphan re-START)
    for (row, *_r) in PINS:
        if START_COUNTS[row] == 2:
            second = log.find(f"START r{row} ", log.find(f"START r{row} ") + 1)
            ok(log.rfind("SKIP (done)", 0, second) > log.find(f"START r{row} "),
               f"S6 r{row} second START follows a mid-run SKIP block (resume)")
    for tok in ("HARD_ERROR", "FINDING", "NOT_NODE_EXACT", "PAIR_MISMATCH",
                "PIN_FAIL", "PINHZ34_CONFLICT", "DEADLINE_STOP",
                "GATE_PARSE_FAIL", "INPUT_WRITE_FAIL", "CORRUPT"):
        ok(tok not in log, f"S6 no {tok} anywhere in the log")
    ok(log.count("PINHZ34_DONE (6 rows)") == 2,
       "S6 exactly two PINHZ34_DONE (completion + final all-SKIP re-run)")
    first_done = log.index("PINHZ34_DONE (6 rows)")
    tail = log[first_done + len("PINHZ34_DONE (6 rows)"):]
    tail_lines = [l for l in tail.split("\n") if l.strip()]
    ok(all(((( "SKIP (done)" in l) or l.endswith("PINHZ34_DONE (6 rows)")))
           for l in tail_lines),
       "S6 post-done tail is only SKIP/DONE resume re-run lines")
    for (row, *_rest) in PINS:
        ok(f"r{row} SKIP (done)" in tail,
           f"S6 r{row} SKIP appears in the resume tail")

    # ---- S7: driver script disclosure sanity ----
    drv = rdt("scripts/measure_pinhz34.sh")
    ok("--exact-replay-budget=15000000" in drv, "S7 driver 15M gate budget")
    ok("--cap=15000000" in drv, "S7 driver 15M third cap (matches partner caps)")
    ok("measure_row 44301 1152921505143717888 1082368 82" in drv, "S7 driver r44301 args")
    ok("measure_row 15854 1152921504607928320 67584 82" in drv, "S7 driver r15854 args")
    ok("measure_row 48688 1155454779397243136 16777216 88" in drv, "S7 driver r48688 args")
    ok("measure_row 61005 1152921509455462400 32768 85" in drv, "S7 driver r61005 args")
    ok("measure_row 9147 1153202979583557889 16777216 88" in drv, "S7 driver r9147 args")
    ok("measure_row 11142 1152921779484819456 4100 90" in drv, "S7 driver r11142 args")
    ok("HARD_ERROR" in drv, "S7 driver empty-output hardening present")
    ok("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb" in drv,
       "S7 driver BIN pin")
    ok("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998" in drv,
       "S7 driver third_impl pin")
    ok("2026-12-16-n11-pinhorizon34-side-reclaim-0145z.md" in drv,
       "S7 driver cites the batch-34 reclaim claim log")
    ok("PINHZ34_RECLAIM_START" in drv and "PINHZ34_DONE" in drv,
       "S7 driver PINHZ34 log tags")

    if bad:
        for b in bad:
            print("BAD", b)
        print(f"PINHZ34_BAD checks={checks} BAD={len(bad)}")
        sys.exit(1)
    print(f"PINHZ34_OK checks={checks} BAD=0")


if __name__ == "__main__":
    main()
