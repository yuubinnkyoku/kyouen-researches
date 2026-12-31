#!/usr/bin/env python3
"""Prep verification for the n11-30688 battery stake (u63-band rank 252).

Method (same frozen-CSV lineage as prep_30653.py / prep_30645.py,
1619z xcheck lineage): work from the LF working copy of the frozen u63
children CSV; content-identity confirmed by reproducing keys-14593.txt
sha256 9808b511 byte-exact plus the published keys sha256 pins of the
staked classes (14711 aaf73ca0, 15540 311dea26, 16081 81e3cc40, 23769
5edd95f4, 28405 0b9ac7ec, 29198 ce95e649, 30625 21ecceb9, 30635
6715f7af prefix, 30645 9af41da1, 30653 fbf0a0c9). Then extract the
30688 keyset (published pin d358bbe3 from the 1945z queue prep
fe4b3f14), cross-check the citation-closable CSV (mandatory since
3ebb2134), and run not-citation-closable + current in-flight overlap
checks. In-flight/held set is now 16 batteries: the 12 of the 1835z
queue prep plus 30625 (1845z, 7fb1cf56), 30635 (1750z, 03ea67bd),
30645 (1950z, e6d890f9) and 30653 (2100z, 8682d20a, STOP_AT_WIN
hold - its keyset counts as held even though measurement is halted
pending the 556436 adjudication). 30688 was listed as a clean
0-overlap spare in the 1945z queue prep fe4b3f14 (checked there vs
14 batteries, before the 30645 and 30653 stakes); this prep re-runs
the full overlap discipline including both. Stake prep, 2100z lane.
"""
import hashlib, sys

KIT = "/home/user/knowledge/kyouen-research/_n11-12124-recovery53-kit"
PREPKIT = "/home/user/knowledge/kyouen-research/_n11-14672-battery-kit"
ROOT = "/home/user/work-30688/kit"
TARGET = "30688"
def sha256(b): return hashlib.sha256(b).hexdigest()

rows = []
with open(KIT + "/children-u63.csv") as f:
    header = f.readline().strip().split(",")
    for line in f:
        line = line.rstrip("\n")
        if line:
            rows.append(line.split(","))
assert header == ["priority","s5_index","key","legal","serves_count",
                  "serves_classes","serves_unknown_counts",
                  "is_1500z_winchild_key"], header
def extract(cls):
    sel = [r for r in rows if cls in r[5].split()]
    sel.sort(key=lambda r: int(r[0]))
    return sel
def keys_text(sel):
    return "".join("%s %s %s\n" % (r[1], r[2], r[3]) for r in sel)

# 1. working-copy identity + published pin reproduction
PINNED = {
    "14593": "9808b5111cf4c11fef82e3db3754c0f84fd4c35110b53496ff17774863ca12ed",
    "14711": "aaf73ca09306908338b1632f5879b012dbc5283ab9ce6a75a28b0a028ffaf800",
    "15540": "311dea26badb99f0ec99f32699281a037e4726e696178d57fb35c56795529bd4",
    "16081": "81e3cc40cf192515cf37c3d98a63915a264e91b10086f48eb2ccd5266ebcec7b",
    "23769": "5edd95f41df2adbb2b0a9bbfbbd82f450a7e83e15518f499955bc7689cf3569d",
    "28405": "0b9ac7ec796c4ded70e94906df555081978be8f7cfc67827c5c8b00e77a57609",
    "29198": "ce95e6499bd236c80146e55a4d59fb5674dd8a0a9944b93ed9eca5c208b96ace",
    "30625": "21ecceb9503afaa26938e76b81a8eb3ad90be14e4d980b81af38f468f474d48a",
    "30653": "fbf0a0c9107b69d934e5137cc8c56c71ef94926a450a3a0bdb0b6a0ff7bea72e",
}
PINNED_PREFIX = {"30635": "6715f7af", "30645": "9af41da1"}
allok = True
for cls, want in sorted(PINNED.items()):
    got = sha256(keys_text(extract(cls)).encode())
    ok = got == want
    print("PIN_%s" % cls, "PASS" if ok else "FAIL", got)
    if not ok: allok = False
for cls, pre in sorted(PINNED_PREFIX.items()):
    got = sha256(keys_text(extract(cls)).encode())
    ok = got.startswith(pre)
    print("PIN_%s" % cls, "PASS" if ok else "FAIL", got)
    if not ok: allok = False
if not allok: sys.exit(1)

# 2. extract target keyset
sel = extract(TARGET)
print("ROWS", len(sel))
txt = keys_text(sel)
h = sha256(txt.encode())
print("KEYS_SHA256", h)
print("KEYS_BYTES", len(txt.encode()))
want = "d358bbe34cfaf54587623bb84e6859bc2b8410590b4d760de7f14d1a1d221a47"
print("PIN_30688", "PASS" if h == want else "FAIL")
if h != want: sys.exit(1)
with open(ROOT + "/input/keys-30688.txt", "w") as f:
    f.write(txt)

kids = [r[1] for r in sel]; keys = [r[2] for r in sel]
print("DUP_KID", len(kids)-len(set(kids)), "DUP_KEY", len(keys)-len(set(keys)))
legal = [int(r[3]) for r in sel]
print("LEGAL min %d max %d mean %.6f" % (min(legal), max(legal), sum(legal)/len(legal)))
prio = [int(r[0]) for r in sel]
print("PRIORITY_RANGE", min(prio), max(prio))
wc = [r for r in sel if r[7] == "1"]
print("WINCHILD_ROWS", len(wc))

# 3. citation-closable CSV cross-check (mandatory since 3ebb2134)
cc_classes = set(); cc_witness = {}
with open(PREPKIT + "/input/citation-closable-u63.csv") as f:
    f.readline()
    for line in f:
        fl = line.rstrip("\n").split(",", 5)
        if len(fl) >= 4 and fl[0].strip():
            cc_classes.add(fl[1].strip())
            cc_witness[fl[1].strip()] = fl[3].strip()
print("CITATION_CLOSABLE_LISTED", TARGET in cc_classes,
      "(expect False = battery route required)")
if TARGET in cc_classes: sys.exit(1)
allw = set()
for v in cc_witness.values():
    allw.update(v.split(";"))
ov_wit = sorted(set(kids) & allw)
print("WITNESS_OVERLAP", len(ov_wit), ov_wit)

# 4. WIN overlap
winkeys = set()
with open(KIT + "/winkey-sweep-u63.csv") as f:
    f.readline()
    for line in f:
        fl = line.split(",")
        if fl and fl[0].strip(): winkeys.add(fl[0].strip())
post1515z = {"304116","496101","383911","885619","562666","292020"}
ov_win = sorted(set(keys) & winkeys)
ov_post = sorted(set(keys) & post1515z)
print("WINKEY_SWEEP_OVERLAP", len(ov_win), ov_win[:5])
print("POST1515Z_WIN_OVERLAP", len(ov_post), ov_post)

# 5. current in-flight keyset overlap (kid-level), 16 batteries
import os
os.makedirs(ROOT + "/prep", exist_ok=True)
kidset = set(kids)
for lane in ["12016", "14711", "12243", "12166", "14783", "15540",
             "16081", "17118", "20116", "23769", "28405", "29198",
             "30625", "30635", "30645", "30653"]:
    other = set(r[1] for r in extract(lane))
    with open(ROOT + "/prep/inflight-%s.kids" % lane, "w") as f:
        f.write("\n".join(sorted(other)) + "\n")
    ov = sorted(kidset & other)
    print("INFLIGHT_OVERLAP_%s %d %s" % (lane, len(ov), " ".join(ov)))

# 6. dual disclosure: serves_classes beyond TARGET
print("DUALS:")
for r in sel:
    cls = r[5].split()
    if len(cls) > 1:
        print("  %s {%s} p%s legal=%s" % (r[1], ",".join(cls), r[0], r[3]))
print("PREP PASS")
