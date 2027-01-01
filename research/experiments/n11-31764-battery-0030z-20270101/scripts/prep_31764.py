#!/usr/bin/env python3
"""Stake-grade full prep for the class-31764 battery (0030z long-term lane,
first stake of the session; the 31762 battery is on STOP_AT_WIN
adjudication hold and its runner must not be restarted).

Claim of the u63 rank 254 spare from the 1945z queue prep fe4b3f14
(keys-31764.txt sha256 61fc8597...). 31764 was unblocked when 30688 ck5
(a0b480d3) published 905001 LOSS(2); its other dual with a measured
partner, 926832 {31762,31764}, was published by 31762 ck1 (7eda7947).
Both are SAME-ENGINE PRIORS (17025 cold re-measure + cross-kit node-exact
protocol). In-flight set re-verified with 19 batteries (the 18 of
prep_31762.py plus 31762 itself, now held).

Differences vs prep_31762.py (disclosed in claim.md):
  - PINNED adds the 31762 keys pin (5a9c6a34..., published 7eda7947).
  - WINKEY_SWEEP_OVERLAP and POST1515Z_WIN_OVERLAP are computed KID-based.
    prep_31762.py compared the winkey/post1515z KID sets against the KEY
    column (lo:hi strings), which is vacuously empty; the kid-based check
    is the intended one. Both interpretations are printed.
  - The children-CSV sha is documented in two forms: the as-published CRLF
    file (d334cc6a..., == the 1450z bandscan MANIFEST pin) and the
    LF-normalized variant (e7ada75e..., the pin quoted by the 31762 claim
    whose fetch path normalized line endings).
"""
import hashlib

ROOT = "/home/user/kit-31764"
CSV = ROOT + "/children-u63.csv"
WINCSV = ROOT + "/winkey-sweep-u63.csv"
CCCSV = ROOT + "/citation-closable-u63.csv"

TARGETS = ["31764"]
PINNED = {
    "14593": "9808b5111cf4c11fef82e3db3754c0f84fd4c35110b53496ff17774863ca12ed",
    "14711": "aaf73ca09306908338b1632f5879b012dbc5283ab9ce6a75a28b0a028ffaf800",
    "15540": "311dea26badb99f0ec99f32699281a037e4726e696178d57fb35c56795529bd4",
    "16081": "81e3cc40cf192515cf37c3d98a63915a264e91b10086f48eb2ccd5266ebcec7b",
    "23769": "5edd95f41df2adbb2b0a9bbfbbd82f450a7e83e15518f499955bc7689cf3569d",
    "28405": "0b9ac7ec796c4ded70e94906df555081978be8f7cfc67827c5c8b00e77a57609",
    "29198": "ce95e6499bd236c80146e55a4d59fb5674dd8a0a9944b93ed9eca5c208b96ace",
    "30625": "21ecceb9503afaa26938e76b81a8eb3ad90be14e4d980b81af38f468f474d48a",
    "30635": "6715f7af07864c462677718357eb8bf7c404ac48d24a85497929c5722a253ead",
    "30645": "9af41da106652b272914e01e61c11767885d38623a2fdb934888be2ed1ddb50d",
    "30653": "fbf0a0c9107b69d934e5137cc8c56c71ef94926a450a3a0bdb0b6a0ff7bea72e",
    "30688": "d358bbe34cfaf54587623bb84e6859bc2b8410590b4d760de7f14d1a1d221a47",
    "31762": "5a9c6a34ee5e744baa3a3ca8fcd3bbfa5da2693051fc06f00369efbf1b4d3280",
}
# current in-flight / held batteries (2027-01-01 00:3xZ main state):
# runners alive: 23769 (r7), 30645 (r2) as of the 2345z session close;
# 30688 runner r1 ended after ck5 (a0b480d3); 31762 STOP_AT_WIN held
# (adjudication-pending, runner restart prohibited); 33673 STOP_AT_WIN held;
# earlier staked batteries (runners ended, keysets still theirs): 12016,
# 12243, 12166, 14783, 17118, 14711, 29198, 15540, 16081, 20116, 28405,
# 30625, 30635, 30653
INFLIGHT = ["12016", "14711", "12243", "12166", "14783", "15540", "16081",
            "17118", "20116", "23769", "28405", "29198", "30625", "30635",
            "30645", "30653", "30688", "31762", "33673"]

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

# 1. pin reproduction (extraction method identity)
allpin_ok = True
for cls, want in sorted(PINNED.items()):
    got = sha256(keys_text(extract(cls)).encode())
    ok = got == want and len(extract(cls)) == 63
    print("PIN_%s" % cls, "PASS" if ok else "FAIL", got)
    if not ok:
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

# 4. in-flight kids
inflight_kids = {}
for lane in INFLIGHT:
    inflight_kids[lane] = set(r[1] for r in extract(lane))
    print("INFLIGHT_KIDS_%s" % lane, len(inflight_kids[lane]))

# 5. per-target checks
for cls in TARGETS:
    print("=== TARGET %s ===" % cls)
    sel = extract(cls)
    txt = keys_text(sel)
    h = sha256(txt.encode())
    kids = [r[1] for r in sel]
    keys = [r[2] for r in sel]
    legal = [int(r[3]) for r in sel]
    prio = [int(r[0]) for r in sel]
    wc = [r for r in sel if r[7].rstrip("\r") == "1"]
    listed = cls in cc_classes
    ov_wit = sorted(set(kids) & allw)
    ov_win_kid = sorted(set(kids) & winkeys)
    ov_win_key = sorted(set(keys) & winkeys)
    ov_post_kid = sorted(set(kids) & post1515z)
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
    print("CITATION_CLOSABLE_LISTED", listed)
    print("WITNESS_OVERLAP", len(ov_wit), ov_wit)
    print("WINKEY_SWEEP_OVERLAP_KID", len(ov_win_kid), ov_win_kid)
    print("WINKEY_SWEEP_OVERLAP_KEY_LEGACY", len(ov_win_key), ov_win_key[:5])
    print("POST1515Z_WIN_OVERLAP_KID", len(ov_post_kid), ov_post_kid)
    print("INFLIGHT_OVERLAP_TOTAL",
          sum(len(v) for v in overlaps.values()), overlaps)
    print("DUALS", len(duals))
    for r in duals:
        print("  %s {%s} p%s legal=%s" % (r[1], ",".join(r[5].split()),
                                          r[0], r[3]))
