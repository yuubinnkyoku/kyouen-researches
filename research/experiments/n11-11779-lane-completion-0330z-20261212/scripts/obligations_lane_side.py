#!/usr/bin/env python3
"""obligations_lane_side.py -- owner-side discharge check of the six class-11779
dup obligations against the published pre-registration pins.

Reads the lane's own primary raws (gate pp1-4, .done, third A/B, .third.done)
for rows 7901/7903/7904/7906/7911/7931 and compares each against the
node-exact expectations registered BEFORE launch in the prereg kit
(commit abe53e12, input/obligations-11779.csv, sha256 9ecbedf6...).

Also checks key-exactness: the lane raw key_lo:key_hi must equal the
ledger_group_key pinned in the obligations CSV.

Deterministic, pure stdlib. Exit 0 iff BAD == 0. Rows not yet landed are
reported as PENDING (BAD stays 0 only if --allow-pending is given).

Recreated 2026-12-12 after a container reset wiped the original work dir;
source identical to the version whose 5/6 partial run was published as
claim-log Addendum 2 (commit a1e2e7f0)."""
import hashlib
import os
import sys

LANE = "/home/user/knowledge/kyouen-research/_n11-188th-class11779-lane"
OUT = os.path.join(LANE, "output")
OBLIG_CSV = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    LANE, "input", "obligations-prereg-11779.csv")
ALLOW_PENDING = "--allow-pending" in sys.argv

OK = 0
BAD = 0
PEND = 0
LINES = []


def rec(ok, label, detail=""):
    global OK, BAD
    if ok:
        OK += 1
        LINES.append("OK   %s | %s" % (label, detail))
    else:
        BAD += 1
        LINES.append("BAD  %s | %s" % (label, detail))


def gate_sig(row, budget):
    sigs = set()
    for k in range(1, 5):
        p = os.path.join(OUT, "r%d.%d.pp%d.out" % (row, budget, k))
        if not os.path.exists(p):
            return None, "missing pp%d @%d" % (k, budget)
        with open(p, errors="replace") as f:
            for ln in f:
                if ln.startswith("replay,"):
                    q = ln.strip().split(",")
                    sigs.add((int(q[3]), int(q[5]), int(q[6]), int(q[7]), q[9], q[10]))
                    break
            else:
                return None, "no replay line in pp%d @%d" % (k, budget)
    if len(sigs) != 1:
        return None, "gate pp not node-exact @%d: %s" % (budget, sorted(sigs))
    legal, bud, res, nodes, klo, khi = list(sigs)[0]
    return (res, nodes, bud, klo, khi, legal), None


def third_sig(row, budget, side):
    p = os.path.join(OUT, "r%d.third.%s.%d" % (row, side, budget))
    if not os.path.exists(p):
        return None, "missing third %s @%d" % (side, budget)
    with open(p, errors="replace") as f:
        for ln in f:
            if ln.startswith("third,"):
                q = ln.strip().split(",")
                return {"result": int(q[5]), "nodes": int(q[6]),
                        "key_lo": q[9], "key_hi": q[10], "line": ln.strip()}, None
    return None, "no third line in %s @%d" % (side, budget)


obligs = []
with open(OBLIG_CSV) as f:
    for ln in f:
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        p = ln.split(",")
        if p[0] == "id":
            continue
        obligs.append({
            "id": p[0], "row": int(p[1]), "kind": p[2], "key": p[3],
            "partner": int(p[4]), "gate": p[7], "third": p[8],
        })
rec(len(obligs) == 6, "obligations CSV parses 6 rows", "got %d" % len(obligs))
h = hashlib.sha256(open(OBLIG_CSV, "rb").read()).hexdigest()
rec(h == "9ecbedf6faaa720f0ad4c50a6f6f7fb2d1a659775383cf91bdb2e383ae505626",
    "obligations CSV sha256 pin (prereg abe53e12)", h[:16])

for ob in obligs:
    row = ob["row"]
    ge = ob["gate"].split()
    gres, gnodes, gcap = int(ge[0]), int(ge[1]), int(ge[2])
    te = ob["third"].split()
    tres, tnodes, tcap = int(te[0]), int(te[1]), int(te[2])

    g, err = gate_sig(row, gcap)
    if g is None:
        if ALLOW_PENDING:
            PEND += 1
            LINES.append("PEND r%d gate not landed (%s)" % (row, err))
        else:
            BAD += 1
            LINES.append("BAD  r%d gate not landed (%s)" % (row, err))
        continue
    rec((g[0], g[1], g[2]) == (gres, gnodes, gcap),
        "%s r%d==r%d gate node-exact" % (ob["id"], row, ob["partner"]),
        "want %d %d @%d got %d %d @%d" % (gres, gnodes, gcap, g[0], g[1], g[2]))
    rec("%s:%s" % (g[3], g[4]) == ob["key"],
        "%s r%d key-exact" % (ob["id"], row),
        "want %s got %s:%s" % (ob["key"], g[3], g[4]))
    dp = os.path.join(OUT, "r%d.done" % row)
    if os.path.exists(dp):
        d = open(dp).read().split()
        rec((int(d[0]), int(d[1]), int(d[2])) == (gres, gnodes, gcap),
            "%s r%d .done == gate expectation" % (ob["id"], row))
    else:
        rec(False, "%s r%d .done present" % (ob["id"], row), "missing")
    ta, err = third_sig(row, tcap, "A")
    if ta is None:
        rec(False, "%s r%d third A @%d" % (ob["id"], row, tcap), err)
        continue
    rec((ta["result"], ta["nodes"]) == (tres, tnodes),
        "%s r%d==r%d third node-exact" % (ob["id"], row, ob["partner"]),
        "want %d %d got %d %d" % (tres, tnodes, ta["result"], ta["nodes"]))
    rec("%s:%s" % (ta["key_lo"], ta["key_hi"]) == ob["key"],
        "%s r%d third key-exact" % (ob["id"], row))
    tb, err = third_sig(row, tcap, "B")
    if tb is None:
        rec(False, "%s r%d third B @%d" % (ob["id"], row, tcap), err)
        continue
    rec((tb["result"], tb["nodes"]) == (tres, tnodes),
        "%s r%d third B node-exact" % (ob["id"], row))
    qa = ta["line"].split(",")
    qb = tb["line"].split(",")
    rec(qa[0:8] + qa[9:] == qb[0:8] + qb[9:],
        "%s r%d third A/B pair-identical (fields 1-8,10-)" % (ob["id"], row))
    tp = os.path.join(OUT, "r%d.third.done" % row)
    if os.path.exists(tp):
        d = open(tp).read().split()
        rec((int(d[0]), int(d[1]), int(d[2])) == (tres, tnodes, tcap)
            and d[3] == "pair-identical",
            "%s r%d .third.done == third expectation" % (ob["id"], row),
            open(tp).read().strip())
    else:
        rec(False, "%s r%d .third.done present" % (ob["id"], row), "missing")

print("\n".join(LINES))
print("FINAL11779OBLIGLANE_OK=%d BAD=%d PENDING=%d" % (OK, BAD, PEND))
sys.exit(0 if BAD == 0 and (PEND == 0 or ALLOW_PENDING) else 1)
