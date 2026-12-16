#!/usr/bin/env python3
"""Independent third-party verification of the x5current-1440z kit (and its
1240z / 1352z predecessors), from PUBLISHED walk-indexes only (no mount).

Layers:
  X0  MANIFEST re-hash of every fetched kit file
  XA  walk-index integrity: line counts + sha256 vs published pins
  XB  open-set facts from the 14:41Z walk: 6 far rows absent, 6 partners
      measured (gate .done + third), r3087/r1515 closed, r634/r2026/r26286
  XC  1240z->1440z diff: +174 new / 0 gone, per-directory attribution
  XD  birth boundary of r63237/r18018 from the published 13:52Z walk
      (absent there, partners r3093/r3101 absent there; all present at 14:41Z)
"""
import hashlib, sys, os, re

K1440 = os.environ.get("XCHK_1440KIT", "/home/user/work/kx5-1440z")
W1240 = os.environ.get("XCHK_W1240", "/home/user/work/kx5-1240z-walk.txt")
W1352 = os.environ.get("XCHK_W1352", "/home/user/work/kx5-1352z-walk.txt")

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

checks = []
def chk(name, cond, detail=""):
    checks.append((name, bool(cond), detail))

# ---------- X0: MANIFEST re-hash ----------
ok = bad = 0
for line in open(f"{K1440}/MANIFEST-sha256"):
    line = line.strip()
    if not line:
        continue
    h, p = line.split("  ", 1)
    p = p.lstrip("./")
    path = f"{K1440}/{p}"
    if not os.path.exists(path):
        chk(f"X0 {p}", False, "missing"); bad += 1; continue
    if sha(path) == h:
        ok += 1
    else:
        chk(f"X0 {p}", False, sha(path)[:12]); bad += 1
chk("X0 MANIFEST re-hash all fetched files (incl walk-index b47cd116...)",
    bad == 0, f"ok={ok} bad={bad}")

# ---------- XA: walk integrity ----------
w1440 = open(f"{K1440}/evidence/walk-index-1440z.txt").read().rstrip("\n").split("\n")
w1240 = open(W1240).read().rstrip("\n").split("\n")
w1352 = open(W1352).read().rstrip("\n").split("\n")
chk("XA1 1440z walk 6,959 lines", len(w1440) == 6959, str(len(w1440)))
chk("XA2 1440z walk sha256 b47cd116...", sha(f"{K1440}/evidence/walk-index-1440z.txt").startswith("b47cd116"), "")
chk("XA3 1240z walk sha256 c0de406c... (published 1240z kit pin)",
    sha(W1240).startswith("c0de406c"), "")
chk("XA4 1352z walk sha256 f9fd4d88... (published 1400z kit pin)",
    sha(W1352).startswith("f9fd4d88"), "")
chk("XA5 1352z walk 6,882 lines (1400z kit)", len(w1352) == 6882, str(len(w1352)))
chk("XA6 1240z walk 6,785 lines (1240z kit)", len(w1240) == 6785, str(len(w1240)))

def rowids(walk):
    ids = set()
    for l in walk:
        m = re.search(r"/r(\d+)\.", l)
        if m:
            ids.add(int(m.group(1)))
    return ids

def markers(walk, row):
    return [l for l in walk if re.search(rf"/r{row}\.", l)]

ids1440, ids1240, ids1352 = rowids(w1440), rowids(w1240), rowids(w1352)

# ---------- XB: open-set facts at 14:41Z ----------
FAR = [4772, 11063, 12981, 17433, 18018, 63237]
PART = [3073, 3064, 3065, 3067, 3093, 3101]
chk("XB1 all 6 far rows have ZERO markers in the 14:41Z walk",
    all(not markers(w1440, r) for r in FAR),
    str({r: markers(w1440, r) for r in FAR if markers(w1440, r)}))
chk("XB2 all 6 partners have .done + .third.done markers",
    all(any(l.endswith(f"/r{p}.done") for l in markers(w1440, p))
        and any(l.endswith(f"/r{p}.third.done") for l in markers(w1440, p)) for p in PART),
    "")
chk("XB3 r3087 and r1515 both measured (backward-pin group closed)",
    3087 in ids1440 and 1515 in ids1440, "")
chk("XB4 r634 & r3338 measured; r2026 & r30015 measured; r26286 measured",
    all(r in ids1440 for r in (634, 3338, 2026, 30015, 26286)),
    str([r for r in (634, 3338, 2026, 30015, 26286) if r not in ids1440]))

# ---------- XC: 1240z -> 1440z diff ----------
s1240, s1440 = set(w1240), set(w1440)
new = sorted(s1440 - s1240)
gone = sorted(s1240 - s1440)
chk("XC1 +174 new markers, 0 gone", len(new) == 174 and len(gone) == 0,
    f"new={len(new)} gone={len(gone)}")
from collections import Counter
attr = Counter()
for l in new:
    m = re.match(r"\./(_[^/]+)/", l)
    attr[m.group(1) if m else "?"] += 1
EXPECT = {"_n11-223rd-class10237-lane": 77, "_n11-222nd-class8247-lane": 31,
          "_n11-184th-class8816-lane": 28, "_n11-175th-class4725-lane": 18,
          "_n11-221st-class6239-lane": 18,
          "_n11-185th-gateesc-1250z-20261216-bank": 2}
chk("XC2 per-directory attribution matches the published +174 breakdown",
    dict(attr) == EXPECT, str(dict(attr)))

# ---------- XD: birth boundary from the 13:52Z walk ----------
chk("XD1 r63237 and r18018 absent from the 13:52Z walk",
    63237 not in ids1352 and 18018 not in ids1352, "")
chk("XD2 partners r3093 and r3101 absent from the 13:52Z walk",
    3093 not in ids1352 and 3101 not in ids1352, "")
chk("XD3 the 4 pre-existing far rows absent + 4 partners present at 13:52Z (open set 4)",
    all(r not in ids1352 for r in (4772, 11063, 12981, 17433))
    and all(p in ids1352 for p in (3073, 3064, 3065, 3067)), "")
chk("XD4 r3093/r3101 present at 14:41Z => births confined to (13:52Z, 14:41Z]",
    3093 in ids1440 and 3101 in ids1440, "")
d52 = sorted(set(w1440) - set(w1352))
g52 = sorted(set(w1352) - set(w1440))
chk("XD5 1352z->1440z diff: +77 new / 0 gone (10237 lane tail r3094..r3101 + 8247/8816/4725/6239 rows)",
    len(d52) == 77 and len(g52) == 0, f"new={len(d52)} gone={len(g52)}")
attr52 = Counter()
for l in d52:
    m = re.match(r"\./(_[^/]+)/", l)
    attr52[m.group(1) if m else "?"] += 1
chk("XD6 +77 attribution: 10237 lane +61 (resume-2 tail r3085..r3115), 8247 +4 (r2610/r2611), 8816 +12 (r2641..r2646)",
    dict(attr52) == {"_n11-223rd-class10237-lane": 61, "_n11-222nd-class8247-lane": 4,
                    "_n11-184th-class8816-lane": 12},
    str(dict(attr52)))
rows10237 = sorted({int(m.group(1)) for l in d52 if (m := re.search(r"/r(\d+)\.", l))
                    if "_n11-223rd-class10237-lane" in l})
chk("XD7 10237-lane new markers cover exactly r3085..r3115 (resume-2 progress incl. r3093/r3101 births)",
    rows10237 == list(range(3085, 3116)), str(rows10237))

# ---------- report ----------
npass = sum(1 for _, ok_, _ in checks if ok_)
nbad = len(checks) - npass
print(f"X5XCHECK1440Z PASS={npass} BAD={nbad}")
for name, ok_, detail in checks:
    if not ok_:
        print(f"BAD  {name}  {detail}")
print("SUMMARY:", "X5XCHECK1440Z_OK" if nbad == 0 else "X5XCHECK1440Z_BAD")
sys.exit(0 if nbad == 0 else 1)
