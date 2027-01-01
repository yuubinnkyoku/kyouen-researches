#!/usr/bin/env python3
"""battery_audit_main_1045z.py -- independent third-party consistency
audit of the PUBLISHED main state of the n11-31764 battery (1045z
long-term lane, 2027-01-01). Works ONLY from the three main-published
merged artifacts (no battery-local state, no re-measurement):

  - output/raw/raw-gate-passes.txt   (all published gate replay rows)
  - output/raw/raw-third.txt         (all published third rows)
  - output/costchild-verdict-31764.csv (the published verdict CSV)

This complements the per-key remeasure xchecks (which prove the rows
reproduce node-for-node in fresh-cold processes) by checking that the
PUBLISHED ARTIFACTS ARE INTERNALLY CONSISTENT AS A SET: every CSV row
is backed by exactly the rows it claims, every deciding tier is 4/4
node-exact (gate) / pair-identical (third), every upstream tier is a
clean INDET cap-hit, the two implementations agree on every verdict,
and the only WIN(1) is 925556. It re-verifies from the main side that
the ck31 merged-file truncation repair held (no key is missing from
the merged raws).

Fail-closed, stdlib only. Exit 0 iff all checks pass.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GATE = os.path.join(ROOT, "input", "raw-gate-passes.txt")
THIRD = os.path.join(ROOT, "input", "raw-third.txt")
CSV = os.path.join(ROOT, "input", "costchild-verdict-31764.csv")

fails = 0
def fail(msg):
    global fails
    fails += 1
    print("FAIL " + msg)

# --- load CSV ---
csv_rows = {}
csv_order = []
with open(CSV) as f:
    header = f.readline().rstrip("\n").split(",")
    assert header == ["row","key","legal","cap","verdict","nodes","third_verdict","third_nodes","third_cap","third_pair"], header
    for line in f:
        line = line.rstrip("\n")
        if not line:
            continue
        fl = line.split(",")
        kid = fl[0]
        if kid in csv_rows:
            fail("CSV duplicate kid %s" % kid)
        csv_rows[kid] = {
            "key": fl[1], "legal": fl[2], "cap": fl[3], "verdict": fl[4],
            "nodes": fl[5], "third_verdict": fl[6], "third_nodes": fl[7],
            "third_cap": fl[8], "third_pair": fl[9],
        }
        csv_order.append(kid)

# --- load gate rows ---
gate = {}   # kid -> list of replay field lists
with open(GATE) as f:
    for line in f:
        fl = line.rstrip("\n").split(",")
        if len(fl) >= 4 and fl[3] == "replay":
            gate.setdefault(fl[0], []).append(fl)

# --- load third rows ---
third = {}
with open(THIRD) as f:
    for line in f:
        fl = line.rstrip("\n").split(",")
        if len(fl) >= 4 and fl[3] == "third":
            third.setdefault(fl[0], []).append(fl)

# --- global set checks ---
if set(csv_rows) - set(gate):
    fail("CSV kids missing from merged gate raws: %s" % sorted(set(csv_rows)-set(gate)))
if set(csv_rows) - set(third):
    fail("CSV kids missing from merged third raws: %s" % sorted(set(csv_rows)-set(third)))
extra_gate = sorted(set(gate) - set(csv_rows))
extra_third = sorted(set(third) - set(csv_rows))
inflight = []
for k in extra_gate:
    rows_k = gate[k]
    caps = {}
    for r in rows_k:
        caps.setdefault(r[1], []).append(r)
    complete = any(len(rs) == 4 and len({x[9] for x in rs}) == 1 and list({x[9] for x in rs})[0] in ("1", "2") for rs in caps.values())
    if complete:
        fail("merged gate raws contain a COMPLETE deciding tier for kid %s that has no CSV row (unpublished finished key?)" % k)
    else:
        inflight.append(k)
for k in extra_third:
    if k not in csv_rows:
        inflight.append(k)
inflight = sorted(set(inflight))
if inflight:
    print("FINDING merged raws contain IN-FLIGHT partial rows for %d kid(s) with no CSV row / no per-key file on main: %s (rows are well-formed deterministic measurements of not-yet-done keys; the merged file therefore is NOT a pure concatenation of the published per-key files - see the audit log for the disclosure)" % (len(inflight), inflight))
print("INFO csv rows=%d gate kids=%d third kids=%d gate rows=%d third rows=%d" % (
    len(csv_rows), len(gate), len(third), sum(len(v) for v in gate.values()), sum(len(v) for v in third.values())))

def strip_ws(r, i):
    return r[:i] + r[i+1:]

n_win = 0
for kid in csv_order:
    c = csv_rows[kid]
    lo, hi = c["key"].split(":")
    # -- gate rows --
    grows = gate.get(kid, [])
    dec = [r for r in grows if r[1] == c["cap"]]
    ups = [r for r in grows if r[1] != c["cap"]]
    if len(dec) != 4:
        fail("%s gate deciding tier at cap=%s has %d rows (expected 4)" % (kid, c["cap"], len(dec)))
    else:
        nodes = {r[10] for r in dec}
        res = {r[9] for r in dec}
        if nodes != {c["nodes"]}:
            fail("%s gate deciding nodes %s != CSV %s" % (kid, sorted(nodes), c["nodes"]))
        if res != {c["verdict"]}:
            fail("%s gate deciding result %s != CSV verdict %s" % (kid, sorted(res), c["verdict"]))
        keys = {(r[12], r[13]) for r in dec}
        if keys != {(lo, hi)}:
            fail("%s gate key %s != CSV %s" % (kid, sorted(keys), c["key"]))
        legs = {r[6] for r in dec}
        if legs != {c["legal"]}:
            fail("%s gate legal %s != CSV %s" % (kid, sorted(legs), c["legal"]))
    # upstream INDET rows: all result=0, nodes==cap (cap-hit), 4 per cap
    upcaps = {}
    for r in ups:
        upcaps.setdefault(r[1], []).append(r)
    for cap, rs in upcaps.items():
        if len(rs) != 4:
            fail("%s upstream gate cap=%s has %d rows (expected 4)" % (kid, cap, len(rs)))
        if {r[9] for r in rs} != {"0"}:
            fail("%s upstream gate cap=%s not all INDET" % (kid, cap))
        if {r[10] for r in rs} != {cap}:
            fail("%s upstream gate cap=%s not clean cap-hit (nodes %s)" % (kid, cap, sorted({r[10] for r in rs})))
    # -- third rows --
    trows = third.get(kid, [])
    dec3 = [r for r in trows if r[1] == c["third_cap"]]
    up3 = [r for r in trows if r[1] != c["third_cap"]]
    if not dec3:
        fail("%s no third rows at third_cap=%s" % (kid, c["third_cap"]))
    else:
        # deciding third rows: the LAST tag pair at that cap (A/B, A30/B30 or A60/B60)
        tags = [r[2] for r in dec3]
        if len(tags) != 2:
            fail("%s third deciding tier at %s has %d rows (expected 2): %s" % (kid, c["third_cap"], len(tags), tags))
        else:
            a, b = sorted(dec3, key=lambda r: r[2])
            if strip_ws(strip_ws(a, 2), 10) != strip_ws(strip_ws(b, 2), 10):
                fail("%s third deciding pair not identical (ex-tag,wall_s)" % kid)
            if {r[8] for r in dec3} != {c["third_verdict"]}:
                fail("%s third deciding result %s != CSV third_verdict %s" % (kid, sorted({r[8] for r in dec3}), c["third_verdict"]))
            if {r[9] for r in dec3} != {c["third_nodes"]}:
                fail("%s third deciding expansion %s != CSV third_nodes %s" % (kid, sorted({r[9] for r in dec3}), c["third_nodes"]))
            if {r[14] for r in dec3} != {"clean"}:
                fail("%s third deciding status %s != clean" % (kid, sorted({r[14] for r in dec3})))
            keys3 = {(r[12], r[13]) for r in dec3}
            if keys3 != {(lo, hi)}:
                fail("%s third key %s != CSV %s" % (kid, sorted(keys3), c["key"]))
    # upstream third INDET rows
    for r in up3:
        if r[8] != "0":
            fail("%s upstream third row %s/%s result=%s != INDET" % (kid, r[1], r[2], r[8]))
        if r[14] != "runlimit:cap":
            fail("%s upstream third row %s/%s status=%s != runlimit:cap" % (kid, r[1], r[2], r[14]))
    # -- cross-impl agreement --
    if c["verdict"] != c["third_verdict"]:
        fail("%s gate verdict %s != third verdict %s (hard conflict)" % (kid, c["verdict"], c["third_verdict"]))
    if c["third_pair"] != "identical":
        fail("%s CSV third_pair=%s != identical" % (kid, c["third_pair"]))
    if c["verdict"] == "1":
        n_win += 1
        if kid != "925556":
            fail("%s WIN(1) verdict on a non-925556 key" % kid)
    elif c["verdict"] != "2":
        fail("%s unexpected verdict %s" % (kid, c["verdict"]))

if n_win != 1:
    fail("WIN count %d != 1 (expected exactly 925556)" % n_win)
if len(csv_rows) != 52:
    fail("CSV row count %d != 52 done keys" % len(csv_rows))

if fails:
    print("BATTERY MAIN-STATE AUDIT FAIL=%d" % fails)
    sys.exit(1)
print("BATTERY MAIN-STATE AUDIT ALL CHECKS PASS: %d keys, %d LOSS(2) + 1 WIN(1) (925556), gate==third agreement on every key, deciding tiers 4/4 node-exact / pair-identical, upstream tiers clean INDET cap-hits" % (len(csv_rows), len(csv_rows)-1))
