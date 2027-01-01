#!/usr/bin/env python3
"""u63-band queue re-verification vs the CURRENT in-flight set (1330z lane).

The three queue preps (1945z fe4b3f14 ranks 250-258, 1955z a8a8031d
ranks 259-268, 2000z 6a09ea81 ranks 269-281) certified 12 clean spare
battery candidates against the THEN-current in-flight set (15
batteries). Since then six new batteries were staked (30653, 30688,
33673, 31762, 33003, 31764), each of which shares dual kids with some
of those spares. This check re-runs the kid-overlap discipline for all
seven still-unstaked spares against the full CURRENT in-flight/held
set of 21 batteries, from the same frozen CSV lineage (published
next-bracket-children-r6-u63.csv, sha256 e7ada75e64c2728604745d1fa4
ca447e4708c89f763b17ed32c7e073dea97bf0, verified byte-exact at fetch).

Method: extract each class's 63-row keyset (serves_classes membership,
priority order), verify the published keys sha256 pins (all 7 spares +
3 battery extraction anchors), then intersect kid (s5_index) sets.

Queue note, NOT a stake claim, NOT an adjudication. 11x11 empty board
UNKNOWN. Verdicts NOT consumed. WIN/LOSS adjudication is the chain
owner's exclusive right. All rows adoption-pending scratch.
"""
import hashlib
import sys

CSV = "children-u63.csv"

SPARES = {
    "33806": "8f583833eb6dd32348801297d3894a48219dbcacb232f841f4fbf6f9e2aa5b11",
    "33894": "ad5ae03c06b2c71dd25c9fefdac026f4e6d7d89e1c949b35d6bf66f92fee8dda",
    "33896": "ed2a9be76053ed8406e89631e91d2df6a0ca18aae5cb33f9ff0f093001d6c46a",
    "33897": "fefe6267ebff905237f7144f4563dc0fe1a7c2350d6755ff4c3c5c5cab772adb",
    "34321": "fc8f6f20af39939808825b01e558fe32c02b04857d96107aa44ece1f69133bfe",
    "34919": "01a4fcd9ebf535f37412a0527b3a6db950e30290006d8f54ef84959e9b2544db",
    "34942": "59c9fd75e8f814ebb9b12ef35dc9b1c35d422309d63630dcd8794844db083c49",
}
# extraction anchors: published full pins (2010z pinnet xcheck lineage)
ANCHORS = {
    "12016": "0417ff4f99f14f4a610259e0b522e6c0265404814b9b4533462a4a1f5a7d593e",
    "23769": "5edd95f41df2adbb2b0a9bbfbbd82f450a7e83e15518f499955bc7689cf3569d",
    "30645": "9af41da106652b272914e01e61c11767885d38623a2fdb934888be2ed1ddb50d",
    "31764": "61fc85978e14a82255ea1e936562a6fd7ccb50341ad4b4b7b6843a19fe5f647e",
    "33003": None,  # no published pin in the prep lineage; extraction cross-checked via duals
}
# CURRENT in-flight / held batteries (21, = the 1330z census set)
INFLIGHT = ["12016", "12166", "12243", "14711", "14783", "15540", "16081",
            "17118", "20116", "23769", "28405", "29198", "30625", "30635",
            "30645", "30653", "30688", "31762", "31764", "33003", "33673"]


def sha256(b):
    return hashlib.sha256(b).hexdigest()


rows = []
with open(CSV) as f:
    f.readline()
    for line in f:
        fl = line.rstrip("\n").split(",", 7)
        if len(fl) >= 8 and fl[0].strip():
            rows.append(fl)
print("CSV_ROWS", len(rows))


def extract(cls):
    sel = [r for r in rows if cls in r[5].split()]
    sel.sort(key=lambda r: int(r[0]))
    return sel


def keys_text(sel):
    return "".join("%s %s %s\n" % (r[1], r[2], r[3]) for r in sel)


def kids(sel):
    return set(r[1] for r in sel)


# 1. pin verification (spares + anchors)
allpin_ok = True
for cls, want in sorted(list(SPARES.items()) + [(k, v) for k, v in ANCHORS.items() if v]):
    sel = extract(cls)
    got = sha256(keys_text(sel).encode())
    n = len(sel)
    ok = (got == want) and n == 63
    print("PIN_%s rows=%d" % (cls, n), "PASS" if ok else "FAIL", got)
    if not ok:
        allpin_ok = False
if not allpin_ok:
    sys.exit("PIN VERIFICATION FAILED")
print("ALL_PINS PASS (7 spares + 4 anchors, 63 rows each)")

# 2. kid-overlap discipline: each spare vs the 21 in-flight/held batteries
inflight_kids = {b: kids(extract(b)) for b in INFLIGHT}
for b in INFLIGHT:
    n = len(extract(b))
    if n != 63:
        print("WARN: battery %s has %d rows (expected 63)" % (b, n))

blocked = {}
clean = []
for cls in sorted(SPARES, key=int):
    sk = kids(extract(cls))
    hits = []
    for b in INFLIGHT:
        ov = sk & inflight_kids[b]
        if ov:
            for kid in sorted(ov):
                # dual classes of the overlapping kid
                dualrow = [r for r in rows if r[1] == kid][0]
                hits.append((b, kid, dualrow[5]))
    if hits:
        blocked[cls] = hits
    else:
        clean.append(cls)

print()
print("== QUEUE RESULT (1330z) ==")
for cls in sorted(blocked, key=int):
    print("SPARE %s: BLOCKED by %d in-flight overlap(s)" % (cls, len(blocked[cls])))
    for b, kid, duals in blocked[cls]:
        print("   kid %s x %s (serves %s)" % (kid, b, duals))
for cls in clean:
    print("SPARE %s: CLEAN 0-overlap vs all 21 in-flight/held" % cls)
print()
print("BLOCKED spares: %d / %d  CLEAN: %d" % (len(blocked), len(SPARES), len(clean)))
if clean:
    print("NEXT STAKABLE (rank order, needs full prep re-verification before stake):", " ".join(clean))
else:
    print("NO CLEAN SPARE REMAINS in the u63 band: every unstaked spare is blocked")
    print("by at least one in-flight battery kid. New batteries can only start after")
    print("an in-flight battery completes (releasing its kids) or an adjudication")
    print("consumes a class.")
