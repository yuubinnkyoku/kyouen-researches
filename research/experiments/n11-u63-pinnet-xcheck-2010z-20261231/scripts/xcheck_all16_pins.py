#!/usr/bin/env python3
"""Full pin-net cross-check: the frozen u63 children CSV reproduces
byte-exact the published keys sha256 of ALL 15 in-flight/held batteries
plus the 1619z xcheck anchor 14593 (16 pins total).

Six of the fifteen battery pins were previously only kid-level
(12016 / 12243 / 12166 / 14783 / 17118 / 20116, staked before the 1835z
prep lineage); this check fetches their published battery keys files
from main, pins their sha256, and verifies the frozen-CSV extraction
against them. With this, every in-flight battery keyset, every published
prep keyset (1835z 655a97c4 / 1845z fe4b3f14 / 1955z a8a8031d / 2000z
6a09ea81), and the anchor reproduce byte-exact from one frozen CSV
(sha256 e7ada75e64c2728604745d1fa4ca447e4708c89f763b17ed32c7e073dea97bf0).

Published keys-file sources on main (fetched and hashed 2026-12-31
~2005Z, ref 6a09ea81):
- 12016: research/experiments/n11-12016-battery-0510z-20261229/input/keys-12016.txt
- 12243: research/experiments/n11-12243-battery-1913z-20261229/input/keys-12243.txt
- 12166: research/experiments/n11-12166-battery-1552z-20261229/input/keys-12166.txt
- 14783: research/experiments/n11-14783-battery-0420z-20261231/input/keys-14783.txt
- 17118: research/experiments/n11-17118-battery-1610z-20261231/input/keys-17118.txt
- 20116: research/experiments/n11-20116-battery-1700z-20261231/input/keys-20116.txt
  (byte-identical copy also at n11-20116-wincand-xcheck-1750z-20261231)

Verification note, NOT a stake claim. 11x11 empty board UNKNOWN.
Verdicts NOT consumed. WIN/LOSS adjudication is the chain owner's
exclusive right.
"""
import hashlib

CSV = "/home/user/work-u63-xcheck/children-u63.csv"

# all full sha256 pins; sources: 1619z xcheck anchor, stake/prep commits,
# and the published battery keys files listed in the docstring
PINS = {
    "14593": ("9808b5111cf4c11fef82e3db3754c0f84fd4c35110b53496ff17774863ca12ed",
              "1619z xcheck anchor"),
    "12016": ("0417ff4f99f14f4a610259e0b522e6c0265404814b9b4533462a4a1f5a7d593e",
              "battery-0510z-20261229 keys file"),
    "12243": ("3b76cba1937fd20f003ce98a80ab3d1b29e5f780f93887f753c84f1a8488de73",
              "battery-1913z-20261229 keys file"),
    "12166": ("b10d177c1d2d5b32501ad9dc7cb09358589282614fc997a83664d8fc843eb9ba",
              "battery-1552z-20261229 keys file"),
    "14783": ("be215c32fa36947da16245315591e4b0c300172773ed674293abf15d44017d77",
              "battery-0420z-20261231 keys file"),
    "17118": ("d4461b2c76ff3af15017a5c4761506e55459db90a544daa91adf80a64e62e118",
              "battery-1610z-20261231 keys file"),
    "20116": ("9dcaf5b1fa61ea800b0fdd1d4b8c5e1b95cb3a2c1b68101900c52b5bf82b855c",
              "battery-1700z-20261231 keys file"),
    "14711": ("aaf73ca09306908338b1632f5879b012dbc5283ab9ce6a75a28b0a028ffaf800",
              "stake pin (1750z lane)"),
    "15540": ("311dea26badb99f0ec99f32699281a037e4726e696178d57fb35c56795529bd4",
              "stake pin (held, STOP_AT_WIN)"),
    "16081": ("81e3cc40cf192515cf37c3d98a63915a264e91b10086f48eb2ccd5266ebcec7b",
              "stake pin (held, STOP_AT_WIN)"),
    "23769": ("5edd95f41df2adbb2b0a9bbfbbd82f450a7e83e15518f499955bc7689cf3569d",
              "stake pin (1800z lane)"),
    "28405": ("0b9ac7ec796c4ded70e94906df555081978be8f7cfc67827c5c8b00e77a57609",
              "stake pin (STOP_AT_WIN)"),
    "29198": ("ce95e6499bd236c80146e55a4d59fb5674dd8a0a9944b93ed9eca5c208b96ace",
              "stake pin (1800z lane)"),
    "30625": ("21ecceb9503afaa26938e76b81a8eb3ad90be14e4d980b81af38f468f474d48a",
              "1835z prep 655a97c4 / stake 7fb1cf56"),
    "30635": ("6715f7af07864c462677718357eb8bf7c404ac48d24a85497929c5722a253ead",
              "stake 03ea67bd lineage (prefix pin, now full)"),
    "30645": ("9af41da106652b272914e01e61c11767885d38623a2fdb934888be2ed1ddb50d",
              "1915z prep 8dd9e92a / 1950z stake e6d890f9"),
}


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


all_ok = True
for cls in sorted(PINS):
    want, src = PINS[cls]
    sel = extract(cls)
    got = sha256(keys_text(sel).encode())
    ok = (got == want) and len(sel) == 63
    print("PIN_%s" % cls, "PASS" if ok else "FAIL", got, "(%s)" % src)
    if not ok:
        all_ok = False
if not all_ok:
    raise SystemExit("PIN VERIFICATION FAILED")
print("ALL_16_PINS PASS")
print("PIN_NET: anchor + all 15 in-flight/held batteries byte-exact")
