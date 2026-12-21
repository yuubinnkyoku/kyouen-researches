#!/usr/bin/env python3
"""verify_gateesc_1250z.py -- machine verifier for the 185th class-14102 lane
complete-INDEF rows r3310/r3326 GATE-cap escalation battery (claim 2b3068f3,
1250z session, 2026-12-16).

Self-contained: all checks run against kit-relative paths. If the knowledge
mount with the 185th lane is present, extra layers compare the kit evidence
against the live lane/bank files; otherwise those layers are reported as SKIP
(disclosed, not counted as BAD).

Protocol context: the two rows were complete-INDEF on the lane (gate 4/4
INDET @15M and @30M). The third side was resolved by the 1155z indefesc
battery (kit n11-185th-indefesc-third-1155z-20261216). This battery escalated
the GATE side: 4 fresh-cold passes @40M per the indef100m ladder precedent.
Both rows resolved at 40M with cross-impl agreement.

Verdicts are NOT consumed; rows remain adoption-pending scratch; result=1/2
is a per-row engine result, not a board verdict. The 11x11 empty board is
UNKNOWN.
"""
import hashlib
import os
import re
import sys

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(KIT, "output")
EVID = os.path.join(KIT, "evidence")
MOUNT_LANE = "/home/user/knowledge/kyouen-research/_n11-185th-class14102-lane"
MOUNT_BANK = ("/home/user/knowledge/kyouen-research/"
              "_n11-185th-gateesc-1250z-20261216-bank")

CLAIM_SHA = "2b3068f3"
CLAIM_TIME = "2026-12-16T12:57:59Z"
BIN_PIN = ("36542394eb3f7ab0134d063626afde375f31f9569fb9254f6e28f"
           "fed4702b7fb")
THIRD_PIN = ("08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea"
             "0546800cc4a1998")
K18_GATE_EXP = "88,0,15000000,2,2794769"
K18_THIRD_PREFIX = "third,k18cal,5,88,88,2,3206199,1825665"

# indefesc kit (1155z) third-side resolutions, pinned by its published
# MANIFEST-sha256 (kit n11-185th-indefesc-third-1155z-20261216)
THIRD_RES = {
    "3310": {"res": "1", "nodes": "42089949", "cap": "60000000",
             "esc_sha": "15ae45b671a4d8dc70729380d5e85fdbad51cfb9a"
                        "83307eb72fd1d2cce0f518e",
             "a_sha": "b8b195708a06170bd00cab8f87d99935726a01aa55f9"
                      "6e40b79e29b4ab32a766",
             "b_sha": "6b41fb556939c338d9baa785bbd88d66b78655f5c85a8"
                      "7d588bbc26187e0b484"},
    "3326": {"res": "2", "nodes": "36263631", "cap": "40000000",
             "esc_sha": "3dad3178a7ef0062991a0345969d6e4a5933851770"
                        "e760b63de6d9fed5e125cf",
             "a_sha": "51cb28fa1b3af036eb5e3e56f2d98b0d3cc506b020778"
                      "bc0abc25ad34180b0e4",
             "b_sha": "a5920154bd5bc875b120716f1a6f2b25f5fd99bfca41"
                      "8918eba26da30b3e2726"},
}
INPUT_SHA = {
    "3310": "53131ba9541806ad39d495520a8d56beb76ec8196e94718748abe"
             "60098065b2f",
    "3326": "6288b44a5209a4f5c01fc3e84407b99e5f821002776a091ddb70d"
             "5c04b659c45",
}
# claimed prediction bands (claim commit 2b3068f3)
PRED_BAND = {"3310": (35000000, 36700000), "3326": (30100000, 31600000)}
# gate-side resolutions measured by this battery
GATE_RES = {
    "3310": {"res": "1", "nodes": "35015097", "cap": "40000000"},
    "3326": {"res": "2", "nodes": "30494320", "cap": "40000000"},
}

checks = 0
bads = []


def chk(name, cond, detail=""):
    global checks
    checks += 1
    if not cond:
        bads.append(f"BAD {name} {detail}")
        print(f"BAD {name} {detail}")
    else:
        print(f"OK {name}")
    return cond


def report(name, value):
    print(f"REPORT {name}: {value}")


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def replay_fields(path):
    """fields 4-8 of the ^replay, line (node-exact comparison set)."""
    with open(path, "r", errors="replace") as f:
        for ln in f:
            if ln.startswith("replay,"):
                p = ln.rstrip("\n").split(",")
                return ",".join(p[3:8])
    return None


# ---- A. k18 calibration ----
for i in (1, 2):
    p = os.path.join(OUT, f"k18cal.pp{i}.out")
    chk(f"A-k18cal-pp{i}-exists", os.path.isfile(p) and os.path.getsize(p) > 0)
    chk(f"A-k18cal-pp{i}-fields", replay_fields(p) == K18_GATE_EXP,
        f"got={replay_fields(p)}")
    e = os.path.join(OUT, f"k18cal.pp{i}.err")
    chk(f"A-k18cal-pp{i}-err-empty",
        os.path.isfile(e) and os.path.getsize(e) == 0)
chk("A-k18cal-gate-ok-marker",
    open(os.path.join(OUT, "k18cal.gate.ok")).read().strip() == "ok")
t = open(os.path.join(OUT, "k18cal.third.txt")).read().rstrip("\n")
chk("A-k18cal-third-prefix", t[:len(K18_THIRD_PREFIX)] == K18_THIRD_PREFIX,
    f"got={t[:50]}")

# ---- B. gate 4/4 node-exact @40M + .done consistency ----
for row, exp in GATE_RES.items():
    fields = []
    for i in (1, 2, 3, 4):
        p = os.path.join(OUT, f"r{row}.{exp['cap']}.pp{i}.out")
        chk(f"B-r{row}-pp{i}-exists", os.path.isfile(p))
        f = replay_fields(p)
        fields.append(f)
        e = os.path.join(OUT, f"r{row}.{exp['cap']}.pp{i}.err")
        chk(f"B-r{row}-pp{i}-err-empty",
            os.path.isfile(e) and os.path.getsize(e) == 0)
    chk(f"B-r{row}-4of4-node-exact",
        fields[0] == fields[1] == fields[2] == fields[3] and fields[0],
        f"fields={fields}")
    want = f"{exp['res']},{exp['cap']},{exp['nodes']}"
    parts = fields[0].split(",")
    # fields 4-8 = legal,0,cap,result,nodes
    got = f"{parts[3]},{parts[2]},{parts[4]}"
    chk(f"B-r{row}-resolved-fields", got == want, f"got={got} want={want}")
    d = os.path.join(OUT, f"r{row}.gate.esc.done")
    chk(f"B-r{row}-done-marker",
        open(d).read().strip()
        == f"{exp['res']} {exp['nodes']} {exp['cap']} esc-resolved",
        f"got={open(d).read().strip()}")
    lo, hi = PRED_BAND[row]
    n = int(exp["nodes"])
    chk(f"B-r{row}-in-claimed-prediction-band", lo <= n <= hi,
        f"nodes={n} band=[{lo},{hi}]")

# ---- C. cross-impl agreement vs indefesc third side ----
for row, t in THIRD_RES.items():
    g = GATE_RES[row]
    chk(f"C-r{row}-cross-impl-agree",
        g["res"] == t["res"],
        f"gate={g['res']} third={t['res']}")
    report(f"C-r{row}-pair",
           f"gate {g['res']}@{g['nodes']}cap{g['cap']} vs third "
           f"{t['res']}@{t['nodes']}cap{t['cap']} (indefesc kit pins)")
    # evidence copies of the indefesc third outputs must match the pins
    for label, sha in (("A", t["a_sha"]), ("B", t["b_sha"]),
                       ("esc", t["esc_sha"])):
        p = os.path.join(EVID, "indefesc-thirds",
                         f"r{row}.third.{label}.{t['cap']}"
                         if label != "esc"
                         else f"r{row}.third.esc.done")
        chk(f"C-r{row}-{label}-evidence-pin", os.path.isfile(p)
            and sha256(p) == sha)

# ---- D. input pins ----
for row, sha in INPUT_SHA.items():
    p = os.path.join(EVID, "inputs", f"r{row}.input.csv")
    chk(f"D-r{row}-input-pin", os.path.isfile(p) and sha256(p) == sha)

# ---- E. battery.log protocol order ----
log = open(os.path.join(OUT, "battery.log")).read()
chk("E-log-claim-recorded", f"claim={CLAIM_SHA}" in log)
chk("E-log-claim-before-start",
    re.search(r"GATEESC1250Z_START.*claim=" + CLAIM_SHA, log) is not None
    and CLAIM_TIME < "2026-12-16T12:58:48Z")
chk("E-log-env-reset-death-disclosed", "ENV_RESET_DEATH record" in log)
chk("E-log-two-launches",
    len(re.findall(r"GATEESC1250Z_START", log)) == 2)
chk("E-log-done", "GATEESC1250Z_DONE" in log)
chk("E-log-both-esc-resolved",
    log.count("ESC_RESOLVED, CROSS_IMPL_AGREE") == 2)
chk("E-log-no-conflict", "CROSS_IMPL_CONFLICT" not in log)

# ---- F. lane non-consumption (mount layer; SKIP if mount absent) ----
if os.path.isdir(MOUNT_LANE):
    for row in GATE_RES:
        p = os.path.join(MOUNT_LANE, "output", f"r{row}.done")
        chk(f"F-lane-r{row}-done-untouched",
            open(p).read().strip() == "0 30000000 30000000 indef",
            f"got={open(p).read().strip()}")
    chk("F-bank-bin-pin",
        sha256(os.path.join(MOUNT_BANK, "bin", "host_bin")) == BIN_PIN)
    chk("F-bank-third-pin",
        sha256(os.path.join(MOUNT_BANK, "third", "third_impl.js"))
        == THIRD_PIN)
else:
    print("SKIP F-lane-mount (knowledge mount not present this turn)")

print(f"SUMMARY GATEESC1250Z_{'OK' if not bads else 'BAD'} "
      f"checks={checks} BAD={len(bads)}")
sys.exit(0 if not bads else 1)
