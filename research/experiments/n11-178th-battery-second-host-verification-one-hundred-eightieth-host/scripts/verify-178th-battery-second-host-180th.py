#!/usr/bin/env python3
"""verify-178th-battery-second-host-180th.py -- second-host verification of the
published 178th-host class-34948 segment battery kit
(research/experiments/n11-class34948-segment-1181-1233-battery-one-hundred-seventy-eighth-host),
plus machine re-derivation of the duplicate-driver race evidence that the
published kit's raw lane log carries but its README does not disclose.

Verifiable from the PUBLISHED kit files alone (argument: path to the kit dir,
or a checkout of the repo at commit 7025cd06). Gates:

  G1  MANIFEST-sha256: 67 well-formed entries, no duplicate paths, no dup shas.
  G2  results-gate-34948.csv: 53 rows, rows 1181..1233 each once; verdicts
      {r1191: WIN(1), others: LOSS(2)}; caps: 52x 15M + 1x 30M (r1219);
      third_verdict == verdict and third_pair == identical on all 53.
  G3  verify-report-34948.txt: rows_total=53 measured=53 pending=0, win=1
      loss=52 indef=0, two_impl 53/53, BAD=0.
  G4  lane34948.log: exactly 3 LANE34948_START banners (pids 719, 238, 438,
      in that order); 81 'SKIP (done)' lines (31 by the pid-238 restart +
      50 by the pid-438 duplicate); the two cross-environment clobber
      fragments between the pid-438 banner and its SKIP sweep; NO
      'LANE34948_DONE' line anywhere; last line is the pid-438 driver's
      'r1233 15M 4/4 node-exact' at 10:41:12.
  G5  raw-third.txt: 107 lines; the r1233 A line carries wallS 25.19
      (the pid-238 driver's measurement; the pid-438 driver's own
      measurement of the same deterministic computation, wallS 27.92,
      is on the lane mount and in this kit's evidence file); nodes
      8,822,744 identical in both.
  G6  raw-gate-passes.txt: 216 replay lines (53 rows x 4 @15M + 4 @30M
      for r1219); rows 1231/1232/1233 each have 4 passes at 15M whose
      replay fields 4-8 are mutually node-exact (the two racing drivers
      re-measured these rows and every re-measurement was node-exact).

Exit code 0 iff all gates pass. Verdict-neutral: no verdict is consumed;
this script audits publication integrity and incident disclosure only.
"""
import os, re, sys

def die(g, msg):
    print(f"FAIL {g}: {msg}")
    sys.exit(1)

def main():
    kit = sys.argv[1] if len(sys.argv) > 1 else "."
    def rd(rel):
        p = os.path.join(kit, rel)
        if not os.path.exists(p):
            print(f"FAIL: missing {rel}")
            sys.exit(1)
        return open(p, "r", errors="replace").read()

    # G1
    man = [l.strip() for l in rd("MANIFEST-sha256").splitlines() if l.strip()]
    entries = []
    for l in man:
        m = re.match(r"^([0-9a-f]{64})  (\S+)$", l)
        if not m:
            die("G1", f"malformed MANIFEST line: {l!r}")
        entries.append((m.group(1), m.group(2)))
    if len(entries) != 67:
        die("G1", f"expected 67 entries, got {len(entries)}")
    paths = [p for _, p in entries]
    if len(set(paths)) != 67:
        die("G1", "duplicate paths in MANIFEST")
    if len(set(s for s, _ in entries)) != 67:
        die("G1", "duplicate sha256 in MANIFEST")
    print("G1 PASS: 67 well-formed MANIFEST entries, no dups")

    # G2
    csv_lines = [l for l in rd("output/results-gate-34948.csv").splitlines() if l.strip()]
    if csv_lines[0] != "row,key,legal,cap,verdict,nodes,third_verdict,third_nodes,third_cap,third_pair":
        die("G2", "unexpected CSV header")
    rows = {}
    for l in csv_lines[1:]:
        f = l.split(",")
        rows[int(f[0])] = f
    if sorted(rows) != list(range(1181, 1234)):
        die("G2", "rows are not exactly 1181..1233")
    win = [r for r, f in rows.items() if f[4] == "1"]
    loss = [r for r, f in rows.items() if f[4] == "2"]
    if win != [1191] or len(loss) != 52:
        die("G2", f"verdicts: win={win} loss_count={len(loss)}")
    caps30 = [r for r, f in rows.items() if f[3] == "30000000"]
    if caps30 != [1219]:
        die("G2", f"30M rows: {caps30}")
    for r, f in rows.items():
        if f[6] != f[4] or f[9] != "identical":
            die("G2", f"row {r}: third disagreement or non-identical pair")
    print("G2 PASS: 53 rows, WIN=[1191], 52 LOSS, 1x30M (r1219), two-impl 53/53 identical")

    # G3
    rep = rd("output/verify-report-34948.txt")
    for needle in ("rows_total=53 measured=53 pending=0", "win=1 loss=52 indef=0",
                   "two_impl_measured=53 agree=53", "BAD=0"):
        if needle not in rep:
            die("G3", f"report missing: {needle!r}")
    print("G3 PASS: verify report BAD=0, 53/53 measured")

    # G4
    log = rd("output/lane34948.log")
    banners = re.findall(r"LANE34948_START pid=(\d+)", log)
    if banners != ["719", "238", "438"]:
        die("G4", f"banners: {banners}")
    nskip = log.count("SKIP (done)")
    if nskip != 81:
        die("G4", f"SKIP lines: {nskip} != 81")
    if "LANE34948_DONE" in log:
        die("G4", "published log contains a DONE line (expected none)")
    frag = re.search(r"LANE34948_START pid=438[^\n]*\n00 result=2 nodes=6159219\n10:37:20 START r1232[^\n]*\n", log)
    if not frag:
        die("G4", "clobber fragments not found between pid-438 banner and SKIP sweep")
    lines = [l for l in log.splitlines() if l.strip()]
    if not lines[-1].startswith("10:41:12 r1233 15M 4/4 node-exact result=2 nodes=7420733"):
        die("G4", f"unexpected log tail: {lines[-1]!r}")
    print("G4 PASS: 3 banners (719/238/438), 81 SKIPs, clobber fragments present, no DONE line, tail=r1233 gate 10:41:12")

    # G5
    third = [l for l in rd("output/raw-third.txt").splitlines() if l.strip()]
    if len(third) != 107:
        die("G5", f"raw-third lines: {len(third)} != 107")
    a1233 = [l for l in third if l.startswith("r1233,15000000,A,")]
    if len(a1233) != 1:
        die("G5", "r1233 A line not found exactly once")
    f = a1233[0].split(",")
    if f[11] != "25.19" or f[9] != "8822744":
        die("G5", f"r1233 A wallS/nodes: {f[11]}/{f[9]}")
    print("G5 PASS: 107 third lines; r1233 A nodes=8822744 wallS=25.19 (pid-238 side of the race)")

    # G6
    gate = [l for l in rd("output/raw-gate-passes.txt").splitlines() if l.strip()]
    replay = [l for l in gate if re.match(r"^r\d+,\d+,pp\d+,replay,", l)]
    if len(replay) != 216:
        die("G6", f"replay lines: {len(replay)} != 216")
    for row in (1231, 1232, 1233):
        fl = [",".join(l.split(",")[3:8]) for l in replay if l.startswith(f"r{row},15000000,")]
        if len(fl) != 4 or len(set(fl)) != 1:
            die("G6", f"r{row}: raced rows not node-exact across drivers: {fl}")
    print("G6 PASS: 216 replay lines; r1231/r1232/r1233 4/4 node-exact across both racing drivers")

    print("ALL GATES PASS (G1-G6)")
    print("Note: the published README describes a single-driver lineage ending")
    print("'LANE34948_DONE 10:40:20Z', but the published raw log carries a third")
    print("driver (pid 438, banner 10:37:44Z) that raced the pid-238 driver on")
    print("r1231-r1233 and wrote the final completion lines (10:41:41Z) that the")
    print("published log copy lacks. See race-disclosure-evidence.txt and the")
    print("kit README for the full disclosure from the pid-438 side.")

if __name__ == "__main__":
    main()
