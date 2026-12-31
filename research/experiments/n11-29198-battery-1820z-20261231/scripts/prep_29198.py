#!/usr/bin/env python3
"""Prep verification for the n11-29198 battery stake (u63-band rank 240).

Method (1619z xcheck lineage, same as prep_23769.py): work from the LF
working copy of the frozen u63 children CSV; content-identity confirmed
by reproducing keys-14593.txt sha256 9808b511 byte-exact. Then extract
the 29198 keyset, verify against the 1717z staged sha256 0b9ac7ec
(queue prep 236-240 note 3ebb2134, keys-29198-prep.txt byte-exact),
cross-check the citation-closable CSV (mandatory since 3ebb2134),
and run not-citation-closable + current in-flight overlap checks
(12016 / 14711 / 12243 / 12166 / 14783 / 15540 / 16081 / 17118 /
20116 / 23769) + dual disclosure.
"""
import hashlib, sys

KIT = "/home/user/knowledge/kyouen-research/_n11-12124-recovery53-kit"
PREPKIT = "/home/user/knowledge/kyouen-research/_n11-14672-battery-kit"
ROOT = "/home/user/work-29198"
TARGET = "29198"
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

# 1. working-copy identity
rep = extract("14593")
rep_txt = "".join("%s %s %s\n" % (r[1], r[2], r[3]) for r in rep)
got = sha256(rep_txt.encode())
want = "9808b5111cf4c11fef82e3db3754c0f84fd4c35110b53496ff17774863ca12ed"
print("WORKCOPY_IDENTITY_14593", "PASS" if got == want else "FAIL", got)
if got != want: sys.exit(1)

# 2. extract target keyset and compare with staged sha256 (byte-exact)
sel = extract(TARGET)
print("ROWS", len(sel))
txt = "".join("%s %s %s\n" % (r[1], r[2], r[3]) for r in sel)
h = sha256(txt.encode())
staged = "ce95e6499bd236c80146e55a4d59fb5674dd8a0a9944b93ed9eca5c208b96ace"
print("KEYS_SHA256", h)
print("STAGED_MATCH", "PASS" if h == staged else "FAIL")
if h != staged: sys.exit(1)
staged_bytes = open(PREPKIT + "/input/keys-%s-prep.txt" % TARGET, "rb").read()
print("STAGED_BYTE_EXACT", "PASS" if staged_bytes == txt.encode() else "FAIL")
if staged_bytes != txt.encode(): sys.exit(1)
with open(ROOT + "/input/keys-29198.txt", "w") as f:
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
# witness ids must not appear in our keyset either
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

# 5. current in-flight keyset overlap (kid-level)
kidset = set(kids)
for lane in ["12016", "14711", "12243", "12166", "14783", "15540",
             "16081", "17118", "20116", "23769", "28405"]:
    other = set(open(ROOT + "/prep/inflight-%s.kids" % lane).read().split())
    ov = sorted(kidset & other)
    print("INFLIGHT_OVERLAP_%s %d %s" % (lane, len(ov), " ".join(ov)))

# 6. dual disclosure: serves_classes beyond TARGET
print("DUALS:")
for r in sel:
    cls = r[5].split()
    if len(cls) > 1:
        print("  %s {%s} p%s legal=%s" % (r[1], ",".join(cls), r[0], r[3]))
