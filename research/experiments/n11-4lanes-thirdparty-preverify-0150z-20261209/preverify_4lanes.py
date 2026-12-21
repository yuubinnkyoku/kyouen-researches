#!/usr/bin/env python3
"""preverify_4lanes.py -- third-party read-only inflight preverify of the four
closeout-queue lanes 14161 / 14168 / 14170 / 14171 (mounts:
_n11-220th-class14161-lane, _n11-177th-class14168-lane,
_n11-178th-class14170-lane, _n11-218th-class14171-lane), snapshot-bounded.

NOT the lane owner; nothing is written to any lane dir. The four lane drivers
are live (reclaim 04f5c9e1 lineage, relaunched 00:41:49-54Z); this preverify
snapshots each output dir listing first and verifies only files present in the
snapshot, following the third-party inflight-preverify precedents (ad398fa2,
8da547d8, 3abfc488, c146fa4d).

Checks (exit 0 iff PREVERIFY_BAD == 0):
  S1  snapshot per lane: sorted (name, size) listing of the output dir
  S2  worklist: pinned probe-worklist sha; per-lane row range / serving class;
      done rows subset of worklist; dupkey partner scan (whole worklist)
  S3  gate rows: .done verdict re-derived from 4/4 pp replays at the done cap
      (result+nodes node-exact, key/legal vs worklist)
  S4  third rows: .third.done re-derived from A/B raws (pair node-identity,
      fields 1-9,11- i.e. wall excluded), verdict/nodes vs third.done marker;
      INDET rows verified as A-side runlimit:cap raws
  S5  two-impl: third verdict == gate verdict on every resolved-third row
  S6  sha256 of every file read (verification manifest)
  S7  lane log: START lines' key/legal agree with worklist
  S8  k18cal markers + .err files all 0 bytes
  X1  cross-lane dupkey pairs measured inside the 4 lanes: node-exact
      (gate result+nodes; third too when both sides resolved)
  X2  external anchors re-derived from partner-lane primary raws:
      12857 lane (r1272/r1275/r1278/r1280, gate+third) and 143rd gate lane
      (r583/r585/r593/r597/r636/r638/r646/r649, gate)

Epistemic state: 11x11 UNKNOWN; classes 14161/14168/14170/14171 UNKNOWN;
verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication
chain-owner only. nodes/wall_s are df-pn bookkeeping, not win/loss distance.
"""
import hashlib
import os
import re
import sys
from collections import Counter

KJ = "/home/user/knowledge/kyouen-research"
WORKLIST = os.path.join(KJ, "_n11-220th-class14161-lane", "input", "probe-worklist.csv")
WL_SHA = "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa"
LANES = [
    ("14161", "_n11-220th-class14161-lane", "lane14161.log", 5738, 5795, "14161"),
    ("14168", "_n11-177th-class14168-lane", "lane14168.log", 5854, 5911, "14168"),
    ("14170", "_n11-178th-class14170-lane", "lane14170.log", 5912, 5969, "14170"),
    ("14171", "_n11-218th-class14171-lane", "lane14171.log", 2724, 2779, "14171"),
]
PARTNER_DIRS = {
    "12857": os.path.join(KJ, "_n11-164th-class12857-lane", "output"),
    "143rd": os.path.join(KJ, "_n11-143rd-gate-lane", "output"),
}
BAD = 0
N_OK = 0
HASHES = []


def ok(tag, msg):
    global N_OK
    N_OK += 1
    print(f"{tag} ok: {msg}")


def fail(tag, msg):
    global BAD
    BAD += 1
    print(f"{tag} FAIL: {msg}")


def sha(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def rd(p):
    HASHES.append((os.path.basename(p), sha(p)))
    with open(p, "r", errors="replace") as f:
        return f.read()


# ---------------- worklist ----------------
if sha(WORKLIST) == WL_SHA:
    ok("S2", f"probe worklist sha256 == pinned {WL_SHA[:16]}...")
else:
    fail("S2", "worklist sha mismatch")
WL = {}
for ln in rd(WORKLIST).splitlines():
    f = ln.split(",")
    if len(f) >= 6:
        WL[f[0]] = f
keyrows = {}
for r, f in WL.items():
    keyrows.setdefault((f[2], f[3]), []).append(r)


def gate_of(outdir, row, snap=None):
    """Re-derive gate verdict of a done row from 4/4 pp raws. Returns (v, nodes, cap) or None."""
    dp = os.path.join(outdir, f"r{row}.done")
    if not os.path.exists(dp):
        return None
    d = open(dp).read().split()
    v, nodes, cap = d[0], d[1], d[2]
    rnodes = set()
    for pp in (1, 2, 3, 4):
        fn = os.path.join(outdir, f"r{row}.{cap}.pp{pp}.out")
        if not os.path.exists(fn):
            return None
        reps = [ln for ln in open(fn, errors="replace").read().splitlines() if ln.startswith("replay,")]
        if len(reps) != 1:
            return None
        f = reps[0].split(",")
        if f[6] != v or f[7] != nodes:
            return None
        rnodes.add(f[7])
    if rnodes != {nodes}:
        return None
    return (v, nodes, cap)


def third_of(outdir, row):
    """Re-derive third verdict from A/B raws. Returns (v, nodes, cap, marker) or None if unresolved."""
    tp = os.path.join(outdir, f"r{row}.third.done")
    if not os.path.exists(tp):
        return None
    d = open(tp).read().split()
    tv, tnodes, tcap = d[0], d[1], d[2]
    marker = d[3] if len(d) > 3 else ""
    if tv == "0":
        return ("0", tnodes, tcap, marker)
    fa = os.path.join(outdir, f"r{row}.third.A.{tcap}")
    fb = os.path.join(outdir, f"r{row}.third.B.{tcap}")
    if not (os.path.exists(fa) and os.path.exists(fb)):
        return None
    a = open(fa, errors="replace").read().strip().split(",")
    b = open(fb, errors="replace").read().strip().split(",")
    na = ",".join(a[0:8] + a[9:])
    nb = ",".join(b[0:8] + b[9:])
    if na != nb or a[5] != tv or a[6] != tnodes or a[11] != "clean":
        return None
    return (tv, tnodes, tcap, marker)


lane_state = {}
for name, d, logf, rlo, rhi, cls in LANES:
    print(f"\n================ lane {name} (rows {rlo}-{rhi}) ================")
    LANE = os.path.join(KJ, d, "output")
    snap = {}
    for e in sorted(os.listdir(LANE)):
        st = os.stat(os.path.join(LANE, e))
        snap[e] = st.st_size
    gate_rows = sorted(int(e[1:-5]) for e in snap
                       if e.endswith(".done") and not e.endswith(".third.done") and e.startswith("r"))
    third_rows = sorted(int(e.split(".")[0][1:]) for e in snap
                        if e.endswith(".third.done") and e.startswith("r"))
    ok("S1", f"snapshot: {len(snap)} files; {len(gate_rows)} gate-done, {len(third_rows)} third-done rows")
    notwl = [r for r in gate_rows + third_rows if str(r) not in WL]
    if notwl:
        fail("S2", f"done rows not in worklist: {notwl}")
    else:
        ok("S2", f"all {len(gate_rows) + len(third_rows)} done rows are pinned worklist rows")
    cls_rows = [r for r, f in WL.items() if f[5] == cls]
    ok("S2", f"class-{cls} worklist rows: {len(cls_rows)}; range check "
             f"{all(rlo <= int(r) <= rhi for r in cls_rows)}")

    gate_verdicts = {}
    for row in gate_rows:
        d_ = rd(os.path.join(LANE, f"r{row}.done")).split()
        v, nodes, cap = d_[0], d_[1], d_[2]
        gate_verdicts[row] = (v, nodes, cap)
        wl = WL[str(row)]
        nrep = 0
        rnodes = set()
        res_bad = []
        for pp in (1, 2, 3, 4):
            fn = f"r{row}.{cap}.pp{pp}.out"
            if fn not in snap:
                res_bad.append(f"missing {fn}")
                continue
            reps = [ln for ln in rd(os.path.join(LANE, fn)).splitlines() if ln.startswith("replay,")]
            if len(reps) != 1:
                res_bad.append(f"{fn}: {len(reps)} replay lines")
                continue
            f = reps[0].split(",")
            nrep += 1
            rnodes.add(f[7])
            if f[6] != v or f[7] != nodes:
                res_bad.append(f"{fn}: {f[6]}/{f[7]} != {v}/{nodes}")
            if f[3] != wl[4] or f[9] != wl[2] or f[10] != wl[3]:
                res_bad.append(f"{fn}: key/legal {f[9]}:{f[10]}/{f[3]} vs wl {wl[2]}:{wl[3]}/{wl[4]}")
            if f[5] != cap:
                res_bad.append(f"{fn}: budget {f[5]} != {cap}")
        if nrep == 4 and not res_bad and rnodes == {nodes}:
            ok("S3", f"r{row} gate {v} @ {nodes} @ {cap}: 4/4 pp node-exact, key/legal == worklist")
        else:
            fail("S3", f"r{row} gate problems: {res_bad} nrep={nrep}")

    third_verdicts = {}
    for row in third_rows:
        td = rd(os.path.join(LANE, f"r{row}.third.done")).split()
        tv, tnodes, tcap = td[0], td[1], td[2]
        marker = td[3] if len(td) > 3 else ""
        third_verdicts[row] = (tv, tnodes, tcap, marker)
        wl = WL[str(row)]
        if tv == "0":
            acaps = sorted(int(e.split(".")[-1]) for e in snap if e.startswith(f"r{row}.third.A."))
            bad = []
            for c in acaps:
                fn = f"r{row}.third.A.{c}"
                f = rd(os.path.join(LANE, fn)).strip().split(",")
                if f[5] != "0" or f[6] != str(int(c) + 1) or f[11] != "runlimit:cap":
                    bad.append(f"{fn}: {f[5]}/{f[6]}/{f[11]}")
                if f[9] != wl[2] or f[10] != wl[3] or f[3] != wl[4]:
                    bad.append(f"{fn}: facts {f[9]}:{f[10]}/{f[3]}")
            if bad:
                fail("S4", f"r{row} INDET raw problems: {bad}")
            else:
                ok("S4", f"r{row} third INDET: A-side runlimit:cap at caps {acaps} (external battery "
                         f"status disclosed in kit README)")
            continue
        fnA = f"r{row}.third.A.{tcap}"
        fnB = f"r{row}.third.B.{tcap}"
        if fnA not in snap or fnB not in snap:
            fail("S4", f"r{row}: missing {fnA}/{fnB} in snapshot")
            continue
        a = rd(os.path.join(LANE, fnA)).strip().split(",")
        b = rd(os.path.join(LANE, fnB)).strip().split(",")
        na = ",".join(a[0:8] + a[9:])
        nb = ",".join(b[0:8] + b[9:])
        bad = []
        if na != nb:
            bad.append("pair mismatch")
        if a[5] != tv or a[6] != tnodes:
            bad.append(f"raw {a[5]}/{a[6]} vs third.done {tv}/{tnodes}")
        if a[11] != "clean":
            bad.append(f"status {a[11]}")
        if a[9] != wl[2] or a[10] != wl[3] or a[3] != wl[4] or a[4] != wl[4]:
            bad.append("facts vs worklist")
        if int(tnodes) >= int(tcap):
            bad.append(f"nodes {tnodes} >= cap {tcap}")
        if marker != "pair-identical":
            bad.append(f"marker {marker!r}")
        if bad:
            fail("S4", f"r{row} third problems: {bad}")
        else:
            ok("S4", f"r{row} third {tv} @ {tnodes} @ {tcap}: A/B node-identical (wall excluded), "
                     f"facts == worklist")

    n_two = 0
    for row, (tv, tnodes, tcap, marker) in sorted(third_verdicts.items()):
        if tv == "0":
            continue
        gv_, gnodes, gcap = gate_verdicts[row]
        if tv == gv_:
            n_two += 1
        else:
            fail("S5", f"r{row} TWO-IMPL CONFLICT: gate {gv_} vs third {tv}")
    res_third = [r for r, (tv, _, _, _) in third_verdicts.items() if tv != "0"]
    indet = sorted(r for r, (tv, _, _, _) in third_verdicts.items() if tv == "0")
    ok("S5", f"two-impl agreement {n_two}/{len(res_third)} resolved-third rows; third-INDET rows: {indet}")

    log = rd(os.path.join(LANE, logf))
    nstart = 0
    bad = []
    for m in re.finditer(r"START r(\d+) key=(\d+):(\d+) legal=(\d+)", log):
        row, lo, hi, legal = m.group(1), m.group(2), m.group(3), m.group(4)
        if row in WL:
            nstart += 1
            f = WL[row]
            if f[2] != lo or f[3] != hi or f[4] != legal:
                bad.append(f"r{row}: log {lo}:{hi}/{legal} vs wl {f[2]}:{f[3]}/{f[4]}")
    if bad:
        fail("S7", f"lane log START vs worklist: {bad[:5]}")
    else:
        ok("S7", f"lane log: {nstart} START lines for worklist rows, all key/legal agree")

    # S8: k18cal + err files
    k = rd(os.path.join(LANE, "k18cal.pp1.out"))
    k2 = rd(os.path.join(LANE, "k18cal.pp2.out"))
    c1 = [ln for ln in k.splitlines() if ln.startswith("replay,")][0].split(",")[3:8]
    c2 = [ln for ln in k2.splitlines() if ln.startswith("replay,")][0].split(",")[3:8]
    kt = rd(os.path.join(LANE, "k18cal.third.txt")).strip()
    if c1 == ["88", "0", "15000000", "2", "2794769"] and c1 == c2 and kt.startswith("third,k18cal,5,88,88,2,3206199,1825665"):
        ok("S8", "k18cal gate x2 + third prefix pinned values")
    else:
        fail("S8", f"k18cal mismatch: {c1} {c2} {kt[:40]}")
    nonzero_err = [e for e in snap if e.endswith(".err") and snap[e] > 0]
    if nonzero_err:
        fail("S8", f"non-zero .err files: {nonzero_err[:5]}")
    else:
        ok("S8", f"all {sum(1 for e in snap if e.endswith('.err'))} .err files 0 bytes")

    inflight = sorted(set(int(m.group(1)) for e in snap
                          for m in [re.match(r"^r(\d+)\.", e)] if m
                          if int(m.group(1)) not in gate_rows))
    pending = [r for r in range(rlo, rhi + 1) if r not in gate_verdicts]
    gw = sum(1 for v, _, _ in gate_verdicts.values() if v == "1")
    gl = sum(1 for v, _, _ in gate_verdicts.values() if v == "2")
    gi = sum(1 for v, _, _ in gate_verdicts.values() if v == "0")
    print(f"INFO lane {name}: measured {len(gate_verdicts)} = {gw}W/{gl}L/{gi}I; "
          f"two-impl {n_two}; third-INDET {indet}; in-flight {inflight}; "
          f"pending {pending}")
    lane_state[name] = dict(gate=gate_verdicts, third=third_verdicts, outdir=LANE)

# ---------------- X1: cross-lane dupkey pairs inside the 4 lanes ----------------
print("\n================ X1 cross-lane dupkey (inside the 4 lanes) ================")
allrows = {}
for name, st in lane_state.items():
    for r, (v, nodes, cap) in st["gate"].items():
        allrows[r] = (name, v, nodes, cap)
checked = 0
for r, (name, v, nodes, cap) in sorted(allrows.items()):
    wl = WL[str(r)]
    partners = [p for p in keyrows[(wl[2], wl[3])] if p != str(r)]
    for p in partners:
        pi = int(p)
        if pi in allrows:
            pname, pv, pnodes, pcap = allrows[pi]
            if pi < r:
                continue
            checked += 1
            if (v, nodes) == (pv, pnodes):
                ok("X1", f"r{r} ({name}) == r{pi} ({pname}): gate {v} @ {nodes} node-exact BOTH SIDES MEASURED")
            else:
                fail("X1", f"r{r} ({name}) {v}@{nodes} vs r{pi} ({pname}) {pv}@{pnodes}: NODE MISMATCH")
            t1 = lane_state[name]["third"].get(r)
            t2 = lane_state[pname]["third"].get(pi)
            if t1 and t2 and t1[0] != "0" and t2[0] != "0":
                if (t1[0], t1[1]) == (t2[0], t2[1]):
                    ok("X1", f"r{r}/r{pi} third {t1[0]} @ {t1[1]} node-exact both sides")
                else:
                    fail("X1", f"r{r}/r{pi} third mismatch {t1} vs {t2}")
if checked == 0:
    ok("X1", "no cross-lane dupkey pair has both sides measured yet")

# ---------------- X2: external anchors ----------------
print("\n================ X2 external anchor re-derivation ================")
ANCHORS = [
    ("14161", 5755, "12857", 1272), ("14168", 5871, "12857", 1275),
    ("14170", 5929, "12857", 1278), ("14171", 2742, "12857", 1280),
    ("14161", 5772, "143rd", 583), ("14171", 2759, "143rd", 585),
    ("14161", 5779, "143rd", 636), ("14171", 2766, "143rd", 638),
    ("14168", 5889, "143rd", 593), ("14168", 5896, "143rd", 646),
    ("14170", 5947, "143rd", 597), ("14170", 5954, "143rd", 649),
]
for lane, row, pdir, prow in ANCHORS:
    g1 = lane_state[lane]["gate"].get(row)
    g2 = gate_of(PARTNER_DIRS[pdir], prow)
    if g1 is None:
        print(f"X2 note: r{row} ({lane}) not yet measured; obligation stands")
        continue
    if g2 is None:
        fail("X2", f"partner r{prow} raws not re-derivable in {pdir}")
        continue
    if (g1[0], g1[1]) == (g2[0], g2[1]):
        ok("X2", f"r{row} ({lane}) gate {g1[0]} @ {g1[1]} == r{prow} ({pdir}) anchor node-exact")
    else:
        fail("X2", f"r{row} ({lane}) gate {g1} vs r{prow} ({pdir}) anchor {g2}: MISMATCH")
    t1 = lane_state[lane]["third"].get(row)
    t2 = third_of(PARTNER_DIRS[pdir], prow)
    if t1 and t2 and t1[0] != "0" and t2[0] != "0":
        if (t1[0], t1[1]) == (t2[0], t2[1]):
            ok("X2", f"r{row}/r{prow} third {t1[0]} @ {t1[1]} node-exact (dup group CLOSED)")
        else:
            fail("X2", f"r{row}/r{prow} third mismatch {t1} vs {t2}")
    elif t1 and t1[0] != "0":
        print(f"X2 note: r{row} third {t1[0]} @ {t1[1]} measured; partner r{prow} third "
              f"{'INDET' if t2 and t2[0] == '0' else 'not present'} -> this side adds the key's "
              f"first decisive third measurement")

# ---------------- summary ----------------
print("\n================ summary ================")
tot_g = tot_w = tot_l = tot_i = tot_two = 0
for name, st in lane_state.items():
    g = st["gate"]
    w = sum(1 for v, _, _ in g.values() if v == "1")
    l = sum(1 for v, _, _ in g.values() if v == "2")
    i = sum(1 for v, _, _ in g.values() if v == "0")
    ntwo = sum(1 for r, (tv, _, _, _) in st["third"].items()
               if tv != "0" and r in g and tv == g[r][0])
    tot_g += len(g); tot_w += w; tot_l += l; tot_i += i; tot_two += ntwo
    print(f"lane {name}: {len(g)} measured = {w}W/{l}L/{i}I, two-impl {ntwo}")
print(f"TOTAL: {tot_g} measured rows = {tot_w}W/{tot_l}L/{tot_i}I; two-impl {tot_two}")
print(f"S6 files read and hashed: {len(HASHES)}")
print(f"PREVERIFY_OK={N_OK} PREVERIFY_BAD={BAD}")

here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "hashes-manifest.txt"), "w") as f:
    for name, h in HASHES:
        f.write(f"{h}  {name}\n")
sys.exit(0 if BAD == 0 else 1)
