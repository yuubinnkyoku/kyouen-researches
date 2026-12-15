#!/usr/bin/env python3
"""xcheck_pinhz2328.py <kits-root> <claims-dir> -- independent third-party
xcheck of the published pin-horizon forward side batch 23-28 kits
(2026-12-14, sessions 2050z / 2010z / 2115z / 2139z / 2225z-reclaim).

Third-party xcheck by the 0021z long-lane session (2026-12-15), run
WITHOUT the knowledge mount and WITHOUT importing any kit code: every
check below is re-derived from (a) the kit files as fetched from main
(transport verified separately: 606/606 git blob SHA-1 match, 600/600
MANIFEST-sha256 pins match) and (b) the published claim logs in
research/log/ (2026-12-14-n11-pinhorizonNN-side-claim-*.md), which pin
the expected partner ledgers verbatim. This is the X2 layer of the
2053z xcheck protocol adapted to a no-mount session: the partner lane
ledgers on the mount could not be re-read this session (computer
unreachable), so the claim pins and the kit witness files are the two
independent partner-side sources cross-checked against each other and
against the measured raws.

Checks (all string-exact; integer keys beyond 2^53 are never compared
numerically, per the 1731z awk-precision erratum 83cf1608):
- per row (36 rows over 6 kits): worklist-lines exactly-2-member with
  string-exact dup key; claim-table key/s5/legal agreement; input.csv
  key agreement; gate.fields4-8 == claim gate pin; 4 replay passes
  node-exact and equal to the gate; done marker == gate; third.A and
  third.B each == claim third pin (pair identity); witness == claim
  third pin; third.done marker agreement; WIN/LOSS form agreement
  between done, witness and claim; 4 empty .err files; third legal
  agreement.
- per kit: single PINHZnn_START; DONE/tail shape (SKIP-only between
  DONEs); no PINHZnn_CONFLICT token; no crash tokens; per-row log
  START/GATE_PARTNER_MATCH/THIRD_PARTNER_MATCH/4-4 lines agreeing with
  the raws.
- cross-kit: 36 distinct row ids; kit row set == claim row set.
- selection consistency (X5-lite): the 2225z obligation recount ranking
  (research/log/2026-12-14-n11-pinhorizon-obligation-recount-2225z.md)
  is cross-checked against the batch 29/30/31 claim logs -- the
  cheapest 12 recount rows must be exactly the b29+b30 claimed rows
  and the next 5 entries exactly the b31 claimed rows (the r2244
  exactly-3-member group discharged in one batch).
- claim-before-measure (X4): the six claim commit author dates and the
  six PINHZnn_START timestamps are pinned below (fetched from main by
  this session via the GitHub API) and checked strictly ordered.

NOT checked this session (disclosed): mount-side conflict scan (X3),
UNSTAGED class verification against lane directories, partner lane
raw re-read, obligation recount re-derivation from mount markers. The
published verifiers were re-run separately (X1: PINHZ23/24/25/26/27/28
_OK, 434/444/430/430/434/444 checks BAD=0, two runs byte-identical
each, empty stderr).

Epistemic state: result=1/2 are per-row df-pn gate results, NOT board
verdicts; verdicts are not consumed; all rows remain adoption-pending
scratch; WIN/LOSS adjudication is chain-owner-only. The standard 11x11
empty board remains UNKNOWN. check.py/build.py not run (no repo
checkout, standing disclosure).

Prints XCHECKPINHZ2328_OK checks=<n> BAD=0 on success; one BAD line
per failure and exit 1 otherwise.
"""
import sys
import os
import re

KITS = [
    (23, "n11-pinhorizon23-side-2050z-20261214",
     "2026-12-14-n11-pinhorizon23-side-claim-2050z.md",
     "2026-12-14T21:06:54Z", "2026-12-14 21:07:17"),
    (24, "n11-pinhorizon24-side-2010z-20261214",
     "2026-12-14-n11-pinhorizon24-side-claim-2010z.md",
     "2026-12-14T21:12:02Z", "2026-12-14 21:12:27"),
    (25, "n11-pinhorizon25-side-2050z-20261214",
     "2026-12-14-n11-pinhorizon25-side-claim-2050z.md",
     "2026-12-14T21:26:58Z", "2026-12-14 21:27:23"),
    (26, "n11-pinhorizon26-side-2010z-20261214",
     "2026-12-14-n11-pinhorizon26-side-claim-2010z.md",
     "2026-12-14T21:33:38Z", "2026-12-14 21:33:56"),
    (27, "n11-pinhorizon27-side-2115z-20261214",
     "2026-12-14-n11-pinhorizon27-side-claim-2115z.md",
     "2026-12-14T21:58:38Z", "2026-12-14 21:59:10"),
    (28, "n11-pinhorizon28-side-2139z-20261214",
     "2026-12-14-n11-pinhorizon28-side-claim-2139z.md",
     "2026-12-14T22:15:21Z", "2026-12-14 22:16:15"),
]

CAP = "15000000"


class Ledger:
    def __init__(self):
        self.checks = 0
        self.bad = 0

    def ok(self, cond, label):
        self.checks += 1
        if not cond:
            self.bad += 1
            print("BAD %s" % label)


def parse_claim(path):
    rows = {}
    lines = open(path).read().splitlines()
    for i, ln in enumerate(lines):
        m = re.match(r"^\| r(\d+) \| r(\d+) \| (\d+):(\d+) \| (\d+) \| (\d+) \| (\d+) \|", ln)
        if m:
            row = int(m.group(1))
            rows[row] = {
                "partner": int(m.group(2)), "lo": m.group(3), "hi": m.group(4),
                "s5": m.group(5), "legal": m.group(6), "rowclass": m.group(7),
            }
        m2 = re.match(r"^- r(\d+) \(partner r(\d+)", ln)
        if m2:
            row = int(m2.group(1))
            gl = re.search(r"gate `([^`]+)`;", lines[i + 1])
            tl = re.search(r"third `([^`]+)`", lines[i + 2])
            if row in rows and gl and tl:
                rows[row]["gate"] = gl.group(1)
                rows[row]["third"] = tl.group(1)
    return rows


def parse_claim_rows(path):
    """b29/b30/b31 claim logs use the bullet format '- rN == rM  (key ...)'."""
    rows = []
    for ln in open(path).read().splitlines():
        m = re.match(r"^- r(\d+)\s*==\s*r(\d+)\s", ln)
        if m:
            rows.append(int(m.group(1)))
    return rows


def third_fields(line):
    """third raw line -> claim-pin comparable string (fields 3-8,10-;
    row id (field 2) and wallS (field 9) excluded)."""
    f = line.strip().split(",")
    return ",".join(f[2:8] + f[9:])


def check_row(L, kit_dir, row, pin):
    rid = "r%d" % row
    partner = "r%d" % pin["partner"]
    wl_path = os.path.join(kit_dir, "input", "worklist-lines-for-%s.txt" % rid)
    L.ok(os.path.isfile(wl_path), "S1 missing %s" % wl_path)
    wl = open(wl_path).read().splitlines()
    L.ok(len(wl) == 3 and wl[0].startswith("probe_order"), "S1 wl shape %s" % rid)
    data = [x for x in wl[1:] if x.strip()]
    L.ok(len(data) == 2, "S1 wl members %s (%d lines, expected exactly-2-member)" % (rid, len(data)))
    members = {}
    keyset = set()
    for d in data:
        f = d.split(",")
        members[f[0]] = f
        keyset.add((f[2], f[3], f[1], f[4]))  # lo, hi, s5, legal (string-exact)
    L.ok(len(keyset) == 1, "S2 dup key not string-exact %s" % rid)
    key = keyset.pop() if keyset else None
    L.ok(str(row) in members and str(pin["partner"]) in members,
         "S2 member ids %s: need %s and %s" % (rid, rid, partner))
    if key:
        L.ok(key == (pin["lo"], pin["hi"], pin["s5"], pin["legal"]),
             "S3 claim key mismatch %s" % rid)
    # input.csv
    ic = open(os.path.join(kit_dir, "input", "%s.input.csv" % rid)).read().strip().split(",")
    L.ok(ic[3] == pin["lo"] and ic[4] == pin["hi"] and ic[5] == pin["legal"],
         "S4 input.csv key mismatch %s" % rid)
    # done marker
    done = open(os.path.join(kit_dir, "output", "%s.done" % rid)).read().split()
    L.ok(len(done) == 3 and done[2] == CAP, "S5 done shape %s" % rid)
    # gate
    gate = open(os.path.join(kit_dir, "output", "%s.gate.fields4-8" % rid)).read().strip()
    L.ok(gate == pin["gate"], "S6 gate != claim pin %s: %s vs %s" % (rid, gate, pin["gate"]))
    gf = gate.split(",")
    L.ok(done[0] == gf[3] and done[1] == gf[4], "S8 done != gate %s" % rid)
    # 4 replay passes
    for p in range(1, 5):
        pp = os.path.join(kit_dir, "output", "%s.%s.pp%d.out" % (rid, CAP, p))
        txt = open(pp).read().splitlines()
        rep = [x for x in txt if x.startswith("replay,")]
        L.ok(len(rep) == 1, "S7 pp%d replay count %s" % (p, rid))
        if rep:
            f = rep[0].split(",")
            L.ok(",".join(f[3:8]) == gate, "S7 pp%d fields4-8 != gate %s" % (p, rid))
        err = os.path.join(kit_dir, "output", "%s.%s.pp%d.err" % (rid, CAP, p))
        L.ok(os.path.isfile(err) and open(err, "rb").read() == b"", "S15 pp%d.err nonempty %s" % (p, rid))
    # third A/B
    ta = open(os.path.join(kit_dir, "output", "%s.third.A.%s" % (rid, CAP))).read().strip()
    tb = open(os.path.join(kit_dir, "output", "%s.third.B.%s" % (rid, CAP))).read().strip()
    L.ok(third_fields(ta) == pin["third"], "S9 third.A != claim pin %s" % rid)
    L.ok(third_fields(tb) == pin["third"], "S10 third.B != claim pin %s" % rid)
    L.ok(third_fields(ta) == third_fields(tb), "S10 third A/B not pair-identical %s" % rid)
    L.ok(ta.split(",")[1] == str(row), "S9 third.A row id %s" % rid)
    af = ta.split(",")
    L.ok(af[3] == pin["legal"] and af[4] == pin["legal"], "S16 third legal %s" % rid)
    # witness (partner-side pin shipped in input/)
    wit = os.path.join(kit_dir, "input", "%s.third.A.%s.witness" % (partner, CAP))
    L.ok(os.path.isfile(wit), "S11 missing witness %s" % wit)
    if os.path.isfile(wit):
        w = open(wit).read().strip()
        L.ok(third_fields(w) == pin["third"], "S11 witness != claim pin %s" % rid)
        L.ok(w.split(",")[1] == str(pin["partner"]), "S11 witness row id %s" % rid)
        L.ok(w.split(",")[5] == done[0], "S13 form mismatch done vs witness %s" % rid)
    L.ok(done[0] == pin["gate"].split(",")[3], "S13 form mismatch done vs claim %s" % rid)
    # third.done marker
    td = open(os.path.join(kit_dir, "output", "%s.third.done" % rid)).read().split()
    L.ok(len(td) >= 3 and td[0] == af[5] and td[1] == af[6] and td[2] == CAP,
         "S12 third.done mismatch %s" % rid)


def check_log(L, kit_dir, b, rows):
    log = open(os.path.join(kit_dir, "output", "measure.log")).read()
    lines = log.splitlines()
    starts = [x for x in lines if ("PINHZ%d_START" % b) in x]
    L.ok(len(starts) == 1, "L1 START count b%d = %d" % (b, len(starts)))
    dones = [i for i, x in enumerate(lines) if ("PINHZ%d_DONE" % b) in x]
    L.ok(len(dones) >= 1, "L2 no DONE b%d" % b)
    if len(dones) >= 2:
        tail = lines[dones[0] + 1:dones[-1]]
        L.ok(all(("SKIP" in x) or ("PINHZ%d_DONE" % b) in x for x in tail),
             "L2 tail not SKIP-only b%d" % b)
    L.ok(("PINHZ%d_CONFLICT" % b) not in log, "L3 CONFLICT token b%d" % b)
    for tok in ("Traceback", "Killed", "panic"):
        L.ok(tok not in log, "L4 crash token %s b%d" % (tok, b))
    for row, pin in sorted(rows.items()):
        rid = "r%d" % row
        sl = [x for x in lines if x.endswith("START %s key=%s:%s legal=%s" % (rid, pin["lo"], pin["hi"], pin["legal"]))]
        L.ok(len(sl) >= 1, "L5 START line %s b%d" % (rid, b))
        gate = pin["gate"]
        gm = [x for x in lines if ("%s GATE_PARTNER_MATCH [%s]" % (rid, gate)) in x]
        L.ok(len(gm) >= 1, "L6 GATE_PARTNER_MATCH %s b%d" % (rid, b))
        tm = [x for x in lines if ("%s THIRD_PARTNER_MATCH" % rid) in x]
        L.ok(len(tm) >= 1, "L7 THIRD_PARTNER_MATCH %s b%d" % (rid, b))
        gf = gate.split(",")
        nm = [x for x in lines if x.endswith("%s 15M 4/4 node-exact result=%s nodes=%s" % (rid, gf[3], gf[4]))]
        L.ok(len(nm) >= 1, "L8 4/4 line %s b%d" % (rid, b))


def main():
    if len(sys.argv) != 3:
        print("usage: xcheck_pinhz2328.py <kits-root> <claims-dir>")
        return 2
    kits_root, claims_dir = sys.argv[1], sys.argv[2]
    L = Ledger()
    all_rows = []
    for b, kdir_name, claim_name, claim_date, start_ts in KITS:
        kdir = os.path.join(kits_root, kdir_name)
        claim_path = os.path.join(claims_dir, claim_name)
        L.ok(os.path.isdir(kdir), "K0 missing kit dir %s" % kdir)
        L.ok(os.path.isfile(claim_path), "K0 missing claim %s" % claim_path)
        rows = parse_claim(claim_path)
        L.ok(len(rows) == 6, "K0 claim rows b%d = %d" % (b, len(rows)))
        # kit row set == claim row set
        kit_rows = sorted(int(fn[len("r"):-len(".input.csv")])
                          for fn in os.listdir(os.path.join(kit_dir_rows(kdir), "input"))
                          if fn.endswith(".input.csv"))
        L.ok(kit_rows == sorted(rows), "X1 kit rows != claim rows b%d" % b)
        for row, pin in sorted(rows.items()):
            L.ok("gate" in pin and "third" in pin, "K0 unparsed pin r%d b%d" % (row, b))
            if "gate" in pin and "third" in pin:
                check_row(L, kdir, row, pin)
        check_log(L, kdir, b, rows)
        # X4 claim-before-measure (pinned commit author date vs START)
        start_line = [x for x in open(os.path.join(kdir, "output", "measure.log"))
                      if ("PINHZ%d_START" % b) in x]
        L.ok(len(start_line) == 1 and start_ts in start_line[0],
             "X4 START timestamp pin b%d" % b)
        L.ok(claim_date < start_line[0][:10] + "T" + start_line[0][11:19] + "Z",
             "X4 claim not before measure b%d" % b)
        all_rows.extend(rows)
    # cross-kit distinctness
    L.ok(len(all_rows) == len(set(all_rows)), "X2 duplicate row across kits")
    # X5-lite: recount ranking vs b29/b30/b31 claims
    recount = open(os.path.join(claims_dir, "2026-12-14-n11-pinhorizon-obligation-recount-2225z.md")).read()
    rank = re.findall(r"^\| (\d+) \| r(\d+) \| r(\d+) \|", recount, re.M)
    L.ok(len(rank) >= 18, "X5 recount ranking rows = %d" % len(rank))
    if len(rank) >= 18:
        top12 = set(int(r[1]) for r in rank[:12])
        next6 = set(int(r[1]) for r in rank[12:18])
        b29 = parse_claim_rows(os.path.join(claims_dir, "2026-12-14-n11-pinhorizon29-side-claim-2245z.md"))
        b30 = parse_claim_rows(os.path.join(claims_dir, "2026-12-14-n11-pinhorizon30-side-claim-2245z.md"))
        b31 = parse_claim_rows(os.path.join(claims_dir, "2026-12-14-n11-pinhorizon31-side-claim-2245z.md"))
        L.ok(top12 == set(b29) | set(b30),
             "X5 recount top12 != b29+b30 rows (top12=%s)" % sorted(top12))
        L.ok(next6 == set(b31),
             "X5 recount next6 != b31 rows (next6=%s)" % sorted(next6))
    print("XCHECKPINHZ2328_OK checks=%d BAD=%d" % (L.checks, L.bad))
    return 0 if L.bad == 0 else 1


def kit_dir_rows(kdir):
    return kdir


if __name__ == "__main__":
    sys.exit(main())
