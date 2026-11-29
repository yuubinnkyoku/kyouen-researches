#!/usr/bin/env python3
"""make_adoption_k08_958143.py -- fresh maker for the n11 k08 958143
15M canonical adoption kit (2026-11-29).

Structural descendant of the published k07 958080 15M adoption
maker (make_adoption_k07_958080.py, published with the k07 958080
adoption kit 4a56c4ea, script sha d183cd70): mechanically adapted
for ONE adopted row (k08 1152921504607899648:73014444032 WIN nodes
2,236,690, serving class 34269, s5 index 958143), one 15M
reescalation kit and one cppgate evidence kit (NO thirdimpl kit
exists for k08 - 2-implementation agreement, k06 adoption
precedent, disclosed), the head basis 5a4234a1 (6,915 rows WIN 233
/ LOSS 6,682), the pre-registered merged shape (6,916 rows WIN 234
/ LOSS 6,682), and the path-first MANIFEST format.  The k08
reescalation kit publishes its raws under the raws/ subdirectory
(raws-at15m-k08-p{1,2}.raw).  G1 live-re-runs the published
gate_runner.sh on a scratch kit copy at the 15M budget.

NEW GATES vs the k07 maker (k08-specific, pre-registered in the
adoption declaration):
- G2b: the published reescalation batch-summary.json is parsed and
  cross-checked (at15m result 1 / nodes 2,236,690 / pair
  node-identical; owner union [34269, 34912]; head basis
  6915/233/6682 sha 5a4234a1).
- G2c: the reescalation kit scratch-disclosed pair
  (raws/scratch-k08-at15m-disclosed-p{1,2}.raw) must be
  byte-identical to the fresh pair p2 raw (sha 14cd763e each),
  exactly as the reescalation kit discloses.

NOTE (disclosed): the k08 reescalation kit MANIFEST carries an
annotated trailing line for runner-jsreplay.js ("NOT republished
here"); parse_manifest_line strips a trailing parenthesised
annotation and then REQUIRES the pinned file to exist locally at
the pinned sha (fail-closed), inherited unchanged from the k05
maker adaptation.

Fail-closed: every gate aborts before any output is written.
Verdicts are NOT consumed here.  11x11 stays UNKNOWN.
"""
import hashlib, json, os, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE
KB = ROOT / "kitbuild" / "research" / "experiments"
KIT = ROOT / "kitout" / "research" / "experiments" / "n11-k08-958143-15m-adoption-20261129"
REPL = {"k08": KB / "n11-k08-958143-15m-reescalation-20261129"}
GATEKIT = {"k08": KB / "n11-k08-958143-win-cppgate-20261129"}
BASE = ROOT / "head.cache"
QUAR = ROOT / "results" / "n11-s5-evidence-quarantine.json"
POLICY = ROOT / "pol" / "w" / "x" / "y" / "s5_evidence_policy.py"
MERGER = ROOT / "s5_union_merge.py"
GATE_SRC = ROOT / "gate" / "kyouen_dfpn_root.cpp"
GATE_HPP1 = ROOT / "gate" / "kyouen_residual_micro.hpp"
GATE_HPP2 = ROOT / "gate" / "n11_s5_quarantine.hpp"

SHA = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
def die(msg):
    print("GATE FAILED: " + msg, file=sys.stderr); sys.exit(1)

ROWS = [
    ("k08", 1152921504607899648, 73014444032, 1, 2236690, 76),
]
BASE_SHA = "5a4234a1a42f1d364100a6e50b38dca9908657d568fc9b7b5fdf214883bb4396"
BASE_ROWS, BASE_WIN, BASE_LOSS = 6915, 233, 6682
MERGER_SHA = "907119610034fb2aebfde012550a4129dfa3b086c6de11194e856747ac74606a"
POLICY_SHA = "78655e94480920de48a6fe8792e02e611513ddee7f685b422bbb2b08af5c95e2"
QUAR_SHA = "81d231604d3a095c115135e05ca393d6be83e1aadde4f614d3b5a9cc67d17fe9"
GATE_SRC_SHA = "9193f5b6065e0fbcad2ef7c65f386187701cafa1f5b718cc35a5cbb0d138f92e"
GATE_HPP1_SHA = "5976935dcfccb9b5a26fa68f8de20868ce45363dd8c372dcd67d9b841167e7f5"
GATE_HPP2_SHA = "2e36d69481fafcde7aede8ae4fedf3d5477f91ee9846bcd4ae2975f32a4ba1a5"
OUT_ROWS, OUT_WIN, OUT_LOSS = 6916, 234, 6682
EXPECT_QUAD = {"k08": "76,15000000,1,2236690"}
CLASS_INDEX = 34269

# ---- G0 pins -----------------------------------------------------------
for p, want in [(MERGER, MERGER_SHA), (POLICY, POLICY_SHA), (QUAR, QUAR_SHA),
                (BASE, BASE_SHA), (GATE_SRC, GATE_SRC_SHA),
                (GATE_HPP1, GATE_HPP1_SHA), (GATE_HPP2, GATE_HPP2_SHA)]:
    if SHA(p) != want: die(f"pin sha drift: {p}")

def parse_manifest_line(line, kitname):
    f1, f2 = line.split(None, 1)
    f2 = f2.strip()
    if re.fullmatch(r"[0-9a-f]{64}", f1):
        sha, rel = f1, f2
    else:
        rel, sha = f1, f2
    ann = re.search(r"\s+\([^)]*\)\s*$", f2)
    if ann:
        f2 = f2[:ann.start()]
        rel = f2.strip()
    for pref in (f"research/experiments/{kitname}/", f"{kitname}/"):
        if rel.startswith(pref): rel = rel[len(pref):]
    return sha, rel

def verify_kit(kit):
    man = kit / "MANIFEST-sha256.txt"
    if not man.exists(): die(f"missing MANIFEST in {kit}")
    self_lines = 0
    for line in man.read_text().strip().split("\n"):
        sha, rel = parse_manifest_line(line, kit.name)
        if rel == "MANIFEST-sha256.txt":
            # self-referential line: a manifest cannot contain its own
            # sha256; excluded from verification and disclosed.
            self_lines += 1
            continue
        f = kit / rel
        if not f.exists() or SHA(f) != sha:
            die(f"kit MANIFEST mismatch: {kit.name}/{rel}")
    return self_lines

self_line_kits = {}
for grp in (REPL, GATEKIT):
    for name, kit in grp.items():
        self_line_kits[kit.name] = verify_kit(kit)

# ---- G1 live re-run of the published C++ gate (scratch copy) ------------
for name, budget_quad in (("k08", EXPECT_QUAD["k08"]),):
    scratch = ROOT / f"gaterun-{name}"
    if scratch.exists(): die(f"gaterun-{name} scratch already exists (stale)")
    subprocess.run(["cp", "-r", str(GATEKIT[name]), str(scratch)], check=True)
    for p in (f"{name}.p1.out", f"{name}.p2.out"):
        (scratch / "output" / "raw" / p).unlink()
    env = dict(os.environ)
    env["GATE_BIN"] = os.environ.get("GATE_BIN", str(ROOT / "gate_bin"))
    r = subprocess.run(["bash", str(scratch / "scripts" / "gate_runner.sh"),
                        name, "15000000", budget_quad],
                       capture_output=True, text=True, env=env, cwd=str(scratch))
    if r.returncode != 0: die(f"live gate re-run {name} rc!=0: " + r.stdout + r.stderr)
    if r.stdout.strip() != f"{name} GATE-PASS {budget_quad}":
        die(f"live gate re-run {name} output: {r.stdout!r}")
    live1 = (scratch / "output" / "raw" / f"{name}.p1.out").read_text()
    pub1 = (GATEKIT[name] / "output" / "raw" / f"{name}.p1.out").read_text()
    lg = lambda t: re.search(r"^replay,0,5,(\d+),0,(\d+),(\d+),(\d+),\d+,(\d+),(\d+)$", t, re.M).groups()
    if lg(live1) != lg(pub1): die(f"live gate raw != published raw {name}")

# ---- G2 re-parse of the pillars (single row) -----------------------------
def quad(path):
    t = Path(path).read_text()
    m = re.search(r"^replay,0,5,(\d+),0,(\d+),(\d+),(\d+),\d+,(\d+),(\d+)$", t, re.M)
    if not m: die(f"bad replica raw: {path}")
    return (m.group(1), m.group(2), m.group(3), m.group(4)), (m.group(5), m.group(6))

for name, lo, hi, res, nodes, legal in ROWS:
    q1, k1 = quad(REPL[name] / "raws" / f"raws-at15m-{name}-p1.raw")
    q2, k2 = quad(REPL[name] / "raws" / f"raws-at15m-{name}-p2.raw")
    if q1 != q2 or k1 != k2: die(f"replica pair mismatch {name}")
    if q1 != (str(legal), "15000000", str(res), str(nodes)): die(f"replica quad {name}: {q1}")
    if k1 != (str(lo), str(hi)): die(f"replica key {name}")
    g1 = (GATEKIT[name] / "output" / "raw" / f"{name}.p1.out").read_text()
    g2 = (GATEKIT[name] / "output" / "raw" / f"{name}.p2.out").read_text()
    gg = lambda t: re.search(r"^replay,0,5,(\d+),0,(\d+),(\d+),(\d+),\d+,(\d+),(\d+)$", t, re.M).groups()
    if gg(g1) != gg(g2): die(f"gate pair mismatch {name}")
    if gg(g1) != (str(legal), "15000000", str(res), str(nodes), str(lo), str(hi)):
        die(f"gate quad {name}: {gg(g1)}")
    # ---- G2b: published batch-summary cross-check (k08-specific) --------
    bs = json.loads((REPL[name] / "batch-summary.json").read_text())
    at = bs["keys"][name]["at15m"]
    if at["result"] != res or at["nodes"] != nodes or at["pair"] != "node-identical":
        die(f"batch-summary at15m cross-check {name}")
    if bs["keys"][name]["legal"] != legal: die(f"batch-summary legal {name}")
    if bs["keys"][name]["owner_union"] != ["34269", "34912"]: die(f"batch-summary owner union {name}")
    hb = bs["head_basis"]
    if hb["rows"] != BASE_ROWS or hb["win"] != BASE_WIN or hb["loss"] != BASE_LOSS or hb["sha256"] != "5a4234a1":
        die(f"batch-summary head basis {name}")
    if bs["declaration_commit"] != "ce9f0b9708b10bd70544f137f634b04af7b3a809":
        die(f"batch-summary declaration commit {name}")
    # ---- G2c: scratch-disclosed pair == fresh p2 raw (k08-specific) -----
    fresh_p2 = (REPL[name] / "raws" / f"raws-at15m-{name}-p2.raw").read_bytes()
    for tag in ("p1", "p2"):
        sd = REPL[name] / "raws" / f"scratch-{name}-at15m-disclosed-{tag}.raw"
        if sd.read_bytes() != fresh_p2:
            die(f"scratch-disclosed pair != fresh p2 raw {name} {tag}")
    if hashlib.sha256(fresh_p2).hexdigest() != "14cd763e433a225c70d757bfbaed01872fceedae5fbcbc45829199640558d713":
        die(f"fresh p2 raw sha {name}")

# ---- G3 freshness vs BASE ----------------------------------------------
blines = BASE.read_text().strip().split("\n")
brows = [l.split(",") for l in blines if l.startswith("s5verdict,")]
if len(brows) != BASE_ROWS: die(f"BASE rows {len(brows)}")
if sum(1 for b in brows if b[4] == "1") != BASE_WIN or sum(1 for b in brows if b[4] == "2") != BASE_LOSS: die("BASE win/loss counts")
for name, lo, hi, res, nodes, legal in ROWS:
    if any(b[1] == str(lo) and b[2] == str(hi) for b in brows): die(f"freshness: {name} present in BASE")
if len({(r[1], r[2]) for r in ROWS}) != len(ROWS): die("duplicate adopted keys")
for name, lo, hi, res, nodes, legal in ROWS:
    for b in brows:
        if b[1] == str(lo) and b[2] == str(hi) and b[4] != str(res): die(f"WIN/LOSS conflict vs BASE: {name}")

# ---- G4 quarantine + canonical safety -----------------------------------
sys.path.insert(0, str(POLICY.parent))
import s5_evidence_policy as pol
qk = pol.quarantined_cache_keys()
for name, lo, hi, res, nodes, legal in ROWS:
    if (lo, hi) in qk: die(f"quarantined key {name}")
    if not pol.is_canonical_safe_s5_key((lo, hi)): die(f"not canonical-safe {name}")

# ---- G5 increment build ------------------------------------------------
KIT.mkdir(parents=True, exist_ok=True)
(KIT / "output").mkdir(exist_ok=True)
comment = """# n11 k08 958143 15M canonical adoption increment
#   (n11-k08-958143-15m-adoption-20261129, 2026-11-29) -
#   fresh 1-row increment: 1 WIN (k08 1152921504607899648:73014444032,
#   s5 index 958143, serving class 34269).  The canonical head of
#   record advances from merged-exact-s5-chain-plus-k07-958080-15m
#   (sha256 5a4234a1..., 6,915 rows WIN 233 / LOSS 6,682) by consuming
#   exactly the 1 published k08 958143 15M WIN row.  Sources of
#   record (all re-verified live by this maker against published
#   bytes): the k08 958143 15M reescalation kit (fresh replica
#   15M cold pair WIN(1) nodes 2,236,690 = 14.9% of budget, pair
#   node-identical, batch-summary cross-checked G2b, scratch-
#   disclosed pair byte-identical to the fresh p2 raw G2c) and the
#   C++ scrutiny gate evidence kit (GATE-PASS with live runner
#   re-run at the 15M budget; 2-implementation node-exact WIN
#   agreement, k06 adoption precedent; NO third implementation
#   exists for k08, disclosed).
# Every adopted key is fresh to BASE 5a4234a1... (absent from the
#   canonical head), quarantine-free and canonical-safe per
#   s5_evidence_policy; adopted node total 2,236,690
#   (bookkeeping, never verdicts).
# NO root verdict is consumed. This adoption resolves the LAST
#   cost-unknown of the serving class 34269 (unknown_now 1 -> 0
#   expected), the FIRST serving-class closure ladder EXIT,
#   triggering the 25th fresh closure-ladder-top selection; the
#   owner union precheck [34269, 34912] is INHERITED from the
#   published k08 15M reescalation batch-summary - graph-invariant
#   from the frozen graph 54f9c364, NOT recomputed on this host;
#   the published owner-status premeasure (commit 3a72c647,
#   measured fresh at head 5a4234a1) says BOTH owners are
#   pre-excluded -> naive ZERO status flips on WIN adoption, with
#   34912 unknown_now 55 -> 54 via its OWN row (k06-precedent
#   rank-region churn watch) to be confirmed by the follow-up
#   flip-census reaudit; update8 resolved 301 -> 302 expected;
#   nodes are bookkeeping, never verdicts;
#   the standard 11x11 empty board, every central-reply root, the
#   two-stone root {60,27} and its remaining third moves
#   {100,108} stay UNKNOWN.
"""
inc = comment + "".join(f"s5verdict,{lo},{hi},5,{res},{nodes}\n" for _, lo, hi, res, nodes, legal in ROWS)
(KIT / "output" / "increment-k08-958143-15m-adoption-20261129.cache").write_text(inc)

man = {
 "schema": "n11-k08-958143-15m-win-adoption-manifest-v1",
 "base": {"path": "merged-exact-s5-chain-plus-k07-958080-15m-20261129.cache", "sha256": BASE_SHA,
          "rows": BASE_ROWS, "win": BASE_WIN, "loss": BASE_LOSS},
 "rows": [{"name": n, "key": f"{lo}:{hi}", "result": res, "nodes": nodes, "class_index": CLASS_INDEX} for n, lo, hi, res, nodes, legal in ROWS],
 "expected_merged_shape": {"rows": OUT_ROWS, "win": OUT_WIN, "loss": OUT_LOSS},
 "merger_sha256": MERGER_SHA,
 "kits": {"replica": "n11-k08-958143-15m-reescalation-20261129 (54f12612; batch-summary cross-checked G2b, scratch-disclosed pair byte-identity G2c)",
          "cppgate": "n11-k08-958143-win-cppgate-20261129 (d7923a04; 2-implementation node-exact WIN agreement; NO third implementation exists for k08 - k06 adoption precedent, disclosed)"},
 "owner_union_precheck": "[34269, 34912] INHERITED from the published k08 958143 15M reescalation batch-summary (graph-invariant from the frozen graph 54f9c364), NOT recomputed on this host; the published owner-status premeasure (commit 3a72c647, measured fresh at head 5a4234a1) says BOTH owners are pre-excluded -> naive ZERO status flips on WIN adoption; k08 IS the LAST cost-unknown of the serving class 34269: unknown_now 1 -> 0 -> the FIRST serving-class closure ladder EXIT, triggering the 25th fresh closure-ladder-top selection; 34912 unknown_now 55 -> 54 via its OWN row (k06-precedent rank-region churn watch) to be confirmed at the follow-up reaudit (shared-owner pre-exclusion caveat applies)",
 "nodes_total_bookkeeping": 2236690,
 "status_guard": "adoption bookkeeping only; NO verdict consumed; 11x11 UNKNOWN",
}
(KIT / "adoption-manifest.json").write_text(json.dumps(man, indent=1) + "\n")

# ---- G6 merge x3 -------------------------------------------------------
outname = "merged-exact-s5-chain-plus-k08-958143-15m-20261129.cache"
outs = []
for i in (1, 2, 3):
    outp = ROOT / f"merged-run{i}.cache"
    audp = ROOT / f"merge-audit-run{i}.json"
    rc = subprocess.run([sys.executable, str(MERGER), "merge", "--out", str(outp),
                         "--audit", str(audp), str(BASE),
                         str(KIT / "output" / "increment-k08-958143-15m-adoption-20261129.cache")],
                        capture_output=True, text=True)
    if rc.returncode != 0: die(f"merger run{i} rc!=0: {rc.stdout}{rc.stderr}")
    outs.append(outp.read_bytes())
if outs[0] != outs[1] or outs[1] != outs[2]: die("merger outputs not byte-identical")
mrows = [l.split(",") for l in outs[0].decode().strip().split("\n") if l.startswith("s5verdict,")]
if len(mrows) != OUT_ROWS: die(f"merged rows {len(mrows)}")
win = sum(1 for m in mrows if m[4] == "1"); loss = sum(1 for m in mrows if m[4] == "2")
if win != OUT_WIN or loss != OUT_LOSS: die(f"merged shape {win}/{loss}")
(KIT / "output" / "merged").mkdir(exist_ok=True)
(KIT / "output" / "merged" / outname).write_bytes(outs[0])
for i in (1, 2, 3):
    (KIT / "output" / "merged" / f"merge-audit-run{i}.json").write_bytes((ROOT / f"merge-audit-run{i}.json").read_bytes())

print(json.dumps({"verdict": "MAKER-PASS",
                  "increment_sha256": SHA(KIT / "output" / "increment-k08-958143-15m-adoption-20261129.cache"),
                  "merged_sha256": hashlib.sha256(outs[0]).hexdigest(),
                  "rows": OUT_ROWS, "win": OUT_WIN, "loss": OUT_LOSS,
                  "manifest_self_line_kits": self_line_kits}))
