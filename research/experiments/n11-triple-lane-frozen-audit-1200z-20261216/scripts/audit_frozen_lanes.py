#!/usr/bin/env python3
"""Frozen-state third-party audit of three n11 lanes (1200z session).

Read-only auditor for the frozen (driver-dead) states of:
  - class-8816 lane  (_n11-184th-class8816-lane,  rows 2612-2667)
  - class-10237 lane (_n11-223rd-class10237-lane, rows 3060-3115)
  - class-8247 lane  (_n11-222nd-class8247-lane,  rows 2556-2611)

All three lane drivers stopped writing at ~11:50-11:51Z on 2026-12-16
(session-container deaths; 24+ min zero-partial-write signatures
observed by the 1200z session before this audit). The lanes are
frozen at capture time (listings in evidence/); completed rows are
immutable under the resume-safe SKIP guards, so this audit remains
valid across later resumes for exactly the file set captured here.

Checks per lane (protocol: gate 4-pass fresh-cold battery @15M,
4/4 INDET -> 30M; third A/B pair at the resolving cap, node-identical
fields 1-8,10-; k18cal calibration pins):
  P  fleet sha256 pins (4)
  Q  queue shape (contiguous, matches facts range)
  F  facts completeness (key/legal per queued row)
  K  k18cal pins (gate 88,0,15000000,2,2794769 x2; third prefix)
  G  per gate-done row: 4/4 pp node-exact fields 4-8, replay_done
     marker, .err empty, done-file consistency, key/legal vs facts,
     escalation provenance (30M-resolved rows must show 15M 4/4 INDET)
  T  per third-done row: A/B pair node-identical fields 1-8,10-,
     third.done consistency, key/legal vs facts, two-impl verdict
     agreement with the gate (WIN/LOSS conflict detection)
  C  contiguity of completed rows from first_row
  D  death signature: partials without replay_done / in-flight rows
  X  cross-lane pin checks (8247 r2558 == 167th r1415; r2560 pin)

Verdicts are NOT consumed; result=1/2 is a per-row engine result,
not a board verdict. 11x11 empty board UNKNOWN.
"""
import hashlib
import os
import sys

MOUNT = sys.argv[1] if len(sys.argv) > 1 else \
    "/home/user/knowledge/kyouen-research"

LANES = [
    ("8816", f"{MOUNT}/_n11-184th-class8816-lane", "rows2612-2667-facts.txt", 2612, 2667, 2633),
    ("10237", f"{MOUNT}/_n11-223rd-class10237-lane", "rows3060-3115-facts.txt", 3060, 3115, 3077),
    ("8247", f"{MOUNT}/_n11-222nd-class8247-lane", "rows2556-2611-facts.txt", 2556, 2611, 2596),
]

PINS = {
    "input/probe-worklist.csv": "202992f5434aeeaa8f35e145b5842d7cf8499413c090c5a9d0b0cd9811fdb0aa",
    "bin/host_bin": "36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28ffed4702b7fb",
    "third/third_impl.js": "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998",
    "input/k18.input.csv": "40a6aa78aa4eb7696b06347057d89e6baea2181a60cc0391759234b88ffb2629",
}

K18_GATE = "88,0,15000000,2,2794769"
K18_THIRD = "third,k18cal,5,88,88,2,3206199,1825665"

# cross-lane pin: 8247 r2558 must equal the 167th-class5160 r1415 battery
R1415_LANE = f"{MOUNT}/_n11-167th-class5160-lane"
R2558_PIN = ("1 4318696 15000000", "1 5010375 15000000 pair-identical")
R2560_PIN = ("1 4220602 15000000", "1 4836443 15000000 pair-identical")

npass = 0
nbad = 0


def check(cond, label, detail=""):
    global npass, nbad
    if cond:
        npass += 1
    else:
        nbad += 1
        print(f"BAD {label} {detail}")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read(path):
    with open(path, "r", errors="replace") as f:
        return f.read()


def replay_fields(ppout):
    """fields 4-8 of the ^replay, line, or None."""
    for line in read(ppout).splitlines():
        if line.startswith("replay,"):
            p = line.split(",")
            if len(p) >= 11:
                return ",".join(p[3:8]), p
    return None, None


def third_fields(path):
    """fields 1-8,10- of the third line, or None."""
    for line in read(path).splitlines():
        if line.startswith("third,"):
            p = line.split(",")
            if len(p) >= 13:
                return ",".join(p[0:8] + p[9:]), p
    return None, None


def audit_lane(name, lane, facts_name, first, last, inflight):
    out = os.path.join(lane, "output")
    facts = {}
    for line in read(os.path.join(lane, "input", facts_name)).splitlines():
        p = line.split(",")
        if len(p) >= 3:
            facts[int(p[0])] = (p[1], int(p[2]))

    # P: fleet pins
    for rel, want in PINS.items():
        p = os.path.join(lane, rel)
        check(os.path.isfile(p), f"{name}-pin-exists {rel}")
        if os.path.isfile(p):
            check(sha256(p) == want, f"{name}-pin-sha {rel}")

    # Q: queue
    qrows = [int(x) for x in read(os.path.join(lane, "queue.txt")).split() if x.strip()]
    check(qrows == list(range(first, last + 1)), f"{name}-queue-contig",
          f"n={len(qrows)}")

    # F: facts
    check(all(r in facts for r in qrows), f"{name}-facts-complete")
    check(len(facts) == len(qrows), f"{name}-facts-count", f"{len(facts)} vs {len(qrows)}")

    # K: k18cal
    ok = os.path.join(out, "k18cal.gate.ok")
    check(os.path.isfile(ok) and read(ok).strip() == "ok", f"{name}-k18cal-ok-marker")
    for i in (1, 2):
        p = os.path.join(out, f"k18cal.pp{i}.out")
        if os.path.isfile(p):
            f4, _ = replay_fields(p)
            check(f4 == K18_GATE, f"{name}-k18cal-gate-pp{i}", str(f4))
            check(read(os.path.join(out, f"k18cal.pp{i}.err")).strip() == "",
                  f"{name}-k18cal-pp{i}-err-empty")
    kt = os.path.join(out, "k18cal.third.txt")
    if os.path.isfile(kt):
        check(read(kt).startswith(K18_THIRD), f"{name}-k18cal-third-pin")

    # completed rows
    done_rows = sorted(int(f[1:-5]) for f in os.listdir(out)
                       if f.startswith("r") and f.endswith(".done")
                       and not f.endswith("third.done"))
    third_rows = sorted(int(f[1:-11]) for f in os.listdir(out)
                        if f.startswith("r") and f.endswith(".third.done"))
    check(done_rows == list(range(first, first + len(done_rows))),
          f"{name}-done-contig", f"done={done_rows[:3]}..{done_rows[-3:]}")
    check(set(third_rows) <= set(done_rows), f"{name}-third-subset-gate")
    # third rows must be a prefix of done rows (driver order)
    check(third_rows == done_rows[:len(third_rows)],
          f"{name}-third-prefix-order")

    for r in done_rows:
        key, legal = facts.get(r, ("?", -1))
        dpath = os.path.join(out, f"r{r}.done")
        dtoks = read(dpath).split()
        gate_done = (len(dtoks) == 3 and dtoks[0] in ("1", "2")) or \
            (len(dtoks) == 4 and dtoks[0] == "0" and dtoks[3] == "indef")
        check(gate_done, f"{name}-r{r}-done-format", read(dpath).strip())
        if not gate_done:
            continue
        res, nodes, cap = dtoks[0], dtoks[1], dtoks[2]
        indef = len(dtoks) == 4
        # G: gate passes at the resolving cap
        for i in (1, 2, 3, 4):
            p = os.path.join(out, f"r{r}.{cap}.pp{i}.out")
            e = os.path.join(out, f"r{r}.{cap}.pp{i}.err")
            check(os.path.isfile(p), f"{name}-r{r}-pp{i}-exists@{cap}")
            if not os.path.isfile(p):
                continue
            check("# replay_done" in read(p), f"{name}-r{r}-pp{i}-replay_done@{cap}")
            check(os.path.isfile(e) and read(e).strip() == "", f"{name}-r{r}-pp{i}-err@{cap}")
            f4, p_full = replay_fields(p)
            check(f4 is not None, f"{name}-r{r}-pp{i}-parse@{cap}")
            if f4 is None:
                continue
            # fields 4-8: legal,0,cap,res,nodes
            check(f4 == f"{legal},0,{cap},{res},{nodes}",
                  f"{name}-r{r}-pp{i}-fields-match-done@{cap}", f4)
            # key/legal vs facts
            check(p_full[3] == str(legal), f"{name}-r{r}-pp{i}-legal@{cap}", p_full[3])
            lo, hi = key.split(":")
            check(p_full[9] == lo and p_full[10] == hi, f"{name}-r{r}-pp{i}-key@{cap}")
        # 4/4 node-exact at cap (re-derive equality across passes)
        fs = []
        for i in (1, 2, 3, 4):
            p = os.path.join(out, f"r{r}.{cap}.pp{i}.out")
            f4, _ = replay_fields(p) if os.path.isfile(p) else (None, None)
            fs.append(f4)
        check(None not in fs and len(set(fs)) == 1,
              f"{name}-r{r}-gate-4of4-node-exact@{cap}", str(fs))
        # escalation provenance for 30M-resolved rows
        if cap == "30000000" and not indef:
            f15 = []
            for i in (1, 2, 3, 4):
                p = os.path.join(out, f"r{r}.15000000.pp{i}.out")
                f4, _ = replay_fields(p) if os.path.isfile(p) else (None, None)
                f15.append(f4)
            check(None not in f15 and len(set(f15)) == 1
                  and f15[0].split(",")[3] == "0",
                  f"{name}-r{r}-esc-provenance-15M-INDET", str(f15))
        # T: third
        tpath = os.path.join(out, f"r{r}.third.done")
        if os.path.isfile(tpath):
            tt = read(tpath).split()
            check(len(tt) in (3, 4), f"{name}-r{r}-third-format", read(tpath).strip())
            tres, tnodes, tcap = tt[0], tt[1], tt[2]
            pair = len(tt) == 4 and tt[3] == "pair-identical"
            tindef = len(tt) == 4 and tt[3] == "indef"
            check(pair or tindef, f"{name}-r{r}-third-suffix", read(tpath).strip())
            ta = os.path.join(out, f"r{r}.third.A.{tcap}")
            tb = os.path.join(out, f"r{r}.third.B.{tcap}")
            if pair:
                check(os.path.isfile(ta) and os.path.isfile(tb),
                      f"{name}-r{r}-third-AB-exist@{tcap}")
                fa, pa = third_fields(ta) if os.path.isfile(ta) else (None, None)
                fb, pb = third_fields(tb) if os.path.isfile(tb) else (None, None)
                check(fa is not None and fa == fb,
                      f"{name}-r{r}-third-pair-node-identical@{tcap}")
                if fa is not None:
                    # fields: third,row,5,legal,legal,res,nodes,?
                    check(pa[1] == str(r) and pa[3] == str(legal) and pa[4] == str(legal),
                          f"{name}-r{r}-third-A-meta@{tcap}", fa)
                    check(pa[5] == tres and pa[6] == tnodes,
                          f"{name}-r{r}-third-A-vs-done@{tcap}", fa)
                    lo, hi = key.split(":")
                    check(pa[9] == lo and pa[10] == hi, f"{name}-r{r}-third-A-key@{tcap}")
                    # two-impl verdict agreement (WIN/LOSS conflict detection)
                    if not indef:
                        check(pa[5] == res,
                              f"{name}-r{r}-TWO-IMPL-VERDICT-AGREE@{tcap}",
                              f"gate={res} third={pa[5]}")
            elif tindef:
                check(os.path.isfile(ta), f"{name}-r{r}-third-A-exist@{tcap}")
                fa, pa = third_fields(ta) if os.path.isfile(ta) else (None, None)
                if fa is not None:
                    check(pa[5] == "0", f"{name}-r{r}-third-A-indef@{tcap}", fa)

    # D: death signature / in-flight row state
    if inflight is not None:
        files = sorted(f for f in os.listdir(out) if f.startswith(f"r{inflight}."))
        partials = []
        for f in files:
            if f.endswith(".out") and "# replay_done" not in read(os.path.join(out, f)):
                partials.append(f)
        print(f"INFO {name} inflight r{inflight}: {len(files)} files, "
              f"{len(partials)} partial-without-replay_done {partials}")

    return done_rows, third_rows


def main():
    print(f"FROZEN_AUDIT_START lanes=3 mount={MOUNT}")
    results = {}
    for name, lane, facts_name, first, last, inflight in LANES:
        print(f"LANE {name} rows {first}..{last}")
        results[name] = audit_lane(name, lane, facts_name, first, last, inflight)

    # X: cross-lane pins (8247)
    lane8247 = f"{MOUNT}/_n11-222nd-class8247-lane/output"
    g = read(os.path.join(lane8247, "r2558.done")).strip()
    t = read(os.path.join(lane8247, "r2558.third.done")).strip()
    check(g == R2558_PIN[0], "X-r2558-gate-pin", g)
    check(t == R2558_PIN[1], "X-r2558-third-pin", t)
    # byte-level field compare vs 167th r1415 raws
    f1, _ = replay_fields(os.path.join(lane8247, "r2558.15000000.pp1.out"))
    f2, _ = replay_fields(os.path.join(R1415_LANE, "output/r1415.15000000.pp1.out"))
    check(f1 == f2, "X-r2558-r1415-gate-raw-identical", f"{f1} vs {f2}")
    # third raws: cross-row pin compares fields 1,3-8,10- (field 2 is the
    # lane-local row id and legitimately differs: 2558 vs 1415)
    def third_pin_fields(path):
        for line in read(path).splitlines():
            if line.startswith("third,"):
                p = line.split(",")
                if len(p) >= 13:
                    return ",".join(p[0:1] + p[2:8] + p[9:])
        return None
    t1 = third_pin_fields(os.path.join(lane8247, "r2558.third.A.15000000"))
    t2 = third_pin_fields(os.path.join(R1415_LANE, "output/r1415.third.A.15000000"))
    check(t1 == t2, "X-r2558-r1415-third-raw-identical", f"{t1} vs {t2}")
    # r2560 pin (recorded for the 6239 resume)
    g = read(os.path.join(lane8247, "r2560.done")).strip()
    t = read(os.path.join(lane8247, "r2560.third.done")).strip()
    check(g == R2560_PIN[0], "X-r2560-gate-pin", g)
    check(t == R2560_PIN[1], "X-r2560-third-pin", t)

    print(f"FROZEN_AUDIT_OK PASS={npass} BAD={nbad}")
    for name, (dr, tr) in results.items():
        print(f"SUMMARY {name} gate_done={len(dr)} third_done={len(tr)}")
    sys.exit(0 if nbad == 0 else 1)


if __name__ == "__main__":
    main()
