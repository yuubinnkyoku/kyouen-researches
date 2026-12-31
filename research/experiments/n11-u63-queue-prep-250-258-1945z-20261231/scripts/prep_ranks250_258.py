#!/usr/bin/env python3
"""Queue prep verification for u63-band ranks 250-258 (classes 30650, 30653,
30688, 31762, 31764, 33003, 33005, 33006, 33673), the first prep past the
1835z queue prep 655a97c4 (ranks 241-249) and the 1915z 30645 spare prep
8dd9e92a (rank 249).

Method (same frozen-CSV lineage as prep_30625.py / prep_30645.py, 1619z
xcheck lineage): work from the LF working copy of the frozen u63 children
CSV; content-identity confirmed by reproducing keys-14593.txt sha256
9808b511 byte-exact, plus reproducing the published keys sha256 pins of
seven already-staked classes (14711 aaf73ca0, 15540 311dea26, 16081
81e3cc40, 23769 5edd95f4, 28405 0b9ac7ec, 29198 ce95e649, 30625 21ecceb9)
and the 1915z 30645 pin 9af41da1. Then per target class: extract the 63-row
keyset, cross-check the citation-closable CSV (mandatory since 3ebb2134),
WIN overlap, winchild, and current in-flight kid overlap (14 batteries:
the 12 of the 1835z prep + newly staked 30625 held / 30635).

Ranks from the 1450z band scan per-class-summary-r6-u63.csv (281 classes):
250=30650, 251=30653, 252=30688, 253=31762, 254=31764, 255=33003,
256=33005, 257=33006, 258=33673. 33006 (257) is expected citation-closable
(published 1515z sweep, witness per the citation-closable CSV) -> adjudication
route, not a battery.

Prep note, NOT a stake claim. 11x11 empty board UNKNOWN. Verdicts NOT
consumed. All rows adoption-pending scratch. WIN/LOSS adjudication is the
chain owner's exclusive right.
"""
import hashlib

ROOT = "/home/user/work-u63-r250"
CSV = ROOT + "/children-u63.csv"
WINCSV = ROOT + "/winkey-sweep-u63.csv"
CCCSV = ROOT + "/citation-closable-u63.csv"

TARGETS = ["30650", "30653", "30688", "31762", "31764",
           "33003", "33005", "33006", "33673"]
# published keys sha256 pins for extraction-method cross-verification
PINNED = {
    "14593": "9808b5111cf4c11fef82e3db3754c0f84fd4c35110b53496ff17774863ca12ed",
    "14711": "aaf73ca09306908338b1632f5879b012dbc5283ab9ce6a75a28b0a028ffaf800",
    "15540": "311dea26badb99f0ec99f32699281a037e4726e696178d57fb35c56795529bd4",
    "16081": "81e3cc40cf192515cf37c3d98a63915a264e91b10086f48eb2ccd5266ebcec7b",
    "23769": "5edd95f41df2adbb2b0a9bbfbbd82f450a7e83e15518f499955bc7689cf3569d",
    "28405": "0b9ac7ec796c4ded70e94906df555081978be8f7cfc67827c5c8b00e77a57609",
    "29198": "ce95e6499bd236c80146e55a4d59fb5674dd8a0a9944b93ed9eca5c208b96ace",
    "30625": "21ecceb9503afaa26938e76b81a8eb3ad90be14e4d980b81af38f468f474d48a",
    "30645": "9af41da1",  # prefix pin from 8dd9e92a (full sha not in message)
}
# 30635 keys sha prefix from the 30635 stake 03ea67bd lineage: 6715f7af
PINNED_PREFIX = {"30635": "6715f7af", "30645": "9af41da1"}
# in-flight / held batteries for the kid-overlap discipline
INFLIGHT = ["12016", "14711", "12243", "12166", "14783", "15540", "16081",
            "17118", "20116", "23769", "28405", "29198", "30625", "30635"]


def sha256(b):
    return hashlib.sha256(b).hexdigest()


rows = []
with open(CSV) as f:
    f.readline()  # priority,s5_index,key,legal,serves_count,serves_classes,
    #              serves_unknown_counts,is_1500z_winchild_key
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


# 1. working-copy identity + published pin reproduction
allpin_ok = True
for cls, want in sorted(PINNED.items()):
    got = sha256(keys_text(extract(cls)).encode())
    if cls in PINNED_PREFIX:
        ok = got.startswith(PINNED_PREFIX[cls])
    else:
        ok = got == want
    print("PIN_%s" % cls, "PASS" if ok else "FAIL", got)
    if not ok:
        allpin_ok = False
got35 = sha256(keys_text(extract("30635")).encode())
ok35 = got35.startswith(PINNED_PREFIX["30635"])
print("PIN_30635", "PASS" if ok35 else "FAIL", got35)
if not ok35:
    allpin_ok = False
if not allpin_ok:
    raise SystemExit("PIN VERIFICATION FAILED")
print("ALL_PINS PASS")

# 2. citation-closable CSV
cc_classes = set()
cc_witness = {}
with open(CCCSV) as f:
    f.readline()
    for line in f:
        fl = line.rstrip("\n").rstrip("\r").split(",", 5)
        if len(fl) >= 4 and fl[0].strip():
            cc_classes.add(fl[1].strip())
            cc_witness[fl[1].strip()] = fl[3].strip()
allw = set()
for v in cc_witness.values():
    allw.update(v.split(";"))
print("CC_CLASSES", sorted(cc_classes))

# 3. WIN keys
winkeys = set()
with open(WINCSV) as f:
    f.readline()
    for line in f:
        fl = line.split(",")
        if fl and fl[0].strip():
            winkeys.add(fl[0].strip())
post1515z = {"304116", "496101", "383911", "885619", "562666", "292020"}
print("WINKEYS", len(winkeys))

# 4. in-flight kids from the same frozen CSV (extraction cross-verified above)
inflight_kids = {}
for lane in INFLIGHT:
    inflight_kids[lane] = set(r[1] for r in extract(lane))
    print("INFLIGHT_KIDS_%s" % lane, len(inflight_kids[lane]))

# 5. per-target checks
results = {}
for cls in TARGETS:
    print("=== TARGET %s ===" % cls)
    sel = extract(cls)
    txt = keys_text(sel)
    h = sha256(txt.encode())
    kids = [r[1] for r in sel]
    keys = [r[2] for r in sel]
    legal = [int(r[3]) for r in sel]
    prio = [int(r[0]) for r in sel]
    wc = [r for r in sel if r[7] == "1"]
    listed = cls in cc_classes
    ov_wit = sorted(set(kids) & allw)
    ov_win = sorted(set(keys) & winkeys)
    ov_post = sorted(set(keys) & post1515z)
    overlaps = {}
    for lane in INFLIGHT:
        ov = sorted(set(kids) & inflight_kids[lane])
        if ov:
            overlaps[lane] = ov
    duals = [r for r in sel if len(r[5].split()) > 1]
    with open(ROOT + "/input/keys-%s.txt" % cls, "w") as f:
        f.write(txt)
    print("ROWS", len(sel))
    print("KEYS_SHA256", h, "(%d bytes)" % len(txt.encode()))
    print("DUP_KID", len(kids) - len(set(kids)),
          "DUP_KEY", len(keys) - len(set(keys)))
    print("LEGAL min %d max %d mean %.6f" % (min(legal), max(legal),
                                             sum(legal) / len(legal)))
    print("PRIORITY_RANGE", min(prio), max(prio))
    print("WINCHILD_ROWS", len(wc))
    print("CITATION_CLOSABLE_LISTED", listed,
          "(expect False = battery route)" if not listed else
          "(LISTED -> adjudication route, witness %s)" % cc_witness.get(cls, "?"))
    print("WITNESS_OVERLAP", len(ov_wit), ov_wit)
    print("WINKEY_SWEEP_OVERLAP", len(ov_win), ov_win[:5])
    print("POST1515Z_WIN_OVERLAP", len(ov_post), ov_post)
    print("INFLIGHT_OVERLAP_TOTAL",
          sum(len(v) for v in overlaps.values()), overlaps)
    print("DUALS", len(duals))
    for r in duals:
        print("  %s {%s} p%s legal=%s" % (r[1], ",".join(r[5].split()),
                                          r[0], r[3]))
    results[cls] = dict(rows=len(sel), sha=h, listed=listed,
                        wit=len(ov_wit), win=len(ov_win) + len(ov_post),
                        wc=len(wc), ov=overlaps,
                        dup=len(kids) - len(set(kids)))
