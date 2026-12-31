#!/usr/bin/env python3
"""Prep verification for the n11-20116 battery stake (u63-band rank 234).

Method (1619z xcheck lineage, same as prep_17118.py): work from the LF
working copy of the frozen u63 children CSV; content-identity confirmed
by reproducing keys-14593.txt sha256 9808b511 byte-exact. Then extract
the 20116 keyset, verify against the 1717z staged sha256 9dcaf5b1
(queue prep 231-235 note d4e1b542), and run not-citation-closable +
current in-flight overlap checks (12016 / 14711 / 12243 / 12166 /
14783 / 15540 / 16081 / 17118) + dual disclosure.
"""
import hashlib, sys

KIT = "/home/user/knowledge/kyouen-research/_n11-12124-recovery53-kit"
ROOT = "/home/user/work-20116"
TARGET = "20116"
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

# 2. extract target keyset and compare with staged sha256
sel = extract(TARGET)
print("ROWS", len(sel))
txt = "".join("%s %s %s\n" % (r[1], r[2], r[3]) for r in sel)
h = sha256(txt.encode())
print("KEYS_SHA256", h)
staged = "9dcaf5b1fa61ea800b0fdd1d4b8c5e1b95cb3a2c1b68101900c52b5bf82b855c"
print("STAGED_MATCH", "PASS" if h == staged else "FAIL")
if h != staged: sys.exit(1)
with open(ROOT + "/keys-20116.txt", "w") as f:
    f.write(txt)

kids = [r[1] for r in sel]; keys = [r[2] for r in sel]
print("DUP_KID", len(kids)-len(set(kids)), "DUP_KEY", len(keys)-len(set(keys)))
legal = [int(r[3]) for r in sel]
print("LEGAL min %d max %d mean %.6f" % (min(legal), max(legal), sum(legal)/len(legal)))
prio = [int(r[0]) for r in sel]
print("PRIORITY_RANGE", min(prio), max(prio))
wc = [r for r in sel if r[7] == "1"]
print("WINCHILD_ROWS", len(wc))

# 3. WIN overlap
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

# 4. current in-flight keyset overlap (kid-level)
kidset = set(kids)
for lane in ["12016", "14711", "12243", "12166", "14783", "15540", "16081", "17118"]:
    other = set(open(ROOT + "/prep/inflight-%s.kids" % lane).read().split())
    ov = sorted(kidset & other)
    print("INFLIGHT_OVERLAP_%s %d %s" % (lane, len(ov), " ".join(ov)))

# 5. dual disclosure: serves_classes beyond TARGET
print("DUALS:")
for r in sel:
    cls = r[5].split()
    if len(cls) > 1:
        print("  %s {%s} p%s legal=%s" % (r[1], ",".join(cls), r[0], r[3]))
