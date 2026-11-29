#!/usr/bin/env python3
# n11 k10 415098 15M LOSS-row canonical adoption maker.
# Template: make_adoption_k09_415097.py (published k09 415097 15M adoption kit
# 97390d06), adapted for the SECOND worklist-head LOSS-row adoption of the
# chain (k10 s5 415098, key 1152921504606880801:0, serving class 12264).
# FAIL-closed: any pin/quadruple/freshness/quarantine/shape drift aborts
# with GATE FAILED and no kit is emitted.
import hashlib, json, os, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE
KB = ROOT / "kitbuild" / "research" / "experiments"
KIT = ROOT / "kitout" / "research" / "experiments" / "n11-k10-415098-15m-adoption-20261129"
REPL = KB / "n11-twentyfifth-remainder-k10-415098-15m-reescalation-20261129"
GATEKIT = REPL  # the k10 reescalation kit carries BOTH the jsreplay replica
                # raws AND the C++ scrutiny gate raws (single-kit evidence)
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
    ("k10", 1152921504606880801, 0, 2, 3787250, 85),
]
BASE_SHA = "f532e6ed40b3983d1e0bed9942f975bdd05849c28a680b46696cd60204aaafcb"
BASE_ROWS, BASE_WIN, BASE_LOSS = 6917, 234, 6683
MERGER_SHA = "907119610034fb2aebfde012550a4129dfa3b086c6de11194e856747ac74606a"
POLICY_SHA = "78655e94480920de48a6fe8792e02e611513ddee7f685b422bbb2b08af5c95e2"
QUAR_SHA = "81d231604d3a095c115135e05ca393d6be83e1aadde4f614d3b5a9cc67d17fe9"
GATE_SRC_SHA = "9193f5b6065e0fbcad2ef7c65f386187701cafa1f5b718cc35a5cbb0d138f92e"
GATE_HPP1_SHA = "5976935dcfccb9b5a26fa68f8de20868ce45363dd8c372dcd67d9b841167e7f5"
GATE_HPP2_SHA = "2e36d69481fafcde7aede8ae4fedf3d5477f91ee9846bcd4ae2975f32a4ba1a5"
OUT_ROWS, OUT_WIN, OUT_LOSS = 6918, 234, 6684
EXPECT_QUAD = {"k10": "85,15000000,2,3787250"}
CLASS_INDEX = 12264
SCRATCH_DISCLOSED_SHA = "9ddb7f44c0676f5657f3babde760400da0def2aedd5b563c8dd9104e5b216f46"
GATE_RAW_SHA = "255af8f9b8f173dce70ae2e8fa76c62d6b458c53c87394c840357217d1fd7ee5"
# expected merged output byte-sha: measured independently by the published
# k10 LOSS-adoption premeasure (commit 49950cd1, SCEN scratch cache 4dced109)
# AND reproduced here fresh pre-declaration by the pinned merger itself
MERGED_EXPECT_SHA = "4dced10906a0600546cc83d351d87718f9237cd62efb4b08100378cf02afa37f"
OUTNAME = "merged-exact-s5-chain-plus-k10-415098-15m-20261129.cache"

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
        if "NOT republished here" in ann.group(0):
            # deliberately-absent pinned-by-sha replica runner (annotation
            # discloses it is byte-identical to a previously published
            # runner and is NOT republished in this kit): skipped from
            # file verification, disclosed.
            return None, None
        f2 = f2[:ann.start()]
        rel = f2.strip()
    for pref in (f"research/experiments/{kitname}/", f"{kitname}/"):
        if rel.startswith(pref): rel = rel[len(pref):]
    return sha, rel

def verify_kit(kit):
    man = kit / "MANIFEST-sha256.txt"
    if not man.exists(): die(f"missing MANIFEST in {kit}")
    self_lines = 0
    skipped_lines = []
    for line in man.read_text().strip().split("\n"):
        sha, rel = parse_manifest_line(line, kit.name)
        if rel is None:
            skipped_lines.append(line)
            continue
        if rel == "MANIFEST-sha256.txt":
            # self-referential line: a manifest cannot contain its own
            # sha256; excluded from verification and disclosed.
            self_lines += 1
            continue
        f = kit / rel
        if not f.exists() or SHA(f) != sha:
            die(f"kit MANIFEST mismatch: {kit.name}/{rel}")
    return self_lines, skipped_lines

self_line_kits = {}
skipped_manifest_lines = {}
for name, kit in [("reescalation", REPL)]:
    self_line_kits[kit.name], skipped_manifest_lines[kit.name] = verify_kit(kit)

# ---- G1 live re-run of the published C++ gate (scratch copy) ------------
for name, budget_quad in (("k10", EXPECT_QUAD["k10"]),):
    scratch = ROOT / f"gaterun-{name}"
    if scratch.exists(): die(f"gaterun-{name} scratch already exists (stale)")
    subprocess.run(["cp", "-r", str(REPL), str(scratch)], check=True)
    for p in (f"{name}.p1.out", f"{name}.p2.out"):
        (scratch / "output" / "raw" / p).unlink(missing_ok=True)
    env = dict(os.environ)
    env["GATE_BIN"] = os.environ.get("GATE_BIN", str(ROOT / "gate_bin"))
    r = subprocess.run(["bash", str(scratch / "scripts" / "gate_runner.sh"),
                        name, "15000000", budget_quad],
                       capture_output=True, text=True, env=env, cwd=str(scratch))
    if r.returncode != 0: die(f"live gate re-run {name} rc!=0: " + r.stdout + r.stderr)
    if r.stdout.strip() != f"{name} GATE-PASS {budget_quad}":
        die(f"live gate re-run {name} output: {r.stdout!r}")
    live1 = (scratch / "output" / "raw" / f"{name}.p1.out").read_text()
    pub1 = (REPL / "raws" / f"gate-at15m-{name}-fresh-p1.out").read_text()
    lg = lambda t: re.search(r"^replay,0,5,(\d+),0,(\d+),(\d+),(\d+),\d+,(\d+),(\d+)$", t, re.M).groups()
    if lg(live1) != lg(pub1): die(f"live gate raw != published raw {name}")
    if SHA(REPL / "raws" / f"gate-at15m-{name}-fresh-p1.out") != GATE_RAW_SHA \
       or SHA(REPL / "raws" / f"gate-at15m-{name}-fresh-p2.out") != GATE_RAW_SHA:
        die(f"published gate raws sha {name}")

# ---- G2 re-parse of the pillars (single row) -----------------------------
def quad(path):
    t = Path(path).read_text()
    m = re.search(r"^replay,0,5,(\d+),0,(\d+),(\d+),(\d+),\d+,(\d+),(\d+)$", t, re.M)
    if not m: die(f"bad replica raw: {path}")
    return (m.group(1), m.group(2), m.group(3), m.group(4)), (m.group(5), m.group(6))

for name, lo, hi, res, nodes, legal in ROWS:
    q1, k1 = quad(REPL / "raws" / f"raws-at15m-{name}-p1.raw")
    q2, k2 = quad(REPL / "raws" / f"raws-at15m-{name}-p2.raw")
    if q1 != q2 or k1 != k2: die(f"replica pair mismatch {name}")
    if q1 != (str(legal), "15000000", str(res), str(nodes)): die(f"replica quad {name}: {q1}")
    if k1 != (str(lo), str(hi)): die(f"replica key {name}")
    g1 = (REPL / "raws" / f"gate-at15m-{name}-fresh-p1.out").read_text()
    g2 = (REPL / "raws" / f"gate-at15m-{name}-fresh-p2.out").read_text()
    gg = lambda t: re.search(r"^replay,0,5,(\d+),0,(\d+),(\d+),(\d+),\d+,(\d+),(\d+)$", t, re.M).groups()
    if gg(g1) != gg(g2): die(f"gate pair mismatch {name}")
    if gg(g1) != (str(legal), "15000000", str(res), str(nodes), str(lo), str(hi)):
        die(f"gate quad {name}: {gg(g1)}")
    if gg(g1) != q1 + k1: die(f"gate quad != jsreplay quad {name}")
    # ---- G2b: published batch-summary cross-check (k10-specific) --------
    bs = json.loads((REPL / "batch-summary.json").read_text())
    at = bs["keys"][name]["at15m"]
    if at["result"] != res or at["nodes"] != nodes or at["pair"] != "node-identical":
        die(f"batch-summary at15m cross-check {name}")
    if bs["keys"][name]["legal"] != legal: die(f"batch-summary legal {name}")
    if bs["keys"][name]["s5_index"] != 415098: die(f"batch-summary s5_index {name}")
    if bs["keys"][name]["serving_class"] != 12264: die(f"batch-summary serving class {name}")
    if bs["keys"][name]["key"] != f"{lo}:{hi}": die(f"batch-summary key {name}")
    hb = bs["head_basis"]
    if hb["rows"] != BASE_ROWS or hb["win"] != BASE_WIN or hb["loss"] != BASE_LOSS or hb["sha256"] != "f532e6ed":
        die(f"batch-summary head basis {name}")
    if bs["declaration_commit"] != "d2dabdebf01edee97ac6b437ed2e2a16ae094152":
        die(f"batch-summary declaration commit {name}")
    # ---- G2c: scratch-disclosed pair (k10-specific) ---------------------
    dp1 = REPL / "raws" / f"scratch-{name}-at15m-disclosed-p1.raw"
    dp2 = REPL / "raws" / f"scratch-{name}-at15m-disclosed-p2.raw"
    if SHA(dp1) != SCRATCH_DISCLOSED_SHA or SHA(dp2) != SCRATCH_DISCLOSED_SHA:
        die(f"scratch-disclosed sha {name}")
    fresh_p2 = (REPL / "raws" / f"raws-at15m-{name}-p2.raw").read_bytes()
    if dp2.read_bytes() != fresh_p2 or dp1.read_bytes() != fresh_p2:
        die(f"scratch-disclosed pair != fresh p2 raw {name}")
    qd, _ = quad(dp1)
    if qd != q1: die(f"scratch-disclosed p1 quad != fresh p1 quad {name}")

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
comment = """# n11 k10 415098 15M canonical LOSS-row adoption increment
#   (n11-k10-415098-15m-adoption-20261129, 2026-11-29) -
#   fresh 1-row increment: 1 LOSS (k10 1152921504606880801:0, s5 index
#   415098, serving class 12264).  The canonical head of record
#   advances from merged-exact-s5-chain-plus-k09-415097-15m
#   (sha256 f532e6ed..., 6,917 rows WIN 234 / LOSS 6,683) by consuming
#   exactly the 1 published k10 415098 15M LOSS row - the SECOND
#   worklist-head LOSS of the k01-k10 chain (WIN-stop did not fire;
#   WIN-specific mechanism).  Sources of record (all re-verified live
#   by this maker against published bytes): the k10 415098 15M
#   reescalation kit 759a839e (fresh replica 15M cold pair LOSS(2)
#   nodes 3,787,250 = 25.2% of budget, pair node-identical,
#   batch-summary cross-checked G2b, scratch-disclosed p1/p2
#   byte-identical to the fresh p2 raw G2c 9ddb7f44) and the C++
#   scrutiny gate evidence in the same kit (GATE-PASS with live
#   runner re-run at the 15M budget; 2-implementation node-exact
#   LOSS agreement, raws 255af8f9; NO third implementation exists
#   for k10, disclosed).
# Every adopted key is fresh to BASE f532e6ed... (absent from the
#   canonical head), quarantine-free and canonical-safe per
#   s5_evidence_policy; adopted node total 3,787,250
#   (bookkeeping, never verdicts).
# NO root verdict is consumed. The published k10 LOSS-adoption
#   premeasure (commit 49950cd1, measured fresh at head f532e6ed)
#   predicts: ZERO class-status flips (census 34,334/186/39/390
#   unchanged), serving class 12264 rank-1 unknown_now 32 -> 31
#   via its OWN row, worklist 64,237 -> 64,236 (new head s5 415099,
#   key 1152921504606856225:0, legal 91), update8 resolved 303 ->
#   304 inside baseline, joint greedy 43,174 -> 43,173, exactly 1
#   per-root reroute; the graph-level owner union of s5 415098 is
#   [12264, 12273, 12274, 24674] (only 12264 is inside the current
#   closure ladder) - to be confirmed by the follow-up flip-census
#   reaudit; LOSS rows do NOT drive owner-class exclusion in the
#   update8/refresh machinery; nodes are bookkeeping, never
#   verdicts; the standard 11x11 empty board, every central-reply
#   root, the two-stone root {60,27} and its remaining third moves
#   {100,108} stay UNKNOWN.
"""
inc = comment + "".join(f"s5verdict,{lo},{hi},5,{res},{nodes}\n" for _, lo, hi, res, nodes, legal in ROWS)
(KIT / "output" / "increment-k10-415098-15m-adoption-20261129.cache").write_text(inc)

man = {
 "schema": "n11-k10-415098-15m-loss-adoption-manifest-v1",
 "base": {"path": "merged-exact-s5-chain-plus-k09-415097-15m-20261129.cache", "sha256": BASE_SHA,
          "rows": BASE_ROWS, "win": BASE_WIN, "loss": BASE_LOSS},
 "rows": [{"name": n, "key": f"{lo}:{hi}", "result": res, "nodes": nodes, "class_index": CLASS_INDEX} for n, lo, hi, res, nodes, legal in ROWS],
 "expected_merged_shape": {"rows": OUT_ROWS, "win": OUT_WIN, "loss": OUT_LOSS},
 "expected_merged_sha256": MERGED_EXPECT_SHA,
 "merger_sha256": MERGER_SHA,
 "kits": {"reescalation": "n11-twentyfifth-remainder-k10-415098-15m-reescalation-20261129 (759a839e; single kit carrying BOTH the jsreplay replica pair and the C++ scrutiny gate raws; batch-summary cross-checked G2b; scratch-disclosed pair byte-identity G2c 9ddb7f44)"},
 "premeasure": "k10 LOSS-row adoption premeasure commit 49950cd1 (SCEN scratch cache 4dced109 measured fresh at head f532e6ed): ZERO class-status flips, ladder 796 stay, class 12264 rank-1 unknown_now 32 -> 31 via its OWN row, worklist 64,237 -> 64,236 (new head s5 415099 legal 91), update8 resolved 303 -> 304 inside baseline, joint greedy 43,174 -> 43,173, exactly 1 per-root reroute; graph owner union [12264, 12273, 12274, 24674], only 12264 inside the current closure ladder; the premeasure SCEN cache is byte-identical to this maker's merger output (expected_merged_sha256) - independently reproduced pre-declaration by the pinned merger",
 "nodes_total_bookkeeping": 3787250,
 "status_guard": "adoption bookkeeping only; NO verdict consumed; LOSS row, not a class verdict, not a win-hit, not a coverage event; 11x11 UNKNOWN",
}
(KIT / "adoption-manifest.json").write_text(json.dumps(man, indent=1) + "\n")

# ---- G6 merge x3 -------------------------------------------------------
outs = []
for i in (1, 2, 3):
    outp = ROOT / f"merged-run{i}.cache"
    audp = ROOT / f"merge-audit-run{i}.json"
    rc = subprocess.run([sys.executable, str(MERGER), "merge", "--out", str(outp),
                         "--audit", str(audp), str(BASE),
                         str(KIT / "output" / "increment-k10-415098-15m-adoption-20261129.cache")],
                        capture_output=True, text=True)
    if rc.returncode != 0: die(f"merger run{i} rc!=0: {rc.stdout}{rc.stderr}")
    outs.append(outp.read_bytes())
if outs[0] != outs[1] or outs[1] != outs[2]: die("merger outputs not byte-identical")
mrows = [l.split(",") for l in outs[0].decode().strip().split("\n") if l.startswith("s5verdict,")]
if len(mrows) != OUT_ROWS: die(f"merged rows {len(mrows)}")
win = sum(1 for m in mrows if m[4] == "1"); loss = sum(1 for m in mrows if m[4] == "2")
if win != OUT_WIN or loss != OUT_LOSS: die(f"merged shape {win}/{loss}")
merged_sha = hashlib.sha256(outs[0]).hexdigest()
if merged_sha != MERGED_EXPECT_SHA: die(f"merged sha != premeasure SCEN sha: {merged_sha}")
(KIT / "output" / "merged").mkdir(exist_ok=True)
(KIT / "output" / "merged" / OUTNAME).write_bytes(outs[0])
for i in (1, 2, 3):
    (KIT / "output" / "merged" / f"merge-audit-run{i}.json").write_bytes((ROOT / f"merge-audit-run{i}.json").read_bytes())

print(json.dumps({"verdict": "MAKER-PASS",
                  "increment_sha256": SHA(KIT / "output" / "increment-k10-415098-15m-adoption-20261129.cache"),
                  "merged_sha256": merged_sha,
                  "rows": OUT_ROWS, "win": OUT_WIN, "loss": OUT_LOSS,
                  "manifest_self_line_kits": self_line_kits}))
