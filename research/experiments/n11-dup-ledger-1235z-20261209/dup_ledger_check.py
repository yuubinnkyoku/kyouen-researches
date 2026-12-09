#!/usr/bin/env python3
"""dup_ledger_check.py -- consolidated third-party audit of ALL pinned dup-key
obligations across the 14165 and 14170 lanes (2026-12-09).

Single rolling audit: re-verifies every dup obligation from the lane raws in
one pass. Rows not yet reached by a driver report PENDING (not a failure).
Any result-code deviation = WIN/LOSS conflict -> CONFLICT (exit 1).
Any node-count deviation vs a pinned expectation -> CONFLICT (exit 1).
Structural checks for every reached row: gate pp replays node-identical per
budget and consistent with .done; third A/B node-identical (wall excluded);
.third.done consistent with the max-cap A run.

Expectations are double-entered: hardcoded in LEDGER below AND re-checked
against the lane's dup-partner-predictions.txt pin file where the pin file
carries them (provenance check). The r5853 reverse expectation follows the
owner's reverse prereg 41902921 (r5964 measured first: gate
"2 28217209 30000000", in-lane third "0 30000001 30000000 indef").

11x11 UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication chain-owner only.
"""
import glob
import os
import sys

K = "/home/user/knowledge/kyouen-research"
LANES = {
    "14165": os.path.join(K, "_n11-176th-class14165-lane"),
    "14170": os.path.join(K, "_n11-178th-class14170-lane"),
}

# (lane, row, partner, expect_gate, expect_third_or_None, pin_file_carries_it, note)
LEDGER = [
    ("14165", "r5813", "r1285", "2 5379289 15000000",
     "2 6200989 15000000 pair-identical", True,
     "verified-before-pin; pin file records actual gate+third"),
    ("14165", "r5830", "r588", "2 4227341 15000000", None, True,
     "gate-only partner (no third obligation; in-lane third exists)"),
    ("14165", "r5838", "r641", "2 4302131 15000000", None, True,
     "gate-only partner (no third obligation; in-lane third exists)"),
    ("14165", "r5844", "r5791", "1 14107041 15000000",
     "1 16848100 30000000 pair-identical", True, ""),
    ("14165", "r5850", "r5906", "2 11864790 15000000",
     "2 13945250 15000000 pair-identical", True, ""),
    ("14165", "r5851", "r2775", "1 5114744 15000000",
     "1 5988723 15000000 pair-identical", True, ""),
    ("14165", "r5853", "r5964", "2 28217209 30000000",
     "0 30000001 30000000 indef", False,
     "reverse obligation per owner reverse prereg 41902921 (r5964 measured first)"),
    ("14170", "r5960", "r5794", "2 11227634 15000000",
     "2 13241289 15000000 pair-identical", True, ""),
    ("14170", "r5964", "r5853", "2 28217209 30000000",
     "0 30000001 30000000 indef", False,
     "measured-first side; third later closed at 60M by r5964 battery (LOSS(2) @33,381,208)"),
    ("14170", "r5967", "r5910", "2 14766033 15000000",
     "2 17614366 30000000 pair-identical", True, ""),
    ("14170", "r5969", "r2779", "2 7147849 15000000",
     "2 8417208 15000000 pair-identical", True, ""),
]

ok = bad = confirmed = pending = 0


def check(name, cond, detail=""):
    global ok, bad
    if cond:
        ok += 1
        print("OK   %s %s" % (name, detail))
    else:
        bad += 1
        print("BAD  %s %s" % (name, detail))


def read_done(out, name):
    p = os.path.join(out, name)
    if not os.path.exists(p):
        return None
    return open(p).read().strip()


def gate_replays(out, row):
    """all replay lines across pp files: list of field-lists."""
    res = []
    for p in sorted(glob.glob(os.path.join(out, row + ".*.pp*.out"))):
        for ln in open(p):
            if ln.startswith("replay,"):
                res.append(ln.strip().split(","))
    return res


def third_runs(out, row):
    """{cap: {"A": fields, "B": fields}} from r{row}.third.{A,B}.{cap} files."""
    res = {}
    for p in sorted(glob.glob(os.path.join(out, row + ".third.*"))):
        b = os.path.basename(p)
        if b.startswith(row + ".third.done"):
            continue
        parts = b.split(".")
        who, cap = parts[2], parts[3]
        for ln in open(p):
            if ln.startswith("third,"):
                res.setdefault(int(cap), {})[who] = ln.strip().split(",")
    return res


for lane, row, partner, eg, et, pinned, note in LEDGER:
    out = os.path.join(LANES[lane], "output")
    print("-- %s %s == %s %s" % (lane, row, partner, note))
    # provenance: pin file must carry the expectation when claimed
    if pinned:
        pt = open(os.path.join(out, "dup-partner-predictions.txt")).read()
        # PINNED PREDICTIONS section quotes expectations; the VERIFIED ALREADY
        # section (r5813) writes them unquoted ("predicted X" / "row.done = X").
        check("P.%s.%s-pin-gate" % (lane, row),
              ('"%s"' % eg) in pt or ('predicted %s' % eg) in pt, repr(eg))
        if et is not None:
            check("P.%s.%s-pin-third" % (lane, row),
                  ('"%s"' % et) in pt or ('%s.third.done = %s' % (row, et)) in pt, repr(et))
        check("P.%s.%s-pin-claims-%s" % (lane, row, partner),
              ("%s == %s" % (row, partner)) in pt)
    gd = read_done(out, row + ".done")
    td = read_done(out, row + ".third.done")
    if gd is None:
        print("PENDING %s %s (driver has not reached this row)" % (lane, row))
        pending += 1
        continue
    # gate byte-exact vs expectation
    check("C.%s.%s-gate-vs-expectation" % (lane, row), gd == eg,
          "actual %r expect %r" % (gd, eg))
    # structural: gate replays node-identical per budget, consistent with .done
    reps = gate_replays(out, row)
    check("S.%s.%s-gate-replays-present" % (lane, row), len(reps) >= 1, "n=%d" % len(reps))
    byb = {}
    for fl in reps:
        byb.setdefault(fl[5], []).append(fl)
    maxb = max(byb) if byb else None
    if maxb is not None:
        grp = byb[maxb]
        ni = len(set(",".join(fl[3:8]) for fl in grp)) == 1
        check("S.%s.%s-gate-node-identical@max" % (lane, row), ni,
              "budget=%s n=%d" % (maxb, len(grp)))
        f0 = grp[0]
        check("S.%s.%s-gate-done-consistent" % (lane, row),
              gd == "%s %s %s" % (f0[6], f0[7], maxb),
              "done=%r vs replay %s %s %s" % (gd, f0[6], f0[7], maxb))
    # third
    tr = third_runs(out, row)
    if td is None and not tr:
        print("note  %s %s no third yet (gate-only row so far)" % (lane, row))
    else:
        if et is not None and td is not None:
            check("C.%s.%s-third-vs-expectation" % (lane, row), td == et,
                  "actual %r expect %r" % (td, et))
        if tr:
            cap = max(tr)
            a = tr[cap].get("A")
            b = tr[cap].get("B")
            if a is not None and b is not None:
                check("S.%s.%s-third-AB-node-identical" % (lane, row),
                      ",".join(a[0:8] + a[9:]) == ",".join(b[0:8] + b[9:]),
                      "cap=%d" % cap)
            if a is not None and td is not None:
                want = "%s %s %d" % (a[5], a[6], cap)
                check("S.%s.%s-third-done-consistent" % (lane, row),
                      td == want or td == want + " pair-identical" or td == want + " indef",
                      "done=%r vs A %s" % (td, want))
            # two-impl agreement when both decisive
            if a is not None and a[5] in ("1", "2") and maxb is not None:
                check("C.%s.%s-two-impl-agreement" % (lane, row),
                      a[5] == grp[0][6] if grp else False,
                      "gate=%s third=%s" % (grp[0][6] if grp else "?", a[5]))
    confirmed += 1

print("LEDGER_CONFIRMED=%d PENDING=%d OK=%d BAD=%d" % (confirmed, pending, ok, bad))
print("WIN/LOSS conflicts: %d ; node-exact violations: %d (see BAD lines)"
      % (bad, bad))
print("11x11 empty board: UNKNOWN; verdicts NOT consumed; WIN/LOSS adjudication is chain-owner only")
sys.exit(0 if bad == 0 else 1)
