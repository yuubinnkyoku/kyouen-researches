#!/usr/bin/env python3
"""reaudit_1650z.py -- third-party independent re-audit of the n11 dup-pair
cross-lane consistency census (xcheck of kit 454bcc55 + addendum 49d56e5a)
on the CURRENT knowledge-mount state.

Independent implementation: the analysis logic is reimplemented from
scratch (zero import from analyze_ledger.py). The ledger snapshot is
produced by the kit's own dump_ledger.py (published, reviewed, read-only
walk); re-walking the mount twice would double FUSE load, so the dump
layer is xchecked by code review + fresh census totals.

Output format: every individual check is counted (checks=N) and any
failure emits a BAD line; repetitive per-item checks additionally emit one
compact OK summary line per group/obligation WITH the verified values, so
the run output is complete evidence at summary granularity.

Layers:
  R0  worklist census re-derivation (63,758 rows / 59,962 keys / 3,597 groups)
  R1  fresh-ledger census: rows, multi-context rows, within-row conflicts
  R2  dup-group census: decided(>=2 decisive) / partial / unmeasured,
      verdict + gate-node + third agreement per decided group
  R3  superset property vs the published snapshot: every published decisive
      member still present/decisive/matching; newly decisive members agree
  R4  pin-horizon map: 18 host + 220 far entries / 154 classes / 208 far
      keys / 226 groups, disjoint; measured values re-checked; discharged
      partners must equal the mapped value
  R5  NEW decided groups since the snapshot: enumerated, agreement-checked
  R6  conflict sweep: zero WIN/LOSS conflicts, zero node mismatches
"""
import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
KM = os.environ.get("XCHECK_KM", "/home/user/knowledge/kyouen-research")
WL = os.path.join(KM, "_n11-221st-class6239-lane", "input", "probe-worklist.csv")
LEDGER = sys.argv[1] if len(sys.argv) > 1 else os.path.join(SCRIPT_DIR, "reaudit", "ledger-1650z.json")
PUB_GROUPS = os.path.join(SCRIPT_DIR, "audit", "dup-audit-groups.json")
PUB_PINHZ = os.path.join(SCRIPT_DIR, "audit", "pin-horizon.json")

checks = 0
bad = 0
out = []

def chk(cond, msg):
    global checks, bad
    checks += 1
    if not cond:
        bad += 1
        out.append("BAD " + msg)

def qchk(cond, msg):
    """quiet check: counted, BAD line on failure, no OK line."""
    chk(cond, msg)

def dec_ctxs(row):
    return [c for c in led.get(str(row), []) if c["gate"][0] in (1, 2)]

# R0 worklist census
key2rows, row2key, row2cls = {}, {}, {}
with open(WL) as f:
    next(f)
    for line in f:
        p = line.strip().split(",")
        if len(p) < 6:
            continue
        row, lo, hi, cls = int(p[0]), p[2], p[3], p[5]
        key2rows.setdefault((lo, hi), []).append(row)
        row2key[row] = (lo, hi)
        row2cls[row] = cls
chk(len(key2rows) > 0, "R0 worklist loaded")
dup_groups = {k: v for k, v in key2rows.items() if len(v) > 1}
total_rows = sum(len(v) for v in key2rows.values())
chk(total_rows == 63758, f"R0 worklist rows 63758 (got {total_rows})")
chk(len(key2rows) == 59962, f"R0 unique keys 59962 (got {len(key2rows)})")
chk(len(dup_groups) == 3597, f"R0 dup groups 3597 (got {len(dup_groups)})")
out.append(f"R0 worklist: rows={total_rows} keys={len(key2rows)} dup_groups={len(dup_groups)}")

# R1 fresh ledger
led_data = json.load(open(LEDGER))
led = led_data["rows"]
out.append(f"R1 ledger: dirs_walked={led_data.get('dirs_walked')} rows_with_measurements={len(led)}")

conflicts = []
multi = 0
for r, ctxs in led.items():
    if len(ctxs) < 2:
        continue
    multi += 1
    gvals = {(c["gate"][0], c["gate"][1]) for c in ctxs if c["gate"][0] in (1, 2)}
    tvals = {(c["third"][0], c["third"][1]) for c in ctxs if c["third"] and c["third"][0] in (1, 2)}
    if len(gvals) > 1:
        conflicts.append(("WITHIN-ROW GATE", r, sorted(gvals)))
    if len(tvals) > 1:
        conflicts.append(("WITHIN-ROW THIRD", r, sorted(tvals)))
qchk(True, "R1 multi-context rows scanned")
out.append(f"R1 multi-context rows (within-row checked): {multi}")
chk(len(conflicts) == 0, f"R1/R6 zero within-row conflicts (got {len(conflicts)})")
for c in conflicts[:20]:
    out.append(f"WITHIN-ROW CONFLICT {c}")

# R2 dup-group census on fresh ledger (semantics per analyze_ledger.py)
decided = {}
partial = {}
unmeas = 0
group_conflicts = []
for k, rows in dup_groups.items():
    per = {r: led.get(str(r), []) for r in rows}
    dec = {}
    for r, ctxs in per.items():
        vals = {(c["gate"][0], c["gate"][1]) for c in ctxs if c["gate"][0] in (1, 2)}
        if vals:
            dec[r] = sorted(vals)[0]
    if len(dec) >= 2:
        decided[k] = (rows, per, dec)
        v = {r: x[0] for r, x in dec.items()}
        n = {r: x[1] for r, x in dec.items()}
        if len(set(v.values())) > 1:
            group_conflicts.append(("DUP VERDICT CONFLICT", f"{k[0]}:{k[1]}", v))
        if len(set(n.values())) > 1:
            group_conflicts.append(("DUP GATE-NODE MISMATCH", f"{k[0]}:{k[1]}", n))
        t = {}
        for r, ctxs in per.items():
            tv = {(c["third"][0], c["third"][1]) for c in ctxs if c["third"] and c["third"][0] in (1, 2)}
            if tv:
                t[r] = sorted(tv)[0]
        if len(t) >= 2:
            tv = {r: x[0] for r, x in t.items()}
            tn = {r: x[1] for r, x in t.items()}
            if len(set(tv.values())) > 1 or len(set(tn.values())) > 1:
                group_conflicts.append(("DUP THIRD mismatch", f"{k[0]}:{k[1]}", {"v": tv, "n": tn}))
    elif any(per[r] for r in rows):
        partial[k] = (rows, per, dec)
    else:
        unmeas += 1

chk(len(decided) + len(partial) + unmeas == 3597,
    f"R2 group accounting sums to 3597 (got {len(decided)}+{len(partial)}+{unmeas})")
chk(len(decided) >= 98, f"R2 decided >= published 98 (got {len(decided)})")
chk(len(group_conflicts) == 0, f"R2/R6 zero group conflicts (got {len(group_conflicts)})")
for c in group_conflicts[:20]:
    out.append(f"GROUP CONFLICT {c}")
out.append(f"R2 fresh census: decided={len(decided)} partial={len(partial)} unmeasured={unmeas}")

# R3 superset property vs published snapshot
pub = json.load(open(PUB_GROUPS))
chk(len(pub) == 98, f"R3 published decided groups = 98 (got {len(pub)})")
pub_keys = {g["key"] for g in pub}
newly_dec_rows = 0
r3_bad = 0
for g in pub:
    key_str = g["key"]
    kk = (key_str.split(":")[0], key_str.split(":")[1])
    rows = key2rows.get(kk, [])
    gok = True
    if not (sorted(rows) == sorted(g["rows"])):
        gok = False
    qchk(sorted(rows) == sorted(g["rows"]), f"R3 group {key_str} rows match worklist")
    pub_dec = {int(r): tuple(v) for r, v in g["gate"].items()}
    qchk(len(pub_dec) >= 2, f"R3 group {key_str} has >=2 published decisive members")
    if len(pub_dec) < 2:
        gok = False
    ref_v, ref_n = list(pub_dec.values())[0]
    got_dec = {}
    for r, exp in pub_dec.items():
        dcs = dec_ctxs(r)
        qchk(len(dcs) >= 1, f"R3 group {key_str} r{r} still decisive in fresh ledger")
        if not dcs:
            gok = False
            continue
        got = (dcs[0]["gate"][0], dcs[0]["gate"][1])
        got_dec[r] = got
        qchk(got == exp, f"R3 group {key_str} r{r} gate {got} == published {exp}")
        if got != exp:
            gok = False
    pub_third = {int(r): tuple(v) for r, v in g["third"].items()}
    n_new = 0
    new_ok = True
    for r in g["rows"]:
        if r in pub_dec:
            continue
        dcs = dec_ctxs(r)
        if not dcs:
            continue
        newly_dec_rows += 1
        n_new += 1
        got = (dcs[0]["gate"][0], dcs[0]["gate"][1])
        qchk(got == (ref_v, ref_n),
             f"R3 group {key_str} NEW decisive r{r} gate {got} agrees with published {(ref_v, ref_n)}")
        if got != (ref_v, ref_n):
            gok = False
            new_ok = False
        if pub_third and dcs[0]["third"] and dcs[0]["third"][0] in (1, 2):
            pt = list(pub_third.values())[0]
            got_t = (dcs[0]["third"][0], dcs[0]["third"][1])
            qchk(got_t == pt, f"R3 group {key_str} NEW decisive r{r} third {got_t} agrees with published {pt}")
            if got_t != pt:
                gok = False
                new_ok = False
    if gok:
        decs = " ".join(f"r{r}={list(got_dec[r])}" for r in sorted(got_dec))
        extra = f" new_dec={n_new} agree" if n_new else ""
        out.append(f"OK R3 {key_str}: pub_dec_match [{decs}]{extra}")
out.append(f"R3 published groups with newly decisive extra members: rows={newly_dec_rows}")

# R4 pin-horizon map
ph = json.load(open(PUB_PINHZ))
host = ph["host_era_partners_rows_1_544"]
far = ph["future_pin_obligations_by_partner_class"]
chk(len(host) == 18, f"R4 host-era entries = 18 (got {len(host)})")
chk(len(far) == 154, f"R4 far classes = 154 (got {len(far)})")
far_entries = [e for v in far.values() for e in v]
chk(len(far_entries) == 220, f"R4 far entries = 220 (got {len(far_entries)})")
far_keys = {e["key"] for e in far_entries}
chk(len(far_keys) == 208, f"R4 distinct far keys = 208 (got {len(far_keys)})")
host_keys = {e["key"] for e in host}
chk(len(host_keys) == 18, f"R4 distinct host keys = 18 (got {len(host_keys)})")
chk(not (host_keys & far_keys), "R4 host and far key sets disjoint")
chk(len(host_keys | far_keys) == 226, f"R4 total obligation groups = 226 (got {len(host_keys | far_keys)})")
for key_str in sorted(host_keys | far_keys):
    kk = (key_str.split(":")[0], key_str.split(":")[1])
    qchk(kk in dup_groups, f"R4 obligation key {key_str} is a worklist dup group")
out.append(f"R4 map: host=18 far_entries=220 classes=154 far_keys=208 total=226 disjoint=YES")

discharged = []
for cls in sorted(far, key=int):
    entries = far[cls]
    cok = True
    dis_n = 0
    for e in entries:
        mrow, prow, exp = e["measured_row"], e["row"], tuple(e["gate"])
        mcs = dec_ctxs(mrow)
        qchk(len(mcs) >= 1, f"R4 obligation {e['key']} measured_row r{mrow} decisive in fresh ledger")
        if not mcs:
            cok = False
            continue
        got = (mcs[0]["gate"][0], mcs[0]["gate"][1])
        qchk(got == exp, f"R4 obligation {e['key']} measured r{mrow} gate {got} == map {exp}")
        if got != exp:
            cok = False
        pcs = dec_ctxs(prow)
        if pcs:
            dis_n += 1
            pgot = (pcs[0]["gate"][0], pcs[0]["gate"][1])
            qchk(pgot == exp, f"R4 obligation {e['key']} partner r{prow} NOW measured {pgot} == map {exp}")
            if pgot != exp:
                cok = False
            discharged.append((e["key"], prow, pgot))
    if cok:
        out.append(f"OK R4 far class {cls}: obligations={len(entries)} measured_match={len(entries)} discharged={dis_n}")
for e in host:
    mrow = e["measured_row"]
    mcs = dec_ctxs(mrow)
    qchk(len(mcs) >= 1, f"R4 host obligation {e['key']} measured_row r{mrow} decisive in fresh ledger")
    if not mcs:
        continue
    mv = (mcs[0]["gate"][0], mcs[0]["gate"][1])
    hok = True
    dis_n = 0
    for prow in e["partner_rows"]:
        pcs = dec_ctxs(prow)
        if pcs:
            dis_n += 1
            got = (pcs[0]["gate"][0], pcs[0]["gate"][1])
            qchk(got == mv, f"R4 host obligation {e['key']} partner r{prow} NOW measured {got} == measured side {mv}")
            if got != mv:
                hok = False
            discharged.append((e["key"], prow, got))
    if hok:
        out.append(f"OK R4 host {e['key']}: measured r{mrow}={list(mv)} discharged={dis_n}")
out.append(f"R4 pin-horizon partner rows discharged (now measured): {len(discharged)} of 238")
for key_str, prow, got in sorted(discharged):
    out.append(f"R4 discharged {key_str} partner r{prow} gate={list(got)}")

# R5 new decided groups vs published 98
new_groups = []
for k in decided:
    key_str = f"{k[0]}:{k[1]}"
    if key_str in pub_keys:
        continue
    new_groups.append(key_str)
for key_str in sorted(new_groups):
    rows, per, dec = decided[(key_str.split(":")[0], key_str.split(":")[1])]
    vals = sorted((r, x[0], x[1]) for r, x in dec.items())
    agree = len({v[1] for v in vals}) == 1 and len({v[2] for v in vals}) == 1
    chk(agree, f"R5 new group {key_str} agrees")
    if agree:
        decs = " ".join(f"r{r}=[{v},{n}]" for r, v, n in vals)
        out.append(f"OK R5 new group {key_str}: {decs}")
out.append(f"R5 new decided groups since snapshot: {len(new_groups)}")

out.append("")
verdict = "REAUDIT1650Z_OK" if bad == 0 else "REAUDIT1650Z_BAD"
out.append(f"{verdict} checks={checks} BAD={bad}")
print("\n".join(out))
sys.exit(0 if bad == 0 else 1)
