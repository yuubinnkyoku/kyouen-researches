#!/usr/bin/env python3
"""xcheck_indefesc_1230z.py -- independent third-party xcheck of the
185th class-14102 lane indef-row third-cap escalation battery kit
(n11-185th-indefesc-third-1155z-20261216, claim 5919d76d, 1155z session).

Layers (no 1155z kit verifier code is imported; all checks are
re-implemented from the published README/MANIFEST and primary sources):
  X0  fetch integrity: every kit file re-hashed against the published
      MANIFEST-sha256 (43 files).
  X1  verifier rerun: scripts/verify_indefesc_1155z.py executed 3x on
      the fetched stage; byte-compare against output/verify-run{1,2,3}.
  X2  raw cross-checks: evidence/lane-raws vs the live 185th lane on
      the knowledge mount (20 files); output/ vs the 1155z battery
      bank on the mount (15 files); facts-4rows vs the lane facts.
  X3  claim ordering: claim 5919d76d (11:59:42Z, recorded in
      evidence/claim-commit.json) precedes the first battery
      measurement (12:00:30Z in battery.log).
  XR  re-measure: this session's independent cold re-measurement
      (scripts/remeasure_1230z.sh, output/remeasure/) compared with
      the kit outputs on fields 1-8,10- (wallS field 9 excluded).

Verdicts are NOT consumed; rows remain adoption-pending scratch;
result=1/2 is a per-row engine result, not a board verdict. The
11x11 empty board remains UNKNOWN."""
import os, re, sys, json, hashlib, subprocess

X = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(X, "stage", "kit")
MOUNT = "/home/user/knowledge/kyouen-research"
LANE = f"{MOUNT}/_n11-185th-class14102-lane"
BANK = f"{MOUNT}/_n11-185th-indefesc-third-1155z-20261216-bank"

checks = 0
bads = []
def chk(name, exp, got):
    global checks
    checks += 1
    if exp != got:
        bads.append(f"BAD {name} exp={exp!r} got={got!r}")
        print(f"BAD {name} exp={exp!r} got={got!r}")
    else:
        print(f"OK {name}")

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def fields(path, spec):
    with open(path) as f:
        parts = f.read().strip().split(",")
    return [parts[i - 1] for i in spec]

# --- X0: manifest rehash ---
mani = {}
for line in open(os.path.join(KIT, "MANIFEST-sha256")):
    h, f = line.split()
    mani[f] = h
chk("X0-manifest-entries", 43, len(mani))
x0_bad = []
for f, h in sorted(mani.items()):
    p = os.path.join(KIT, f)
    if not os.path.isfile(p):
        x0_bad.append(f + " missing")
    elif sha256(p) != h:
        x0_bad.append(f + " hash")
chk("X0-all-files-match", [], x0_bad)

# --- X1: verifier rerun 3x, byte-compare with published runs ---
for i in (1, 2, 3):
    r = subprocess.run(
        ["python3", os.path.join(KIT, "scripts", "verify_indefesc_1155z.py")],
        cwd=KIT, capture_output=True, text=True)
    chk(f"X1-run{i}-rc", 0, r.returncode)
    chk(f"X1-run{i}-stderr", "", r.stderr)
    pub = open(os.path.join(KIT, "output", f"verify-run{i}.txt")).read()
    chk(f"X1-run{i}-byte-identical", True, r.stdout == pub)
chk("X1-summary-line", "SUMMARY INDEFESC1155Z_OK checks=71 BAD=0",
    [l for l in open(os.path.join(KIT, "output", "verify-run1.txt")) if l.startswith("SUMMARY")][0].strip())

# --- X2: raw cross-checks vs live mount ---
rows = ["3294", "3310", "3326", "3333"]
x2_bad = []
for r in rows:
    for f in [f"r{r}.done", f"r{r}.third.A.15000000", f"r{r}.third.A.30000000", f"r{r}.third.done"]:
        a = os.path.join(KIT, "evidence", "lane-raws", f)
        b = os.path.join(LANE, "output", f)
        if open(a, "rb").read() != open(b, "rb").read():
            x2_bad.append(f)
    a = os.path.join(KIT, "evidence", "lane-raws", f"r{r}.input.csv")
    b = os.path.join(LANE, "input", f"r{r}.input.csv")
    if open(a, "rb").read() != open(b, "rb").read():
        x2_bad.append(f"r{r}.input.csv")
chk("X2-evidence-vs-lane", [], x2_bad)

x2b_bad = []
bank_files = sorted(os.listdir(os.path.join(BANK, "output")))
chk("X2-bank-file-count", 15, len(bank_files))
for f in bank_files:
    a = os.path.join(BANK, "output", f)
    b = os.path.join(KIT, "output", f)
    if not os.path.isfile(b) or open(a, "rb").read() != open(b, "rb").read():
        x2b_bad.append(f)
chk("X2-bank-vs-kit-output", [], x2b_bad)

# facts vs lane facts file
lane_facts = {}
for line in open(os.path.join(LANE, "input", "rows3284-3339-facts.txt")):
    p = line.strip().split(",")
    if len(p) == 3:
        lane_facts[p[0]] = (p[1], p[2])
kit_facts = {}
for line in open(os.path.join(KIT, "evidence", "facts-4rows.txt")):
    p = line.strip().split(",")
    if len(p) == 3:
        kit_facts[p[0]] = (p[1], p[2])
chk("X2-facts-vs-lane", {r: lane_facts[r] for r in rows}, kit_facts)

# --- X3: claim ordering ---
cc = json.load(open(os.path.join(X, "evidence", "claim-commit.json")))
chk("X3-claim-sha", "5919d76da3405e01bf7cdf150363763031995333", cc["sha"])
chk("X3-claim-date", "2026-12-16T11:59:42Z", cc["date"])
first = open(os.path.join(KIT, "output", "battery.log")).readline()
chk("X3-claim-before-measure", True,
    first.startswith("2026-12-16 12:00:30") and cc["date"] < "2026-12-16T12:00:30Z")
chk("X3-claim-ref-in-log", True, "claim=5919d76d" in first)

# --- XR: independent re-measure comparison (fields 1-8,10-, wallS excluded) ---
RM = os.path.join(X, "output", "remeasure")
pairs = [
    ("r3294.third.A.40000000",), ("r3294.third.B.40000000",),
    ("r3333.third.A.40000000",), ("r3333.third.B.40000000",),
    ("r3310.third.A.40000000",), ("r3310.third.A.60000000",),
    ("r3310.third.B.60000000",),
    ("r3326.third.A.40000000",), ("r3326.third.B.40000000",),
]
spec = [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 14, 15]
for (f,) in pairs:
    a = os.path.join(RM, f)
    b = os.path.join(KIT, "output", f)
    if not os.path.isfile(a):
        chk(f"XR-{f}", "present", "MISSING in re-measure output")
        continue
    chk(f"XR-{f}", fields(b, spec), fields(a, spec))
# k18cal prefix + internals
k = open(os.path.join(RM, "k18cal.third.txt")).read().strip()
chk("XR-k18cal-prefix", "third,k18cal,5,88,88,2,3206199,1825665", k[:38])
chk("XR-k18cal-internals", ["quads=95670", "ttOverwrites=66792", "memoPower=22"],
    fields(os.path.join(RM, "k18cal.third.txt"), [13, 14, 15]))

print()
if bads:
    print(f"XCHECK1230Z_BAD checks={checks} BAD={len(bads)}")
    sys.exit(1)
print(f"XCHECK1230Z_OK checks={checks} BAD=0")
sys.exit(0)
