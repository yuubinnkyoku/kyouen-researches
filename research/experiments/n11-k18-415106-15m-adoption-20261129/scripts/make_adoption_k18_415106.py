#!/usr/bin/env python3
# n11 k18 415106 15M LOSS-row canonical adoption maker.
# Template: make_adoption_k17_415105.py (published k17 415105 15M adoption
# kit lineage, kit 3107e06d), adapted for the TENTH worklist-head
# LOSS-row adoption of the chain (k18 s5 415106, key 1152921504606848033:268435456,
# serving class 12264). AMENDMENT inherited from the k10-k17 makers: the
# pinned merger s5_union_merge.py (90711961) is NOT republished anywhere in
# main and is not reconstructible in this environment; G6 therefore runs the
# hand-merge procedure whose merge rule was identified and calibrated
# byte-exact against published bytes five times (k10 head 4dced109 + k11
# increment -> published k11 head of record dd36b1df; k12 head ad76f552 + k13
# increment -> published k13 head of record a53b5863; k13 head a53b5863 + k14
# increment -> published k14 head of record 2aa66d04; k14 head 2aa66d04 + k15
# increment -> published k15 head of record 54aaa796; k15 head 54aaa796 + k16
# increment -> published k16 head of record a0aeb868; k16 head a0aeb868 +
# k17 increment -> published k17 head of record 5d4106a5; all re-verified
# live on this host before this Part). Disclosed in the declaration.
# DISCLOSED maker adaptation vs the k16 maker: the k18 scratch-disclosed C++
# pair IS byte-identical to the fresh formal gate pair (all four cold passes
# 04975a19, like k15's scratch pair and unlike k16's wall_s-straddling pair),
# so the G2c scratch check is the STRICT byte-identity version (no wall_s
# adaptation needed); the k16 maker's disclosed wall_s-straddle logic is
# replaced accordingly. The third_impl scratch pair (wall_s 11.49/11.59, plus
# a third disclosed scratch pass wall_s 11.57 agreeing on every node-level
# field) reproduces the fresh pair on all node-level fields as before.
# FAIL-closed: any pin/kit/freshness/quarantine/shape drift aborts with
# GATE FAILED and no kit is emitted.
import hashlib, json, os, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE
KB = ROOT / "kitbuild" / "research" / "experiments"
KIT = ROOT / "kitout" / "research" / "experiments" / "n11-k18-415106-15m-adoption-20261129"
REPL = KB / "n11-twentyfifth-remainder-k18-415106-15m-reescalation-20261129"
# the k18 reescalation kit carries the C++ scrutiny gate raws and the
# republished canonical third implementation third_impl.js (08ea958f);
# the jsreplay replica runner (84585617) is NOT republished in main and
# is not reconstructible here (amendment disclosed in kit 926572e6 lineage).
BASE = ROOT / "head.cache"
QUAR = ROOT / "results" / "n11-s5-evidence-quarantine.json"
POLICY = ROOT / "pol" / "w" / "x" / "y" / "s5_evidence_policy.py"
GATE_SRC = ROOT / "gate" / "kyouen_dfpn_root.cpp"
GATE_HPP1 = ROOT / "gate" / "kyouen_residual_micro.hpp"
GATE_HPP2 = ROOT / "gate" / "n11_s5_quarantine.hpp"

SHA = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
def die(msg):
    print("GATE FAILED: " + msg, file=sys.stderr); sys.exit(1)

ROWS = [
    ("k18", 1152921504606848033, 268435456, 2, 2794769, 88),
]
BASE_SHA = "5d4106a5bce33894eb74399d7706a041271765690f240b83c184838606bfe509"
BASE_ROWS, BASE_WIN, BASE_LOSS = 6925, 234, 6691
POLICY_SHA = "78655e94480920de48a6fe8792e02e611513ddee7f685b422bbb2b08af5c95e2"
QUAR_SHA = "81d231604d3a095c115135e05ca393d6be83e1aadde4f614d3b5a9cc67d17fe9"
GATE_SRC_SHA = "9193f5b6065e0fbcad2ef7c65f386187701cafa1f5b718cc35a5cbb0d138f92e"
GATE_HPP1_SHA = "5976935dcfccb9b5a26fa68f8de20868ce45363dd8c372dcd67d9b841167e7f5"
GATE_HPP2_SHA = "2e36d69481fafcde7aede8ae4fedf3d5477f91ee9846bcd4ae2975f32a4ba1a5"
OUT_ROWS, OUT_WIN, OUT_LOSS = 6926, 234, 6692
EXPECT_QUAD = {"k18": "88,15000000,2,2794769"}
CLASS_INDEX = 12264
SCRATCH_DISCLOSED_P1_SHA = "04975a19ee7eca543a90d9f24e384f44cf2325e9ed48b3d0fbccd39581a98e12"
SCRATCH_DISCLOSED_P2_SHA = "04975a19ee7eca543a90d9f24e384f44cf2325e9ed48b3d0fbccd39581a98e12"
GATE_RAW_SHA = "04975a19ee7eca543a90d9f24e384f44cf2325e9ed48b3d0fbccd39581a98e12"
THIRD_SCRATCH_P1_SHA = "542db90bc784c6fb9e7ac058ea4e7659a751cfe166de7623ecf389e70efd636d"
THIRD_SCRATCH_P2_SHA = "a11c3feee98bca04f11ee6c41f84812d8eab30dda56e5ed6d325442f0104f7e9"
THIRD_FRESH_P1_SHA = "656ea3ad19efd096d010d0c0f5fdf07d0f14b2592a7b1b43dfcd410d33177f5a"
THIRD_FRESH_P2_SHA = "12d1f351bf9a6b9fbcfc2a760b635da6b993b70a730d1b9f11bc1a5711b36d67"
THIRD_NODES, THIRD_EXPANSIONS, THIRD_TT, THIRD_QUADS = 3206199, 1825665, 66792, 95670
# expected merged output byte-sha: measured independently by the published
# k18 LOSS-adoption premeasure (commit 6b64e6d6, SCEN scratch cache 0efa02ca
# measured fresh at head 5d4106a5)
# AND reproduced here pre-declaration by the calibrated hand-merge procedure
MERGED_EXPECT_SHA = "0efa02cab39d27101043291692bed265d22fdf5fecacd4fb999cc017ebfc2d56"
OUTNAME = "merged-exact-s5-chain-plus-k18-415106-15m-20261129.cache"

# ---- G0 pins -----------------------------------------------------------
for p, want in [(POLICY, POLICY_SHA), (QUAR, QUAR_SHA),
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
for name, budget_quad in (("k18", EXPECT_QUAD["k18"]),):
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
    m_live = re.search(r"^replay,0,5,(\d+),0,(\d+),(\d+),(\d+),\d+,(\d+),(\d+)$", live1, re.M).groups()
    m_pub = re.search(r"^replay,0,5,(\d+),0,(\d+),(\d+),(\d+),\d+,(\d+),(\d+)$", pub1, re.M).groups()
    # wall_s is host-dependent bookkeeping and is EXCLUDED from the
    # live-vs-published comparison (node-exact on every other field)
    if m_live != m_pub: die(f"live gate raw != published raw {name}")
    if SHA(REPL / "raws" / f"gate-at15m-{name}-fresh-p1.out") != GATE_RAW_SHA \
       or SHA(REPL / "raws" / f"gate-at15m-{name}-fresh-p2.out") != GATE_RAW_SHA:
        die(f"published gate raws sha {name}")

# ---- G2 re-parse of the pillars (single row) -----------------------------
def quad(path):
    t = Path(path).read_text()
    m = re.search(r"^replay,0,5,(\d+),0,(\d+),(\d+),(\d+),\d+,(\d+),(\d+)$", t, re.M)
    if not m: die(f"bad gate raw: {path}")
    return (m.group(1), m.group(2), m.group(3), m.group(4)), (m.group(5), m.group(6))

def third_fields(path):
    t = Path(path).read_text().strip()
    m = re.fullmatch(r"third,k18,5,(\d+),(\d+),(\d+),(\d+),(\d+),([\d.]+),(\d+),(\d+),(\w+),quads=(\d+),ttOverwrites=(\d+),memoPower=(\d+)", t)
    if not m: die(f"bad third raw: {path}")
    return m.groups()

for name, lo, hi, res, nodes, legal in ROWS:
    # C++ scrutiny gate fresh pair (byte-identical pair, both 04975a19)
    g1, k1 = quad(REPL / "raws" / f"gate-at15m-{name}-fresh-p1.out")
    g2, k2 = quad(REPL / "raws" / f"gate-at15m-{name}-fresh-p2.out")
    if g1 != g2 or k1 != k2: die(f"gate pair mismatch {name}")
    if g1 != (str(legal), "15000000", str(res), str(nodes)): die(f"gate quad {name}: {g1}")
    if k1 != (str(lo), str(hi)): die(f"gate key {name}")
    # the kit's raws-at15m pair is the same C++ fresh pair (byte-identical,
    # disclosed in the k16 kit); cross-check quads and bytes
    r1, rk1 = quad(REPL / "raws" / f"raws-at15m-{name}-p1.raw")
    r2, rk2 = quad(REPL / "raws" / f"raws-at15m-{name}-p2.raw")
    if r1 != r2 or rk1 != rk2: die(f"raws pair mismatch {name}")
    if r1 != g1 or rk1 != k1: die(f"raws quad != gate quad {name}")
    if (REPL / "raws" / f"raws-at15m-{name}-p1.raw").read_bytes() != (REPL / "raws" / f"gate-at15m-{name}-fresh-p1.out").read_bytes():
        die(f"raws p1 bytes != gate p1 bytes {name}")
    if (REPL / "raws" / f"raws-at15m-{name}-p2.raw").read_bytes() != (REPL / "raws" / f"gate-at15m-{name}-fresh-p2.out").read_bytes():
        die(f"raws p2 bytes != gate p2 bytes {name}")
    # ---- G2b: published batch-summary cross-check ------------------------
    bs = json.loads((REPL / "batch-summary.json").read_text())
    at = bs["keys"][name]["at15m"]
    if at["result"] != res or at["nodes"] != nodes or at["pair"] != "node-identical":
        die(f"batch-summary at15m cross-check {name}")
    if bs["keys"][name]["legal"] != legal: die(f"batch-summary legal {name}")
    if bs["keys"][name]["s5_index"] != 415106: die(f"batch-summary s5_index {name}")
    if bs["keys"][name]["serving_class"] != 12264: die(f"batch-summary serving class {name}")
    if bs["keys"][name]["key"] != f"{lo}:{hi}": die(f"batch-summary key {name}")
    hb = bs["head_basis"]
    if hb["rows"] != BASE_ROWS or hb["win"] != BASE_WIN or hb["loss"] != BASE_LOSS or hb["sha256"] != "5d4106a5":
        die(f"batch-summary head basis {name}")
    if not bs["declaration_commit"].startswith("0dfd47f9"):
        die(f"batch-summary declaration commit {name}")
    # ---- G2c: scratch-disclosed pair (STRICT byte-identity for k18: the
    # scratch C++ pair IS byte-identical to the fresh formal pair - all
    # four cold passes 04975a19, like k15's scratch pair and unlike k16's
    # wall_s-straddling pair - disclosed in the k18 kit) -------------
    dp1 = REPL / "raws" / f"scratch-{name}-at15m-disclosed-p1.raw"
    dp2 = REPL / "raws" / f"scratch-{name}-at15m-disclosed-p2.raw"
    if SHA(dp1) != SCRATCH_DISCLOSED_P1_SHA or SHA(dp2) != SCRATCH_DISCLOSED_P2_SHA:
        die(f"scratch-disclosed sha {name}")
    fresh_p1 = (REPL / "raws" / f"raws-at15m-{name}-p1.raw").read_bytes()
    if dp1.read_bytes() != fresh_p1:
        die(f"scratch-disclosed p1 != fresh p1 raw {name}")
    if dp2.read_bytes() != fresh_p1:
        die(f"scratch-disclosed p2 != fresh p1 raw {name}")
    qd1, kd1 = quad(dp1)
    qd2, kd2 = quad(dp2)
    if qd1 != g1 or kd1 != k1: die(f"scratch-disclosed p1 quad != gate p1 quad {name}")
    if qd2 != g1 or kd2 != k1: die(f"scratch-disclosed p2 quad != gate p2 quad {name}")
    # ---- G2d: third-implementation corroboration ------------------------
    if SHA(REPL / "scripts" / "third_impl.js") != "08ea958ff59c3234ec5ac55c5c40689bd0999a34e101a88ea0546800cc4a1998":
        die(f"third_impl.js pin {name}")
    tp1 = third_fields(REPL / "raws" / f"ti-{name}-fresh-p1.txt")
    tp2 = third_fields(REPL / "raws" / f"ti-{name}-fresh-p2.txt")
    if SHA(REPL / "raws" / f"ti-{name}-fresh-p1.txt") != THIRD_FRESH_P1_SHA \
       or SHA(REPL / "raws" / f"ti-{name}-fresh-p2.txt") != THIRD_FRESH_P2_SHA:
        die(f"third fresh raws sha {name}")
    # node-level fields: legalIn, legalDerived, result, nodes, expansions,
    # key, reason, quads, ttOverwrites, memoPower (wall_s excluded by design)
    nl = lambda t: t[:5] + t[6:]
    if nl(tp1) != nl(tp2): die(f"third fresh pair node-level mismatch {name}")
    if (tp1[0], tp1[1]) != (str(legal), str(legal)): die(f"third legalDerived != legalIn {name}")
    if tp1[2] != str(res): die(f"third result {name}: {tp1[2]}")
    if tp1[3] != str(THIRD_NODES) or tp1[4] != str(THIRD_EXPANSIONS): die(f"third nodes/expansions {name}")
    if tp1[6] != str(lo) or tp1[7] != str(hi): die(f"third key {name}")
    if tp1[8] != "clean": die(f"third reason {name}")
    if tp1[9] != str(THIRD_QUADS) or tp1[10] != str(THIRD_TT): die(f"third quads/tt {name}")
    sp1 = third_fields(REPL / "raws" / f"scratch-{name}-third-disclosed-p1.txt")
    sp2 = third_fields(REPL / "raws" / f"scratch-{name}-third-disclosed-p2.txt")
    if SHA(REPL / "raws" / f"scratch-{name}-third-disclosed-p1.txt") != THIRD_SCRATCH_P1_SHA \
       or SHA(REPL / "raws" / f"scratch-{name}-third-disclosed-p2.txt") != THIRD_SCRATCH_P2_SHA:
        die(f"third scratch-disclosed sha {name}")
    if nl(sp1) != nl(sp2) or nl(sp1) != nl(tp1):
        die(f"third scratch-disclosed pair node-level != fresh pair {name}")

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
comment = """# n11 k18 415106 15M canonical LOSS-row adoption increment
#   (n11-k18-415106-15m-adoption-20261129, 2026-11-29) -
#   fresh 1-row increment: 1 LOSS (k18 1152921504606848033:268435456, s5 index
#   415106, serving class 12264).  The canonical head of record
#   advances from merged-exact-s5-chain-plus-k17-415105-15m
#   (sha256 5d4106a5..., 6,925 rows WIN 234 / LOSS 6,691) by consuming
#   exactly the 1 published k18 415106 15M LOSS row - the TENTH
#   worklist-head LOSS of the k01-k18 chain (WIN-stop did not fire;
#   WIN-specific mechanism).  Sources of record (all re-verified live
#   by this maker against published bytes): the k18 415106 15M
#   reescalation kit 238e3664 (fresh C++ scrutiny-gate 15M cold pair
#   LOSS(2) nodes 2,794,769 = 18.6% of budget, pair node-identical and
#   byte-identical to the kit raws-at15m pair AND to the
#   scratch-disclosed pair - all four cold passes byte-identical
#   04975a19, G2c strict, batch-summary cross-checked G2b) and the
#   independent second implementation third_impl.js 08ea958f
#   (republished in the kit scripts/, fresh pair LOSS(2) nodes
#   3,206,199 / expansions 1,825,665 / ttOverwrites 66,792 / quads
#   95,670, pair identical on all node-level fields, legalDerived
#   88 == legalIn, G2d; node-exact jsreplay agreement is NOT
#   available - the jsreplay runner 84585617 is not republished in
#   main and not reconstructible in this environment, amendment
#   disclosed in kit 926572e6 lineage and superseded if a later lane
#   republishes it).
# Every adopted key is fresh to BASE 5d4106a5... (absent from the
#   canonical head), quarantine-free and canonical-safe per
#   s5_evidence_policy; adopted node total 2,794,769
#   (bookkeeping, never verdicts).
# NO root verdict is consumed. The published k18 LOSS-adoption
#   premeasure (commit 6b64e6d6, measured fresh at head 5d4106a5)
#   predicts: ZERO class-status flips (census 34,334/186/39/
#   390 unchanged), serving class 12264 rank-1 unknown_now 24 -> 23
#   via its OWN row, ZERO ladder membership churn with exactly ONE
#   cell churn (only the rank-1 cell changes, via its own row),
#   worklist 64,229 -> 64,228 (new head s5 415107, key
#   1152921504606848033:4, legal 87), update8 resolved
#   311 -> 312 inside baseline, joint greedy 43,163 -> 43,163
#   UNCHANGED (the third zero-change joint-greedy step of the
#   chain), exactly 1 per-root reroute (root 5, 2,856 -> 2,855);
#   the graph-level owner union of s5 415106 is [12264, 12324,
#   12333, 24629] (only 12264 is inside the current closure ladder;
#   the three off-ladder co-owners 12324/12333/24629 each drop
#   exactly one unknown child in the full s4_cost frame, none
#   crossing a ladder tie; the dual-frame direct-superset arithmetic
#   is disclosed per the k17 reaudit precedent and re-measured at the
#   follow-up flip-census reaudit) - to be
#   confirmed by the follow-up flip-census reaudit; LOSS rows do NOT
#   drive owner-class exclusion in the update8/refresh machinery;
#   nodes are bookkeeping, never verdicts; the standard 11x11 empty
#   board, every central-reply root, the two-stone root {60,27} and
#   its remaining third moves {100,108} stay UNKNOWN.
"""
inc = comment + "".join(f"s5verdict,{lo},{hi},5,{res},{nodes}\n" for _, lo, hi, res, nodes, legal in ROWS)
(KIT / "output" / "increment-k18-415106-15m-adoption-20261129.cache").write_text(inc)

man = {
 "schema": "n11-k18-415106-15m-loss-adoption-manifest-v1",
 "base": {"path": "merged-exact-s5-chain-plus-k17-415105-15m-20261129.cache", "sha256": BASE_SHA,
          "rows": BASE_ROWS, "win": BASE_WIN, "loss": BASE_LOSS},
 "rows": [{"name": n, "key": f"{lo}:{hi}", "result": res, "nodes": nodes, "class_index": CLASS_INDEX} for n, lo, hi, res, nodes, legal in ROWS],
 "expected_merged_shape": {"rows": OUT_ROWS, "win": OUT_WIN, "loss": OUT_LOSS},
 "expected_merged_sha256": MERGED_EXPECT_SHA,
 "merge_procedure": "hand-merge (AMENDMENT): the pinned merger s5_union_merge.py (sha256 90711961...) is NOT republished in main and not reconstructible in this environment; G6 runs the hand-merge procedure calibrated byte-exact six times against published bytes (k10 head 4dced109 + k11 increment -> published k11 head dd36b1df; k12 head ad76f552 + k13 increment -> published k13 head a53b5863; k13 head a53b5863 + k14 increment -> published k14 head 2aa66d04; k14 head 2aa66d04 + k15 increment -> published k15 head 54aaa796; k15 head 54aaa796 + k16 increment -> published k16 head a0aeb868; k16 head a0aeb868 + k17 increment -> published k17 head 5d4106a5)",
 "kits": {"reescalation": "n11-twentyfifth-remainder-k18-415106-15m-reescalation-20261129 (238e3664; C++ scrutiny gate fresh pair + kit raws-at15m pair + scratch-disclosed pair all byte-identical 04975a19; batch-summary cross-checked G2b; scratch-disclosed strict byte-identity G2c; third_impl.js 08ea958f republished, G2d result-level corroboration LOSS(2) nodes 3206199; jsreplay runner not republished, amendment)"},
 "premeasure": "k18 LOSS-row adoption premeasure commit 6b64e6d6 (SCEN cache 0efa02ca measured fresh at head 5d4106a5): ZERO class-status flips, ladder 796 with ZERO membership churn and exactly ONE cell churn (class 12264 rank-1 unknown_now 24 -> 23 via its OWN row), worklist 64,229 -> 64,228 (new head s5 415107 legal 87), update8 resolved 311 -> 312 inside baseline, joint greedy 43,163 -> 43,163 UNCHANGED (third zero-change step of the chain), exactly 1 per-root reroute (root 5, 2,856 -> 2,855); graph owner union [12264, 12324, 12333, 24629] (only 12264 inside the current closure ladder; co-owners 12324/12333/24629 each drop exactly one unknown child in the full s4_cost frame, dual-frame direct-superset arithmetic re-measured at the reaudit per the k17 precedent), the premeasure SCEN cache is byte-identical to this maker hand-merge output (expected_merged_sha256) - hand-merge calibrated on k12->k13, k13->k14, k14->k15, k15->k16 and k16->k17 (published heads reproduced byte-exact) and reproduced pre-declaration",

 "nodes_total_bookkeeping": 2794769,
 "status_guard": "adoption bookkeeping only; NO verdict consumed; LOSS row, not a class verdict, not a win-hit, not a coverage event; 11x11 UNKNOWN",
}
(KIT / "adoption-manifest.json").write_text(json.dumps(man, indent=1) + "\n")

# ---- G6 hand-merge x3 (calibrated procedure; merger not republished) ----
def hand_merge(base_bytes, inc_text):
    # merge rule (calibrated byte-exact against published k10->k11, k12->k13,
    # k13->k14, k14->k15 and k15->k16 bytes): keep the BASE header line unchanged,
    # keep all BASE rows, insert each increment row at its (lo, hi)
    # numeric-sorted position; verdict-symmetric (this Part adopts only
    # fresh keys, so no overwrite path is exercised).
    blines = base_bytes.decode().split("\n")
    if blines[-1] != "": die("hand-merge: BASE does not end with newline")
    header, brows = blines[0], blines[1:-1]
    irows = [l for l in inc_text.split("\n") if l.startswith("s5verdict,")]
    def keyf(row):
        f = row.split(",")
        return (int(f[1]), int(f[2]))
    out = []
    for irow in irows:
        pos = len(out)
        while pos > 0 and keyf(out[pos - 1]) > keyf(irow):
            pos -= 1
        out.insert(pos, irow)
    for brow in brows:
        pos = len(out)
        while pos > 0 and keyf(out[pos - 1]) > keyf(brow):
            pos -= 1
        out.insert(pos, brow)
    return (header + "\n" + "".join(r + "\n" for r in out)).encode()

inc_text = (KIT / "output" / "increment-k18-415106-15m-adoption-20261129.cache").read_text()
outs = []
for i in (1, 2, 3):
    outp = ROOT / f"merged-run{i}.cache"
    outp.write_bytes(hand_merge(BASE.read_bytes(), inc_text))
    audit = {
     "schema": "n11-hand-merge-audit-run%d-v1" % i,
     "procedure": "calibrated hand-merge (pinned merger s5_union_merge.py 90711961 NOT republished in main; amendment disclosed in the declaration)",
     "calibration": ["k10 head 4dced109 + k11 increment -> published k11 head of record dd36b1df (byte-exact, re-verified live on this host before this Part)",
                     "k12 head ad76f552 + k13 increment -> published k13 head of record a53b5863 (byte-exact, re-verified live on this host before this Part)",
                     "k13 head a53b5863 + k14 increment -> published k14 head of record 2aa66d04 (byte-exact, re-verified live on this host before this Part)",
                     "k14 head 2aa66d04 + k15 increment -> published k15 head of record 54aaa796 (byte-exact, re-verified live on this host before this Part)",
                     "k15 head 54aaa796 + k16 increment -> published k16 head of record a0aeb868 (byte-exact, re-verified live on this host before this Part)",
                     "k16 head a0aeb868 + k17 increment -> published k17 head of record 5d4106a5 (byte-exact, re-verified live on this host before this Part)"],
     "base_sha256": BASE_SHA,
     "increment_sha256": SHA(KIT / "output" / "increment-k18-415106-15m-adoption-20261129.cache"),
     "rows_in": BASE_ROWS + len(ROWS),
     "rows_out": None,
     "out_sha256": None,
    }
    outs.append(outp.read_bytes())
    if outs[-1] != outs[0]: die(f"hand-merge run{i} not byte-identical to run1")
    mrows = [l.split(",") for l in outs[-1].decode().strip().split("\n") if l.startswith("s5verdict,")]
    if len(mrows) != OUT_ROWS: die(f"merged rows {len(mrows)}")
    win = sum(1 for m in mrows if m[4] == "1"); loss = sum(1 for m in mrows if m[4] == "2")
    if win != OUT_WIN or loss != OUT_LOSS: die(f"merged shape {win}/{loss}")
    merged_sha = hashlib.sha256(outs[-1]).hexdigest()
    if merged_sha != MERGED_EXPECT_SHA: die(f"merged sha != premeasure SCEN sha: {merged_sha}")
    audit["rows_out"] = OUT_ROWS
    audit["out_sha256"] = merged_sha
    (ROOT / f"merge-audit-run{i}.json").write_text(json.dumps(audit, indent=1) + "\n")
(KIT / "output" / "merged").mkdir(exist_ok=True)
(KIT / "output" / "merged" / OUTNAME).write_bytes(outs[0])
for i in (1, 2, 3):
    (KIT / "output" / "merged" / f"merge-audit-run{i}.json").write_bytes((ROOT / f"merge-audit-run{i}.json").read_bytes())

print(json.dumps({"verdict": "MAKER-PASS",
                  "increment_sha256": SHA(KIT / "output" / "increment-k18-415106-15m-adoption-20261129.cache"),
                  "merged_sha256": merged_sha,
                  "rows": OUT_ROWS, "win": OUT_WIN, "loss": OUT_LOSS,
                  "manifest_self_line_kits": self_line_kits}))
