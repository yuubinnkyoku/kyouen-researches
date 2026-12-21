#!/usr/bin/env python3
"""Independent verifier for the 19299 -> 20417/20423/20418 OB-d value-pin
registration (r6838/r6837/r6832 measured in the 19299 lane; pins obligated for
r6876/r6936/r8232 by the staged 20417/20423 README "measured elsewhere first"
clauses).

Verifies from primary raws only (no verdicts consumed, no chain-owner
artifact trusted beyond byte comparison):
  1. r6832 / r6837 / r6838 (19299 lane): gate 4/4 node-exact on replay
     fields 4-8 (1-indexed: legal,is_or,budget,result,nodes) plus id/stones
     and key echo; .done marker; third-impl A/B pair-identical on fields
     1-8,10- (1-indexed; wall_s excluded); gate/third result codes agree
     and are decisive (not INDET); third.done marker.
  2. Worklist cross-check (pinned probe-worklist.csv, sha256 202992f5...):
     rows 6832/6837/6838 (serving_class 19299) and 8232/6936/6876
     (serving_class 20418/20423/20417) share identical s5_index/lo/hi/legal,
     and each matches the key/legal echoed in the raws.
  3. Registers the pin values for r6876 (20417), r6936 (20423), r8232 (20418).

Modes:
  self-contained : --input-dir (default: ../input relative to this script).
                   The 3.7MB probe-worklist.csv is NOT shipped in the kit;
                   if absent, worklist cross-checks are SKIPPED (noted, not
                   BAD). Pass --worklist to run them against any copy.
  live-mount     : --lane-output-dir <.../output> --worklist <probe-worklist.csv>

Exit 0 iff VERIFY_BAD == 0. Deterministic: two runs on identical inputs
produce byte-identical stdout.
"""
import argparse
import hashlib
import os
import sys

NODES = 15000000
# row -> (legal, key_lo, key_hi, gate_res, gate_nodes, third_res, third_nodes)
EXPECT = {
    6832: (100, "1153062242095203328", "67633152", 2, 5752841, 2, 6767729),
    6837: (98, "1152921643119542272", "67109376", 2, 5494263, 2, 6297139),
    6838: (100, "1152921643119542272", "66048", 2, 5873953, 2, 6805505),
}
# OB-d duplicate rows: same s5_index/lo/hi/legal in the shared worklist
PARTNERS = {6832: 8232, 6837: 6936, 6838: 6876}
PARTNER_LANE = {8232: 20418, 6936: 20423, 6876: 20417}
WORKLIST_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"

VERIFY_OK = 0
VERIFY_BAD = 0


def ok(msg):
    global VERIFY_OK
    VERIFY_OK += 1
    print("VERIFY_OK " + msg)


def bad(msg):
    global VERIFY_BAD
    VERIFY_BAD += 1
    print("VERIFY_BAD " + msg)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def read_stripped(path):
    with open(path) as f:
        return f.read().strip()


def check_row(row, indir):
    legal, klo, khi, gres, gnodes, tres, tnodes = EXPECT[row]
    tag = "r%d" % row
    # --- gate: 4/4 node-exact ---
    lines = []
    for pp in (1, 2, 3, 4):
        p = os.path.join(indir, "%s.%d.pp%d.out" % (tag, NODES, pp))
        if not os.path.exists(p):
            bad("%s pp%d missing" % (tag, pp))
            return
        rl = None
        with open(p) as f:
            for line in f:
                line = line.rstrip("\n")
                if line.startswith("replay,"):
                    rl = line
        if rl is None:
            bad("%s pp%d has no replay line" % (tag, pp))
            return
        lines.append(rl.split(","))
    # fields (0-indexed): 0 replay,1 id,2 stones,3 legal,4 is_or,5 budget,
    # 6 result,7 nodes,8 wall_s,9 key_lo,10 key_hi
    core = lambda f: f[:8] + f[9:]  # exclude wall_s
    if all(core(l) == core(lines[0]) for l in lines[1:]):
        ok("%s gate 4/4 node-exact legal=%s is_or=%s budget=%s result=%s nodes=%s key=%s:%s" % (
            tag, lines[0][3], lines[0][4], lines[0][5], lines[0][6], lines[0][7],
            lines[0][9], lines[0][10]))
    else:
        bad("%s gate pp replay mismatch (excl wall_s)" % tag)
        return
    f0 = lines[0]
    checks = [
        (f0[3], str(legal), "%s gate legal"),
        (f0[5], str(NODES), "%s gate budget"),
        (f0[6], str(gres), "%s gate result"),
        (f0[7], str(gnodes), "%s gate nodes"),
        (f0[9], klo, "%s gate key_lo"),
        (f0[10], khi, "%s gate key_hi"),
    ]
    allok = True
    for got, want, tmpl in checks:
        if got != want:
            bad((tmpl % tag) + " %s != %s" % (got, want))
            allok = False
    if allok:
        ok("%s gate fields match EXPECT (legal %d, result %d, nodes %d, key %s:%s)" % (
            tag, legal, gres, gnodes, klo, khi))
    # --- gate .done ---
    dp = os.path.join(indir, "%s.done" % tag)
    if os.path.exists(dp):
        want = "%d %d %d" % (gres, gnodes, NODES)
        got = read_stripped(dp)
        if got == want:
            ok("%s done marker %r" % (tag, got))
        else:
            bad("%s done marker %r != %r" % (tag, got, want))
    else:
        bad("%s done marker missing" % tag)
    # --- third A/B pair-identical ---
    ap = os.path.join(indir, "%s.third.A.%d" % (tag, NODES))
    bp = os.path.join(indir, "%s.third.B.%d" % (tag, NODES))
    if not (os.path.exists(ap) and os.path.exists(bp)):
        bad("%s third A/B missing" % tag)
        return
    af = read_stripped(ap).split(",")
    bf = read_stripped(bp).split(",")
    # 1-indexed fields 1-8,10- == 0-indexed [0:8]+[9:]
    if len(af) >= 12 and af[0:8] == bf[0:8] and af[9:] == bf[9:]:
        ok("%s third A/B pair-identical (fields 1-8,10-; wall_s %s vs %s)" % (
            tag, af[8], bf[8]))
    else:
        bad("%s third A/B mismatch" % tag)
        return
    tchecks = [
        (af[0], "third", "%s third impl tag"),
        (af[1], str(row), "%s third id"),
        (af[3], str(legal), "%s third legal"),
        (af[5], str(tres), "%s third result"),
        (af[6], str(tnodes), "%s third nodes"),
        (af[9], klo, "%s third key_lo"),
        (af[10], khi, "%s third key_hi"),
        (af[11], "clean", "%s third clean tag"),
    ]
    allok = True
    for got, want, tmpl in tchecks:
        if got != want:
            bad((tmpl % tag) + " %s != %s" % (got, want))
            allok = False
    if allok:
        ok("%s third fields match EXPECT (result %d, nodes %d, key %s:%s)" % (
            tag, tres, tnodes, klo, khi))
    # --- cross-impl agreement + decisive ---
    if f0[6] == af[5] and f0[6] in ("1", "2"):
        ok("%s cross-impl result agree %s (decisive, not INDET)" % (tag, f0[6]))
    else:
        bad("%s cross-impl result disagree or INDET: gate %s third %s" % (
            tag, f0[6], af[5]))
    # --- third.done ---
    tp = os.path.join(indir, "%s.third.done" % tag)
    if os.path.exists(tp):
        want = "%d %d %d pair-identical" % (tres, tnodes, NODES)
        got = read_stripped(tp)
        if got == want:
            ok("%s third.done marker %r" % (tag, got))
        else:
            bad("%s third.done marker %r != %r" % (tag, got, want))
    else:
        bad("%s third.done marker missing" % tag)


def check_worklist(wl_path):
    if not os.path.exists(wl_path):
        bad("worklist missing %s" % wl_path)
        return
    digest = sha256(wl_path)
    if digest == WORKLIST_SHA:
        ok("worklist sha256 == pinned %s" % WORKLIST_SHA)
    else:
        bad("worklist sha256 %s != pinned %s" % (digest, WORKLIST_SHA))
    rows = {}
    with open(wl_path) as f:
        header = f.readline().strip().split(",")
        for line in f:
            fields = line.rstrip("\n").split(",")
            if len(fields) == len(header):
                rows[fields[0]] = fields
    idx = {name: i for i, name in enumerate(header)}
    for name in ("probe_order", "s5_index", "lo", "hi", "legal", "serving_class"):
        if name not in idx:
            bad("worklist header lacks %r" % name)
            return
    for src, partner in sorted(PARTNERS.items()):
        st, pt = str(src), str(partner)  # worklist rows keyed by probe_order
        if st not in rows or pt not in rows:
            bad("worklist lacks r%s or r%s" % (st, pt))
            continue
        r, p = rows[st], rows[pt]
        same = all(r[idx[n]] == p[idx[n]] for n in ("s5_index", "lo", "hi", "legal"))
        if same:
            ok("r%s == r%s s5_index=%s lo=%s hi=%s legal=%s identical (OB-d duplicate)" % (
                st, pt, r[idx["s5_index"]], r[idx["lo"]], r[idx["hi"]], r[idx["legal"]]))
        else:
            bad("r%s vs r%s not duplicates: %s vs %s" % (
                st, pt,
                [r[idx[n]] for n in ("s5_index", "lo", "hi", "legal")],
                [p[idx[n]] for n in ("s5_index", "lo", "hi", "legal")]))
        legal, klo, khi = EXPECT[src][0], EXPECT[src][1], EXPECT[src][2]
        if r[idx["lo"]] == klo and r[idx["hi"]] == khi and r[idx["legal"]] == str(legal):
            ok("r%s worklist key/legal match raws echo" % st)
        else:
            bad("r%s worklist key/legal %s:%s/%s != EXPECT %s:%s/%d" % (
                st, r[idx["lo"]], r[idx["hi"]], r[idx["legal"]], klo, khi, legal))


def register_pins():
    s5 = {6832: "645311", 6837: "645316", 6838: "645318"}
    for src, partner in sorted(PARTNERS.items()):
        legal, klo, khi, gres, gnodes, tres, tnodes = EXPECT[src]
        lane = PARTNER_LANE[partner]
        ok("PIN r%d (lane %d) := gate '%d %d %d' third '%d %d %d pair-identical' (source r%d, s5_index %s, key %s:%s, legal %d)" % (
            partner, lane, gres, gnodes, NODES, tres, tnodes, NODES, src,
            s5[src], klo, khi, legal))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input-dir", default=None)
    ap.add_argument("--lane-output-dir", default=None)
    ap.add_argument("--worklist", default=None)
    args = ap.parse_args()
    here = os.path.dirname(os.path.abspath(__file__))
    wl_explicit = args.worklist is not None
    if args.lane_output_dir:
        indir = args.lane_output_dir
        wl = args.worklist
        if not wl:
            bad("live-mount mode requires --worklist")
            wl = None
        mode = "live-mount"
    else:
        indir = args.input_dir or os.path.join(here, "..", "input")
        wl = args.worklist or os.path.join(indir, "probe-worklist.csv")
        mode = "self-contained"
    print("MODE " + mode)
    print("INPUT_DIR " + os.path.abspath(indir))
    print("WORKLIST " + os.path.abspath(wl) if wl else "WORKLIST none")
    for row in sorted(EXPECT):
        check_row(row, indir)
    if wl and os.path.exists(wl):
        check_worklist(wl)
    elif wl and wl_explicit:
        bad("worklist explicitly requested but missing: %s" % wl)
    elif wl:
        print("NOTE worklist not present (3.7MB, kit-excluded); "
              "worklist cross-checks skipped -- see live-mount transcript")
    register_pins()
    print("VERIFY_OK=%d VERIFY_BAD=%d" % (VERIFY_OK, VERIFY_BAD))
    if VERIFY_BAD:
        sys.exit(1)


if __name__ == "__main__":
    main()
