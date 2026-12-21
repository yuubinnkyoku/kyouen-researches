#!/usr/bin/env python3
"""From-scratch re-derivation of the 1720z completion-kit manifest audit.

Input: output/audit-data.txt — raw evidence fetched from GitHub
(yuubinnkyoku/kyouen-researches, main @ dd35e2d3, 2026-12-13 ~17:15Z):
for each of the 8 lane-completion kits, the kit's MANIFEST-sha256 text
and the full tree file listing (dirs walked recursively over
input/output/scripts), plus the FINDING-3 mitigation block (mount copy
sha256 of the missing 16513 session-log-addendum.md).

The checker re-parses that data and re-derives, per kit:
  - manifest entry count, tree file count
  - MISSING_IN_TREE  (manifest-pinned paths absent from the tree =
    publication gaps, FINDING class)
  - UNPINNED_IN_TREE (tree files present but not manifest-pinned;
    informational, usually later additions without a manifest repin)
and asserts the expected audit results (hardcoded below, from the
session's live audit), so any drift between the recorded data and the
conclusions is caught. It also checks the FINDING-3 mitigation block
(mount sha256 == manifest pin).

Standard 11x11 empty board: UNKNOWN. No verdict is consumed; all rows
are adoption-pending scratch; WIN/LOSS adjudication is chain-owner
only. check.py / build.py were not run (no repo checkout in sandbox;
convention disclosure as in prior kits).
"""

import sys

OK = 0
BAD = 0


def ok(msg):
    global OK
    OK += 1
    print("ok: " + msg)


def bad(msg):
    global BAD
    BAD += 1
    print("BAD: " + msg)


EXPECTED = {
    "n11-16513-lane-completion-1000z-20261213":
        (18, 18, ["session-log-addendum.md"], []),
    "n11-16513-lane-completion-1050z-20261213":
        (20, 21, [], []),
    "n11-20418-lane-completion-1410z-20261213":
        (16, 17, [], []),
    "n11-7791-lane-completion-1200z-20261213":
        (16, 17, [], []),
    "n11-19299-lane-completion-0758z-20261213":
        (12, 13, [], []),
    "n11-20417-lane-completion-0815z-20261213":
        (12, 13, [], []),
    "n11-11779-lane-completion-0330z-20261212":
        (18, 19, [], []),
    "n11-20423-lane-completion-1000z-20261213":
        (44, 44,
         ["input/lane-output-gather-20423.txt", "output/raw-gate-passes.txt"],
         ["output/crosscheck-0800z-xcheck-closure.md"]),
}

data = open("output/audit-data.txt").read()

# ---- parse kit sections
kits = {}
cur = None
mode = None
for line in data.split("\n"):
    if line.startswith("##### KIT "):
        cur = line[len("##### KIT "):].strip()
        kits[cur] = {"manifest": [], "tree": []}
        mode = None
    elif line.startswith("#####"):
        cur = None
        mode = None
    elif cur and line == "----- MANIFEST-sha256":
        mode = "manifest"
    elif cur and line == "----- TREE FILES":
        mode = "tree"
    elif cur and line.startswith("-----"):
        mode = None
    elif cur and mode == "manifest":
        t = line.strip().split()
        if len(t) == 2:
            kits[cur]["manifest"].append(t[1].lstrip("./"))
    elif cur and mode == "tree":
        if line.strip():
            kits[cur]["tree"].append(line.strip())

if set(kits) == set(EXPECTED):
    ok("parsed 8 kit sections, names match expected set")
else:
    bad("kit sections parsed %s != expected" % sorted(kits))

print("== per-kit audit re-derivation")
for k, (em, et, emiss, eunp) in EXPECTED.items():
    if k not in kits:
        bad("missing section " + k)
        continue
    m = kits[k]["manifest"]
    t = kits[k]["tree"]
    tset = set(t)
    missing = sorted(p for p in m if p not in tset)
    unpinned = sorted(f for f in t
                     if f != "MANIFEST-sha256" and f not in set(m))
    if len(m) == em and len(t) == et:
        ok("%s counts manifest=%d tree=%d" % (k, len(m), len(t)))
    else:
        bad("%s counts manifest=%d tree=%d expected %d/%d" %
            (k, len(m), len(t), em, et))
    if missing == sorted(emiss):
        ok("%s MISSING_IN_TREE=%s" % (k, missing if missing else "[]"))
    else:
        bad("%s MISSING %s expected %s" % (k, missing, sorted(emiss)))
    if unpinned == sorted(eunp):
        ok("%s UNPINNED_IN_TREE=%s" % (k, unpinned if unpinned else "[]"))
    else:
        bad("%s UNPINNED %s expected %s" % (k, unpinned, sorted(eunp)))

# ---- FINDING-3 mitigation block
print("== FINDING-3 mitigation (16513 session-log-addendum.md)")
mount_sha = pin = None
for line in data.split("\n"):
    if line.startswith("mount-sha256:"):
        mount_sha = line.split(":", 1)[1].strip()
    elif line.startswith("manifest-pin:"):
        pin = line.split(":", 1)[1].strip()
if mount_sha and pin and mount_sha == pin:
    ok("mount copy sha256 %s == in-repo MANIFEST pin (FINDING-3 mitigated)" % mount_sha[:16] + "...")
else:
    bad("FINDING-3 mitigation block missing or mismatched (%s vs %s)" % (mount_sha, pin))
if pin == "bd9cd1331400015f15ce3ca18f9965699082ca69715c94aceab5c5d236ad9148":
    ok("FINDING-3 pin value matches the 1000z kit MANIFEST entry")
else:
    bad("FINDING-3 pin value unexpected")

print()
print("AUDIT_OK=%d AUDIT_BAD=%d" % (OK, BAD))
sys.exit(0 if BAD == 0 else 1)
