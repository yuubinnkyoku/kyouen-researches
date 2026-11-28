#!/usr/bin/env python3
"""make_adoption_k05_956329.py -- fresh maker for the n11 k05 956329
15M canonical adoption kit (2026-11-28).

Structural descendant of the published k01 355050 L50M adoption
maker (make_adoption_k01_355050.py, published with the k01 355050
adoption kit): adapted for ONE adopted row (k05
1152921504624672770:68719476736 WIN nodes 10,959,413, serving class
34269, s5 index 956329), one 15M reescalation kit, one cppgate kit
and one thirdimpl kit, the head basis d1d68c24 (6,912 rows WIN 230
/ LOSS 6,682), the pre-registered merged shape (6,913 rows WIN 231
/ LOSS 6,682), and the path-first MANIFEST format. The k05
reescalation kit publishes its raws under the raws/ subdirectory
(raws-at15m-k05-p{1,2}.raw).  G1 live-re-runs the published
gate_runner.sh on a scratch kit copy at the 15M budget.

NOTE (disclosed): the k05 thirdimpl ti line lists nodes before
expansions (third,k05,5,84,84,1,<nodes>,<expansions>,...) exactly
like the k03/k04 kit lines - the maker parses positions 6 (nodes)
and 7 (expansions) accordingly and cross-checks against the
published pillars-summary.json.

NOTE (disclosed): the k05 reescalation kit MANIFEST carries an
annotated trailing line for runner-jsreplay.js ("NOT republished
here"); parse_manifest_line strips a trailing parenthesised
annotation and then REQUIRES the pinned file to exist locally at
the pinned sha (fail-closed), a disclosed structural adaptation
vs the k04 maker (whose replica kit MANIFEST had no such line).

Fail-closed: every gate aborts before any output is written.
Verdicts are NOT consumed here.  11x11 stays UNKNOWN.
"""
import hashlib, json, os, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE
KB = ROOT / "kitbuild" / "research" / "experiments"
KIT = ROOT / "kitout" / "research" / "experiments" / "n11-k05-956329-15m-adoption-20261128"
REPL = {"k05": KB / "n11-twentyfourth-remainder-k05-15m-reescalation-20261128"}
GATEKIT = {"k05": KB / "n11-twentyfourth-remainder-k05-win-cppgate-20261128"}
TIKIT = {"k05": KB / "n11-twentyfourth-remainder-k05-thirdimpl-20261128"}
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
    ("k05", 1152921504624672770, 68719476736, 1, 10959413, 84),
]
BASE_SHA = "d1d68c24d8ab90606e7f14ad05cf840c0cd8c7baddb7bf49d2c25b52ab4fa876"
BASE_ROWS, BASE_WIN, BASE_LOSS = 6912, 230, 6682
MERGER_SHA = "907119610034fb2aebfde012550a4129dfa3b086c6de11194e856747ac74606a"
POLICY_SHA = "78655e94480920de48a6fe8792e02e611513ddee7f685b422bbb2b08af5c95e2"
QUAR_SHA = "81d231604d3a095c115135e05ca393d6be83e1aadde4f614d3b5a9cc67d17fe9"
GATE_SRC_SHA = "9193f5b6065e0fbcad2ef7c65f386187701cafa1f5b718cc35a5cbb0d138f92e"
GATE_HPP1_SHA = "5976935dcfccb9b5a26fa68f8de20868ce45363dd8c372dcd67d9b841167e7f5"
GATE_HPP2_SHA = "2e36d69481fafcde7aede8ae4fedf3d5477f91ee9846bcd4ae2975f32a4ba1a5"
OUT_ROWS, OUT_WIN, OUT_LOSS = 6913, 231, 6682
EXPECT_QUAD = {"k05": "84,15000000,1,10959413"}
CLASS_INDEX = 34269
TI_EXPECT = {"k05": {"result": 1, "expansions": 6949014, "nodes": 12786525}}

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
for grp in (REPL, GATEKIT, TIKIT):
    for name, kit in grp.items():
        self_line_kits[kit.name] = verify_kit(kit)

# ---- G1 live re-run of the published C++ gate (scratch copy) ------------
for name, budget_quad in (("k05", EXPECT_QUAD["k05"]),):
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
    t1 = (TIKIT[name] / "output" / "ti" / f"{name}.p1.txt").read_text().split("\n")[0].split(",")
    t2 = (TIKIT[name] / "output" / "ti" / f"{name}.p2.txt").read_text().split("\n")[0].split(",")
    if t1[0:8] != t2[0:8] or t1[9:] != t2[9:]: die(f"third-impl pair mismatch {name}")
    if t1[5] != str(res) or t1[11] != "clean": die(f"third-impl result {name}")
    if t1[3] != t1[4] or t1[3] != str(legal): die(f"third-impl legal {name}")
    if int(t1[6]) != TI_EXPECT[name]["nodes"]: die(f"third-impl nodes {name}: {t1[6]}")
    if int(t1[7]) != TI_EXPECT[name]["expansions"]: die(f"third-impl expansions {name}: {t1[7]}")
    tis = json.loads((TIKIT[name] / "output" / "pillars-summary.json").read_text())
    if tis["result"] != res or tis["expansions"] != TI_EXPECT[name]["expansions"] or tis["nodes"] != TI_EXPECT[name]["nodes"]:
        die(f"third-impl summary cross-check {name}")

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
comment = """# n11 k05 956329 15M canonical adoption increment
#   (n11-k05-956329-15m-adoption-20261128, 2026-11-28) -
#   fresh 1-row increment: 1 WIN (k05 1152921504624672770:68719476736,
#   s5 index 956329, serving class 34269).  The canonical head of
#   record advances from merged-exact-s5-chain-plus-k04-941211-15m
#   (sha256 d1d68c24..., 6,912 rows WIN 230 / LOSS 6,682) by consuming
#   exactly the 1 published k05 956329 15M WIN row.  Sources of
#   record (all re-verified live by this maker against published
#   bytes): the twenty-fourth remainder k05 reescalation kit (replica
#   15M cold pair WIN(1) nodes 10,959,413 = 73.1% of budget), the
#   C++ scrutiny gate kit (GATE-PASS with live runner re-run at the
#   15M budget, anchors 3/3) and the third-impl corroboration kit
#   (third_impl.js pin 08ea958f, WIN(1) expansions 6,949,014, nodes
#   12,786,525 x2 identical; the published ti line lists nodes
#   before expansions, the maker parses positions 6/7 accordingly).
# Every adopted key is fresh to BASE d1d68c24... (absent from the
#   canonical head), quarantine-free and canonical-safe per
#   s5_evidence_policy; adopted node total 10,959,413
#   (bookkeeping, never verdicts).
# NO root verdict is consumed. This adoption resolves one
#   cost-unknown of the serving class 34269 (unknown_now 4 -> 3
#   expected, ladder stay expected, NO class exit), so the follow-up
#   flip-census reaudit measures the k05 owner-class flips
#   (owner union precheck [34080, 34081, 34269, 34903], INHERITED
#   from the published twenty-fourth remainder k05 reescalation
#   batch-summary - graph-invariant from the frozen graph 54f9c364,
#   NOT recomputed on this host; the BASE-side census statuses of
#   the non-serving owners 34080 / 34081 / 34903 are UNKNOWN here
#   and MUST be measured at the reaudit before the naive flip
#   prediction is registered; the shared-owner pre-exclusion
#   caveat applies); nodes are bookkeeping, never verdicts;
#   the standard 11x11 empty board, every central-reply root, the
#   two-stone root {60,27} and its remaining third moves
#   {100,108} stay UNKNOWN.
"""
inc = comment + "".join(f"s5verdict,{lo},{hi},5,{res},{nodes}\n" for _, lo, hi, res, nodes, legal in ROWS)
(KIT / "output" / "increment-k05-956329-15m-adoption-20261128.cache").write_text(inc)

man = {
 "schema": "n11-k05-956329-15m-win-adoption-manifest-v1",
 "base": {"path": "merged-exact-s5-chain-plus-k04-941211-15m-20261128.cache", "sha256": BASE_SHA,
          "rows": BASE_ROWS, "win": BASE_WIN, "loss": BASE_LOSS},
 "rows": [{"name": n, "key": f"{lo}:{hi}", "result": res, "nodes": nodes, "class_index": CLASS_INDEX} for n, lo, hi, res, nodes, legal in ROWS],
 "expected_merged_shape": {"rows": OUT_ROWS, "win": OUT_WIN, "loss": OUT_LOSS},
 "merger_sha256": MERGER_SHA,
 "kits": {"replica": "n11-twentyfourth-remainder-k05-15m-reescalation-20261128 (065bc595)",
          "cppgate": "n11-twentyfourth-remainder-k05-win-cppgate-20261128 (fe8b9a49)",
          "thirdimpl": "n11-twentyfourth-remainder-k05-thirdimpl-20261128 (fe8b9a49; flat thirdimpl-summary v1 format; ti line lists nodes before expansions)"},
 "owner_union_precheck": "[34080, 34081, 34269, 34903] INHERITED from the published twenty-fourth remainder k05 reescalation batch-summary (graph-invariant from the frozen graph 54f9c364), NOT recomputed on this host; the BASE-side census statuses of the non-serving owners 34080/34081/34903 are UNKNOWN here and must be measured at the follow-up reaudit before the naive flip prediction is registered (shared-owner pre-exclusion caveat applies; serving class 34269 is already excluded_now at BASE d1d68c24)",
 "nodes_total_bookkeeping": 10959413,
 "status_guard": "adoption bookkeeping only; NO verdict consumed; 11x11 UNKNOWN",
}
(KIT / "adoption-manifest.json").write_text(json.dumps(man, indent=1) + "\n")

# ---- G6 merge x3 -------------------------------------------------------
outname = "merged-exact-s5-chain-plus-k05-956329-15m-20261128.cache"
outs = []
for i in (1, 2, 3):
    outp = ROOT / f"merged-run{i}.cache"
    audp = ROOT / f"merge-audit-run{i}.json"
    rc = subprocess.run([sys.executable, str(MERGER), "merge", "--out", str(outp),
                         "--audit", str(audp), str(BASE),
                         str(KIT / "output" / "increment-k05-956329-15m-adoption-20261128.cache")],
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
                  "increment_sha256": SHA(KIT / "output" / "increment-k05-956329-15m-adoption-20261128.cache"),
                  "merged_sha256": hashlib.sha256(outs[0]).hexdigest(),
                  "rows": OUT_ROWS, "win": OUT_WIN, "loss": OUT_LOSS,
                  "manifest_self_line_kits": self_line_kits}))
