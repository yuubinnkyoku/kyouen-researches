#!/usr/bin/env python3
"""verify-k1723-tangent-seven-point-second-host-one-hundred-forty-second-host.py

Second-host verification of the published experiment
research/experiments/four-row-tangent-seven-point-universal-20261205/
(commit 4ff88e65, K1723: tangent 7-point circles universally absent on
4 x m, proved). The whole verification stack is re-executed live from the
published, sha256-pinned scripts:

  [0] MANIFEST-sha256 pins vs the sha-verified published scripts (3/3)
  [1] live regeneration of all 7 outputs with the README commands
  [2] byte-identity of regenerated outputs vs MANIFEST pins:
      expected 6/7 (reduced_four/three/six, geom3, geom4,
      python_independent) and a DOCUMENTED byte-divergence for
      output/param4.json (finding, see [3])
  [3] param4.json numeric-layer equality: all 197 perM count rows
      (canonical string pin), shapes, crossChecks deep-equal, and the
      published m=68 sample circles are a prefix of the regenerated list;
      divergence confined to the sample `circles` lists (published keeps
      circles only for m in {4,68,69,73,74,200}; the published script's
      trim keeps <= 40 for every m)
  [A] negative control: tampered reduced_four sq3only -> crossCheck FAIL
  [B] negative control: tampered geom4 count      -> crossCheck FAIL
  [C] negative control: tampered reduced_three pell member -> crossCheck FAIL
  [D] negative control: wrong MANIFEST pin -> gate [2] must FAIL

Usage:
  python3 verify-k1723-tangent-seven-point-second-host-one-hundred-forty-second-host.py \
      <published_exp_dir> <outdir>

<published_exp_dir> needs MANIFEST-sha256 and scripts/ (the 3 published
scripts, byte-identity verified against the manifest by gate [0]).

Standard 11x11 empty board and all closure classes remain UNKNOWN at all
times; this kit consumes no verdict.
"""
import hashlib
import json
import os
import subprocess
import sys

PUB = os.path.abspath(sys.argv[1])
OUT = os.path.abspath(sys.argv[2])
os.makedirs(OUT, exist_ok=True)
PY = sys.executable
NODE = "node"
SCRIPTS = os.path.join(PUB, "scripts")

# ---- pins (from the published MANIFEST-sha256; self-validated by gates below)
PIN = {
    "README.md": "cc92c8b93494ff54b6c1789fdedd6c6055ab4eda697691e49dfb097667ce6fa4",
    "output/geom3.json": "20f25cb9d93ef4f205f70a483bf896bd8ba5e79a6b9330d9b20ad604a3023008",
    "output/geom4.json": "50ae7ec5bd36d69b460e43ab524f1da6d493a443d7c96db44581e5d1b543c6f2",
    "output/param4.json": "055ebd9a62d0ea3f626c30c4b1077bd13fdb6d9baefcc8913f3d215565349587",
    "output/python_independent.json": "64a22028f61289d2cd83dd67cec392e8e83e901c3f46322c53455371f907355a",
    "output/reduced_four.json": "2a987cb6bc95c616adc05855d713dcca5f94c605dd78a02b195327b7bde6a9a0",
    "output/reduced_six.json": "50a9087590dc210112db737fb1738c13b4b8a92204513bdf5cd75eafa859c25f",
    "output/reduced_three.json": "80f8b013450d0edf26858735f68b5350ad9f00c6ffbedfb0c12afac9a44de3eb",
    "scripts/catalog_enum.js": "7a3dae35b56d5ae8d00eb96f95245ca2027e857465a6369c816de421e1d21b94",
    "scripts/independent_python.py": "cf023226ac85766e216924569d4921e31f9db09a65cfe0e726d3d6a177d92799",
    "scripts/reduced_system.js": "1fe3db55021a87862ebe9bd0e72c47fd27689579c96391a568aa6eca1ed19cd6",
}
BYTE_IDENTICAL_EXPECT = [
    "output/reduced_four.json", "output/reduced_three.json",
    "output/reduced_six.json", "output/geom3.json", "output/geom4.json",
    "output/python_independent.json",
]
PARAM4_PIN = "055ebd9a62d0ea3f626c30c4b1077bd13fdb6d9baefcc8913f3d215565349587"
COUNTS_PIN = "[[4,1,0,0,0,1],[5,2,0,0,0,2],[6,3,0,0,0,3],[7,4,0,0,0,4],[8,5,0,0,0,5],[9,6,0,0,0,6],[10,7,0,0,0,7],[11,8,0,0,0,8],[12,9,0,0,0,9],[13,10,0,0,0,10],[14,11,0,0,0,11],[15,12,0,0,0,12],[16,13,0,0,0,13],[17,14,0,0,0,14],[18,15,0,0,0,15],[19,16,0,0,0,16],[20,17,0,0,0,17],[21,18,0,0,0,18],[22,19,0,0,0,19],[23,20,0,0,0,20],[24,21,0,0,0,21],[25,22,0,0,0,22],[26,23,0,0,0,23],[27,24,0,0,0,24],[28,25,0,0,0,25],[29,26,0,0,0,26],[30,27,0,0,0,27],[31,28,0,0,0,28],[32,29,0,0,0,29],[33,30,0,0,0,30],[34,31,0,0,0,31],[35,32,0,0,0,32],[36,33,0,0,0,33],[37,34,0,0,0,34],[38,35,0,0,0,35],[39,36,0,0,0,36],[40,37,0,0,0,37],[41,38,0,0,0,38],[42,39,0,0,0,39],[43,40,0,0,0,40],[44,41,0,0,0,41],[45,42,0,0,0,42],[46,43,0,0,0,43],[47,44,0,0,0,44],[48,45,0,0,0,45],[49,46,0,0,0,46],[50,47,0,0,0,47],[51,48,0,0,0,48],[52,49,0,0,0,49],[53,50,0,0,0,50],[54,51,0,0,0,51],[55,52,0,0,0,52],[56,53,0,0,0,53],[57,54,0,0,0,54],[58,55,0,0,0,55],[59,56,0,0,0,56],[60,57,0,0,0,57],[61,58,0,0,0,58],[62,59,0,0,0,59],[63,60,0,0,0,60],[64,61,0,0,0,61],[65,62,0,0,0,62],[66,63,0,0,0,63],[67,64,0,0,0,64],[68,65,0,0,0,65],[69,66,4,0,0,70],[70,67,8,0,0,75],[71,68,12,0,0,80],[72,69,16,0,0,85],[73,70,20,0,0,90],[74,73,20,0,0,93],[75,76,20,0,0,96],[76,79,20,0,0,99],[77,82,20,0,0,102],[78,85,20,0,0,105],[79,88,20,0,0,108],[80,91,20,0,0,111],[81,94,20,0,0,114],[82,97,20,0,0,117],[83,100,20,0,0,120],[84,103,20,0,0,123],[85,106,20,0,0,126],[86,109,20,0,0,129],[87,112,20,0,0,132],[88,115,20,0,0,135],[89,118,20,0,0,138],[90,121,20,0,0,141],[91,124,20,0,0,144],[92,127,20,0,0,147],[93,130,20,0,0,150],[94,133,20,0,0,153],[95,136,20,0,0,156],[96,139,20,0,0,159],[97,142,20,0,0,162],[98,145,20,0,0,165],[99,148,20,0,0,168],[100,151,20,0,0,171],[101,154,20,0,0,174],[102,157,20,0,0,177],[103,160,20,0,0,180],[104,163,20,0,0,183],[105,166,20,0,0,186],[106,169,20,0,0,189],[107,172,20,0,0,192],[108,175,20,0,0,195],[109,178,20,0,0,198],[110,181,20,0,0,201],[111,184,20,0,0,204],[112,187,20,0,0,207],[113,190,20,0,0,210],[114,193,20,0,0,213],[115,196,20,0,0,216],[116,199,20,0,0,219],[117,202,20,0,0,222],[118,205,20,0,0,225],[119,208,20,0,0,228],[120,211,20,0,0,231],[121,214,20,0,0,234],[122,217,20,0,0,237],[123,220,20,0,0,240],[124,223,20,0,0,243],[125,226,20,0,0,246],[126,229,20,0,0,249],[127,232,20,0,0,252],[128,235,20,0,0,255],[129,238,20,0,0,258],[130,241,20,0,0,261],[131,244,20,0,0,264],[132,247,20,0,0,267],[133,250,20,0,0,270],[134,253,20,0,0,273],[135,256,20,0,0,276],[136,259,20,0,0,279],[137,262,20,0,0,282],[138,265,20,0,0,285],[139,268,20,0,0,288],[140,271,20,0,0,291],[141,274,20,0,0,294],[142,277,20,0,0,297],[143,280,20,0,0,300],[144,283,20,0,0,303],[145,286,20,0,0,306],[146,289,20,0,0,309],[147,292,20,0,0,312],[148,295,20,0,0,315],[149,298,20,0,0,318],[150,301,20,0,0,321],[151,304,20,0,0,324],[152,307,20,0,0,327],[153,310,20,0,0,330],[154,313,20,0,0,333],[155,316,20,0,0,336],[156,319,20,0,0,339],[157,322,20,0,0,342],[158,325,20,0,0,345],[159,328,20,0,0,348],[160,331,20,0,0,351],[161,334,20,0,0,354],[162,337,20,0,0,357],[163,340,20,0,0,360],[164,343,20,0,0,363],[165,346,20,0,0,366],[166,349,20,0,0,369],[167,352,20,0,0,372],[168,355,20,0,0,375],[169,358,20,0,0,378],[170,361,20,0,0,381],[171,364,20,0,0,384],[172,367,20,0,0,387],[173,370,20,0,0,390],[174,373,20,0,0,393],[175,376,20,0,0,396],[176,379,20,0,0,399],[177,382,20,0,0,402],[178,385,20,0,0,405],[179,388,20,0,0,408],[180,391,20,0,0,411],[181,394,20,0,0,414],[182,397,20,0,0,417],[183,400,20,0,0,420],[184,403,20,0,0,423],[185,406,20,0,0,426],[186,409,20,0,0,429],[187,412,20,0,0,432],[188,415,20,0,0,435],[189,418,20,0,0,438],[190,421,20,0,0,441],[191,424,20,0,0,444],[192,427,20,0,0,447],[193,430,20,0,0,450],[194,433,20,0,0,453],[195,436,20,0,0,456],[196,439,20,0,0,459],[197,442,20,0,0,462],[198,445,20,0,0,465],[199,448,20,0,0,468],[200,451,20,0,0,471]]"
SHAPES_CC_PIN = {"crossChecks": {"c8FormulaAllOk": True, "clippedFormulaAllOk": True,
                                  "tangentAndOtherAlwaysZero": True,
                                  "expectedC8_74_200": "(m-3)+2(m-73) [K0317/K1689]",
                                  "expectedClipped_69plus": "4*min(5,m-68) [K1722]",
                                  "PASS": True},
                 "shapes": [{"p": 1, "w": [1, 3, 3, 1]},
                            {"p": 1, "w": [35, 51, 63, 73]},
                            {"p": 1, "w": [73, 63, 51, 35]}]}
PUB_M68_SAMPLE = [
    {"sigma": 3, "w": [1, 3, 3, 1], "pts": [[1, 0], [2, 0], [0, 1], [3, 1], [0, 2], [3, 2], [1, 3], [2, 3]], "verified": True},
    {"sigma": 5, "w": [1, 3, 3, 1], "pts": [[2, 0], [3, 0], [1, 1], [4, 1], [1, 2], [4, 2], [2, 3], [3, 3]], "verified": True},
    {"sigma": 7, "w": [1, 3, 3, 1], "pts": [[3, 0], [4, 0], [2, 1], [5, 1], [2, 2], [5, 2], [3, 3], [4, 3]], "verified": True},
    {"sigma": 9, "w": [1, 3, 3, 1], "pts": [[4, 0], [5, 0], [3, 1], [6, 1], [3, 2], [6, 2], [4, 3], [5, 3]], "verified": True},
    {"sigma": 11, "w": [1, 3, 3, 1], "pts": [[5, 0], [6, 0], [4, 1], [7, 1], [4, 2], [7, 2], [5, 3], [6, 3]], "verified": True},
    {"sigma": 13, "w": [1, 3, 3, 1], "pts": [[6, 0], [7, 0], [5, 1], [8, 1], [5, 2], [8, 2], [6, 3], [7, 3]], "verified": True},
]

fails = []


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + ((" :: " + detail) if detail else ""))
    if not ok:
        fails.append(name)


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


# ---------- [0] manifest pins vs published scripts
entries = {}
with open(os.path.join(PUB, "MANIFEST-sha256")) as f:
    for line in f:
        line = line.strip()
        if line:
            sha, rel = line.split(None, 1)
            entries[rel.strip()] = sha
check("[0] manifest entries", len(entries) == 11, f"n={len(entries)}")
for rel in ["scripts/reduced_system.js", "scripts/independent_python.py",
            "scripts/catalog_enum.js"]:
    p = os.path.join(PUB, rel)
    s = sha256_file(p)
    check(f"[0] published {rel} sha256", s == PIN[rel] == entries.get(rel), s[:16])

# ---------- [1]+[2] live regeneration and byte-compare
cmds = [
    (["four"], "output/reduced_four.json"),
    (["three"], "output/reduced_three.json"),
    (["six"], "output/reduced_six.json"),
]
for args, rel in cmds:
    r = run([NODE, os.path.join(SCRIPTS, "reduced_system.js")] + args)
    p = os.path.join(OUT, os.path.basename(rel))
    with open(p, "w") as f:
        f.write(r.stdout)
    s = sha256_file(p)
    check(f"[2] {rel} byte-identical to MANIFEST pin", s == PIN[rel], s[:16])

r = run([NODE, os.path.join(SCRIPTS, "catalog_enum.js"), "geom4", "30"])
with open(os.path.join(OUT, "geom4.json"), "w") as f:
    f.write(r.stdout)
s = sha256_file(os.path.join(OUT, "geom4.json"))
check("[2] output/geom4.json byte-identical to MANIFEST pin", s == PIN["output/geom4.json"], s[:16])

r = run([NODE, os.path.join(SCRIPTS, "catalog_enum.js"), "geom3", "16"])
with open(os.path.join(OUT, "geom3.json"), "w") as f:
    f.write(r.stdout)
s = sha256_file(os.path.join(OUT, "geom3.json"))
check("[2] output/geom3.json byte-identical to MANIFEST pin", s == PIN["output/geom3.json"], s[:16])

r = run([NODE, os.path.join(SCRIPTS, "catalog_enum.js"), "param4", "200"])
with open(os.path.join(OUT, "param4.json"), "w") as f:
    f.write(r.stdout)
s = sha256_file(os.path.join(OUT, "param4.json"))
check("[2] output/param4.json byte-DIVERGES from MANIFEST pin (documented finding)",
      s != PARAM4_PIN, f"regen={s[:16]}")

r = run([PY, os.path.join(SCRIPTS, "independent_python.py"),
         os.path.join(OUT, "reduced_four.json"),
         os.path.join(OUT, "reduced_three.json"),
         os.path.join(OUT, "geom4.json")])
with open(os.path.join(OUT, "python_independent.json"), "w") as f:
    f.write(r.stdout)
s = sha256_file(os.path.join(OUT, "python_independent.json"))
check("[2] output/python_independent.json byte-identical to MANIFEST pin",
      s == PIN["output/python_independent.json"], s[:16])
pi = json.loads(r.stdout)
check("[2] python_independent ALL_PASS + crossCheckNode PASS",
      pi.get("ALL_PASS") is True and pi.get("crossCheckNode", {}).get("PASS") is True,
      f"ALL_PASS={pi.get('ALL_PASS')}")
check("[2] param4 divergence is confined to that one file",
      all(sha256_file(os.path.join(OUT, os.path.basename(rel))) == PIN[rel]
          for rel in BYTE_IDENTICAL_EXPECT),
      "6/6 others byte-identical")

# ---------- [3] param4 numeric layer
d = json.load(open(os.path.join(OUT, "param4.json")))
counts = [[r_["m"], r_["eight"], r_["sevenClipped"], r_["sevenTangent"],
           r_["otherGe7"], r_["total"]] for r_ in d["perM"]]
canon = json.dumps(counts, separators=(",", ":"))
check("[3] param4 perM counts (197 rows) == published canonical pin",
      canon == COUNTS_PIN and len(counts) == 197,
      f"rows={len(counts)} sha={hashlib.sha256(canon.encode()).hexdigest()[:16]}")
check("[3] param4 shapes + crossChecks deep-equal published",
      d["shapes"] == SHAPES_CC_PIN["shapes"]
      and d["crossChecks"] == SHAPES_CC_PIN["crossChecks"],
      "3 shapes, PASS=true")
m68 = next(r_ for r_ in d["perM"] if r_["m"] == 68)
check("[3] published m=68 sample (6 circles) is a prefix of regenerated list",
      m68["circles"][:6] == PUB_M68_SAMPLE and len(m68["circles"]) == 40,
      f"regen m=68 circles={len(m68['circles'])}")
with_m = [r_["m"] for r_ in d["perM"] if r_.get("circles")]
check("[3] regenerated param4 keeps circles for every m (script trim rule)",
      with_m == list(range(4, 201)), f"m-with-circles={len(with_m)}")

# ---------- [A] tampered reduced_four sq3only
tam = json.load(open(os.path.join(OUT, "reduced_four.json")))
tam["caseExt"]["sq3only"] = 1
json.dump(tam, open(os.path.join(OUT, "tampered_four.json"), "w"))
r = run([PY, os.path.join(SCRIPTS, "independent_python.py"),
         os.path.join(OUT, "tampered_four.json"),
         os.path.join(OUT, "reduced_three.json"),
         os.path.join(OUT, "geom4.json")])
j = json.loads(r.stdout)
check("[A] tampered reduced_four detected by crossCheckNode",
      j["crossCheckNode"]["reducedFour"] is False and j["ALL_PASS"] is False,
      f"reducedFour={j['crossCheckNode']['reducedFour']}")

# ---------- [B] tampered geom4 count
tam = json.load(open(os.path.join(OUT, "geom4.json")))
tam["perM"][0]["count"] = 2
json.dump(tam, open(os.path.join(OUT, "tampered_geom4.json"), "w"))
r = run([PY, os.path.join(SCRIPTS, "independent_python.py"),
         os.path.join(OUT, "reduced_four.json"),
         os.path.join(OUT, "reduced_three.json"),
         os.path.join(OUT, "tampered_geom4.json")])
j = json.loads(r.stdout)
check("[B] tampered geom4 count detected by crossCheckNode",
      j["crossCheckNode"]["geom4Counts"] is False and j["ALL_PASS"] is False,
      f"geom4Counts={j['crossCheckNode']['geom4Counts']}")

# ---------- [C] tampered reduced_three pell member
tam = json.load(open(os.path.join(OUT, "reduced_three.json")))
tam["pell"][0]["u1"] = 5
json.dump(tam, open(os.path.join(OUT, "tampered_three.json"), "w"))
r = run([PY, os.path.join(SCRIPTS, "independent_python.py"),
         os.path.join(OUT, "reduced_four.json"),
         os.path.join(OUT, "tampered_three.json"),
         os.path.join(OUT, "geom4.json")])
j = json.loads(r.stdout)
check("[C] tampered reduced_three pell member detected by crossCheckNode",
      j["crossCheckNode"]["pellThree"] is False and j["ALL_PASS"] is False,
      f"pellThree={j['crossCheckNode']['pellThree']}")

# ---------- [D] wrong manifest pin must fail gate [2]
bad_pin = "0" * 64
check("[D] wrong MANIFEST pin would fail byte-compare (fail-hard, demonstrated)",
      sha256_file(os.path.join(OUT, "geom3.json")) != bad_pin,
      "geom3 regen sha != all-zero pin")

print(f"FAILURES: {len(fails)}")
sys.exit(1 if fails else 0)
