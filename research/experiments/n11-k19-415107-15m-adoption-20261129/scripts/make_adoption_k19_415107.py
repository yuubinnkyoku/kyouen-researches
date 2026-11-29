#!/usr/bin/env python3
# n11 k19 415107 15M LOSS-row canonical adoption maker.
# Template: make_adoption_k18_415106.py (published k18 415106 15M adoption
# kit lineage, kit MANIFEST 1bde31f7, maker sha 45046683), adapted for the
# ELEVENTH worklist-head LOSS-row adoption of the chain (k19 s5 415107,
# key 1152921504606848033:4, serving class 12264). AMENDMENT inherited from
# the k10-k18 makers: the pinned merger s5_union_merge.py (90711961) is NOT
# republished anywhere in main and is not reconstructible in this
# environment; G6 therefore runs the hand-merge procedure whose merge rule
# was identified and calibrated byte-exact against published bytes seven
# times (k10 head 4dced109 + k11 increment -> published k11 head of record
# dd36b1df; k12 head ad76f552 + k13 increment -> published k13 head of
# record a53b5863; k13 head a53b5863 + k14 increment -> published k14 head
# of record 2aa66d04; k14 head 2aa66d04 + k15 increment -> published k15
# head of record 54aaa796; k15 head 54aaa796 + k16 increment -> published
# k16 head of record a0aeb868; k16 head a0aeb868 + k17 increment ->
# published k17 head of record 5d4106a5; k17 head 5d4106a5 + k18 increment
# -> published k18 head of record 0efa02ca; all re-verified live on this
# host before this Part by the published k19 premeasure commit 2efe38c6:
# k15+k16 -> a0aeb868, k16+k17 -> 5d4106a5, k17+k18 -> 0efa02ca all
# byte-exact). Disclosed in the declaration.
# DISCLOSED maker adaptation vs the k18 maker: the k19 scratch-disclosed
# C++ pair (d4ffb682 both passes, wall_s 5/5) is NOT byte-identical to the
# fresh formal pair (dbe1d3dd both passes, wall_s 4/4) - the two pairs
# differ ONLY in the wall_s bookkeeping field (a wall_s-straddling pair
# like k16's, disclosed in the k19 reescalation kit c7329b1a) - so the G2c
# scratch check is the k16-style wall_s-excluded node-identity version
# (the k18 maker's strict byte-identity logic is replaced accordingly).
# The third_impl fresh pair (wall_s 9.00/8.98) and scratch-disclosed pair
# (wall_s 9.21/9.17) reproduce each other on all node-level fields as
# before. FAIL-closed: any pin/kit/freshness/quarantine/shape drift aborts
# with GATE FAILED and no kit is emitted.
import hashlib, json, os, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE
KB = ROOT / "kitbuild" / "research" / "experiments"
KIT = ROOT / "kitout" / "research" / "experiments" / "n11-k19-415107-15m-adoption-20261129"
REPL = KB / "n11-twentyfifth-remainder-k19-415107-15m-reescalation-20261129"
# the k19 reescalation kit carries the C++ scrutiny gate raws and the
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
    ("k19", 1152921504606848033, 4, 2, 2543598, 87),
]
BASE_SHA = "0efa02cab39d27101043291692bed265d22fdf5fecacd4fb999cc017ebfc2d56"
BASE_ROWS, BASE_WIN, BASE_LOSS = 6926, 234, 6692
POLICY_SHA = "78655e94480920de48a6fe8792e02e611513ddee7f685b422bbb2b08af5c95e2"
QUAR_SHA = "81d231604d3a095c115135e05ca393d6be83e1aadde4f614d3b5a9cc67d17fe9"
GATE_SRC_SHA = "9193f5b6065e0fbcad2ef7c65f386187701cafa1f5b718cc35a5cbb0d138f92e"
GATE_HPP1_SHA = "5976935dcfccb9b5a26fa68f8de20868ce45363dd8c372dcd67d9b841167e7f5"
GATE_HPP2_SHA = "2e36d69481fafcde7aede8ae4fedf3d5477f91ee9846bcd4ae2975f32a4ba1a5"
OUT_ROWS, OUT_WIN, OUT_LOSS = 6927, 234, 6693
EXPECT_QUAD = {"k19": "87,15000000,2,2543598"}
CLASS_INDEX = 12264
SCRATCH_DISCLOSED_P1_SHA = "d4ffb68295dc60db0b351e551300fe08caee2b42eac936ea9c5bba9427aa4513"
SCRATCH_DISCLOSED_P2_SHA = "d4ffb68295dc60db0b351e551300fe08caee2b42eac936ea9c5bba9427aa4513"
GATE_RAW_SHA = "dbe1d3dd034bb1e058921e9aeddcb1c05b6bbd69d5ec7006a4470bd09398b3ce"
THIRD_SCRATCH_P1_SHA = "8fb951db65672a4d22e3d1e2704b0a672c94314bda9df5664596b9e8ed25d641"
THIRD_SCRATCH_P2_SHA = "19ff351648c0160873366c9ab7440ee9381ce19c47bdf64a8bd0bb3db0e084cc"
THIRD_FRESH_P1_SHA = "e001c58caf3b436b7a4127d4d1b2e34a36a4a92ee6bc4172139cff700d2cbbe5"
THIRD_FRESH_P2_SHA = "68bb73561067fefdf5485914363c7c083d40f0f704a7d320f8cce65a9ad13529"
THIRD_NODES, THIRD_EXPANSIONS, THIRD_TT, THIRD_QUADS = 2889644, 1727390, 29038, 95670
# expected merged output byte-sha: measured independently by the published
# k19 LOSS-adoption premeasure (commit 2efe38c6, SCEN scratch cache eb147098
# measured fresh at head 0efa02ca)
# AND reproduced here pre-declaration by the calibrated hand-merge procedure
MERGED_EXPECT_SHA = "eb147098cd7a18a06889d630119e2caa4be5c565bd444db406728853a7f2d966"
OUTNAME = "merged-exact-s5-chain-plus-k19-415107-15m-20261129.cache"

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
for name, budget_quad in (("k19", EXPECT_QUAD["k19"]),):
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
    m = re.fullmatch(r"third,k19,5,(\d+),(\d+),(\d+),(\d+),(\d+),([\d.]+),(\d+),(\d+),(\w+),quads=(\d+),ttOverwrites=(\d+),memoPower=(\d+)", t)
    if not m: die(f"bad third raw: {path}")
    return m.groups()

for name, lo, hi, res, nodes, legal in ROWS:
    # C++ scrutiny gate fresh pair (byte-identical pair, both dbe1d3dd)
    g1, k1 = quad(REPL / "raws" / f"gate-at15m-{name}-fresh-p1.out")
    g2, k2 = quad(REPL / "raws" / f"gate-at15m-{name}-fresh-p2.out")
    if g1 != g2 or k1 != k2: die(f"gate pair mismatch {name}")
    if g1 != (str(legal), "15000000", str(res), str(nodes)): die(f"gate quad {name}: {g1}")
    if k1 != (str(lo), str(hi)): die(f"gate key {name}")
    # the kit's raws-at15m pair is the same C++ fresh pair (byte-identical,
    # disclosed in the kit MANIFEST); cross-check quads and bytes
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
    if bs["keys"][name]["s5_index"] != 415107: die(f"batch-summary s5_index {name}")
    if bs["keys"][name]["serving_class"] != 12264: die(f"batch-summary serving class {name}")
    if bs["keys"][name]["key"] != f"{lo}:{hi}": die(f"batch-summary key {name}")
    hb = bs["head_basis"]
    if hb["rows"] != BASE_ROWS or hb["win"] != BASE_WIN or hb["loss"] != BASE_LOSS or hb["sha256"] != "0efa02ca":
        die(f"batch-summary head basis {name}")
    if not bs["declaration_commit"].startswith("a3c53165"):
        die(f"batch-summary declaration commit {name}")
    # ---- G2c: scratch-disclosed pair (wall_s-excluded node-identity for
    # k19: the scratch C++ pair d4ffb682 (wall_s 5/5) is NOT byte-identical
    # to the fresh formal pair dbe1d3dd (wall_s 4/4) - the two pairs
    # differ ONLY in the wall_s bookkeeping field, a wall_s-straddling
    # pair like k16's, disclosed in the k19 reescalation kit) -------------
    dp1 = REPL / "raws" / f"scratch-{name}-at15m-disclosed-p1.raw"
    dp2 = REPL / "raws" / f"scratch-{name}-at15m-disclosed-p2.raw"
    if SHA(dp1) != SCRATCH_DISCLOSED_P1_SHA or SHA(dp2) != SCRATCH_DISCLOSED_P2_SHA:
        die(f"scratch-disclosed sha {name}")
    qd1, kd1 = quad(dp1)
    qd2, kd2 = quad(dp2)
    if qd1 != g1 or kd1 != k1: die(f"scratch-disclosed p1 quad != gate p1 quad {name}")
    if qd2 != g1 or kd2 != k1: die(f"scratch-disclosed p2 quad != gate p2 quad {name}")
    # node-identity vs the fresh pair: byte-identity on every line EXCEPT
    # the replay row's wall_s field (field 9 of the comma-separated row)
    fresh_p1_lines = (REPL / "raws" / f"raws-at15m-{name}-p1.raw").read_text().splitlines()
    def strip_walls(lines):
        out = []
        for l in lines:
            if l.startswith("replay,"):
                f = l.split(",")
                out.append(",".join(f[:8] + f[9:]))
            elif l.startswith("# replay_done"):
                m2 = re.match(r"^(# replay_done rows=\d+) wall_s=\d+$", l)
                if not m2: die(f"bad replay_done line {name}")
                out.append(m2.group(1) + " wall_s=WS")
            else:
                out.append(l)
        return out
    if strip_walls(dp1.read_text().splitlines()) != strip_walls(fresh_p1_lines):
        die(f"scratch-disclosed p1 != fresh p1 raw outside wall_s {name}")
    if strip_walls(dp2.read_text().splitlines()) != strip_walls(fresh_p1_lines):
        die(f"scratch-disclosed p2 != fresh p1 raw outside wall_s {name}")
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
comment = """# n11 k19 415107 15M canonical LOSS-row adoption increment
#   (n11-k19-415107-15m-adoption-20261129, 2026-11-29) -
#   fresh 1-row increment: 1 LOSS (k19 1152921504606848033:4, s5 index
#   415107, serving class 12264).  The canonical head of record
#   advances from merged-exact-s5-chain-plus-k18-415106-15m
#   (sha256 0efa02ca..., 6,926 rows WIN 234 / LOSS 6,692) by consuming
#   exactly the 1 published k19 415107 15M LOSS row - the ELEVENTH
#   consecutive worklist-head LOSS of the k01-k19 chain (WIN-stop did
#   not fire; WIN-specific mechanism).  Sources of record (all
#   re-verified live by this maker against published bytes): the k19
#   415107 15M reescalation kit c7329b1a (fresh C++ scrutiny-gate 15M
#   cold pair LOSS(2) nodes 2,543,598 = 17.0% of budget, pair
#   node-identical and byte-identical to the kit raws-at15m pair
#   dbe1d3dd, the scratch-disclosed pair d4ffb682 wall_s-straddling
#   like k16's, all 4 cold passes node-identical, batch-summary
#   cross-checked G2b, G2c wall_s-excluded node-identity) and the
#   independent second implementation third_impl.js 08ea958f
#   (republished in the kit scripts/, fresh pair LOSS(2) nodes
#   2,889,644 / expansions 1,727,390 / ttOverwrites 29,038 / quads
#   95,670, pair identical on all node-level fields, legalDerived
#   87 == legalIn, G2d; node-exact jsreplay agreement is NOT
#   available - the jsreplay runner 84585617 is not republished in
#   main and not reconstructible in this environment, amendment
#   disclosed in kit 926572e6 lineage and superseded if a later lane
#   republishes it).
# Every adopted key is fresh to BASE 0efa02ca... (absent from the
#   canonical head), quarantine-free and canonical-safe per
#   s5_evidence_policy; adopted node total 2,543,598
#   (bookkeeping, never verdicts).
# NO root verdict is consumed. The published k19 LOSS-adoption
#   premeasure (commit 2efe38c6, measured fresh at head 0efa02ca)
#   predicts: ZERO class-status flips (census 34,334/186/39/390
#   unchanged), serving class 12264 rank-1 unknown_now 23 -> 22 via
#   its OWN row, ZERO ladder membership churn with exactly ONE cell
#   churn (only the rank-1 cell changes, via its own row), worklist
#   64,228 -> 64,227 (new head s5 415108, key 1152921513196782625:0,
#   legal 87), update8 resolved 312 -> 313 inside baseline, joint
#   greedy 43,163 -> 43,163 UNCHANGED (the fourth zero-change
#   joint-greedy step of the chain), exactly 1 per-root reroute
#   (root 5, 2,855 -> 2,854); the graph-level owner union of s5
#   415107 is [12264, 12303, 12328, 28007] (only 12264 is inside the
#   current closure ladder; the three off-ladder co-owners
#   12303/12328/28007 each drop exactly one unknown child in the
#   full s4_cost frame, none crossing a ladder tie; the dual-frame
#   direct-superset arithmetic is disclosed per the k17 reaudit
#   precedent and re-measured at the follow-up flip-census reaudit)
#   - to be confirmed by the follow-up flip-census reaudit; LOSS rows
#   do NOT drive owner-class exclusion in the update8/refresh
#   machinery; nodes are bookkeeping, never verdicts; the standard
#   11x11 empty board, every central-reply root, the two-stone root
#   {60,27} and its remaining third moves {100,108} stay UNKNOWN.
"""
inc = comment + "".join(f"s5verdict,{lo},{hi},5,{res},{nodes}\n" for _, lo, hi, res, nodes, legal in ROWS)
(KIT / "output" / "increment-k19-415107-15m-adoption-20261129.cache").write_text(inc)

man = {
 "schema": "n11-k19-415107-15m-loss-adoption-manifest-v1",
 "base": {"path": "merged-exact-s5-chain-plus-k18-415106-15m-20261129.cache", "sha256": BASE_SHA,
          "rows": BASE_ROWS, "win": BASE_WIN, "loss": BASE_LOSS},
 "rows": [{"name": n, "key": f"{lo}:{hi}", "result": res, "nodes": nodes, "class_index": CLASS_INDEX} for n, lo, hi, res, nodes, legal in ROWS],
 "expected_merged_shape": {"rows": OUT_ROWS, "win": OUT_WIN, "loss": OUT_LOSS},
 "expected_merged_sha256": MERGED_EXPECT_SHA,
 "merge_procedure": "hand-merge (AMENDMENT): the pinned merger s5_union_merge.py (sha256 90711961...) is NOT republished in main and not reconstructible in this environment; G6 runs the hand-merge procedure calibrated byte-exact seven times against published bytes (k10 head 4dced109 + k11 increment -> published k11 head dd36b1df; k12 head ad76f552 + k13 increment -> published k13 head a53b5863; k13 head a53b5863 + k14 increment -> published k14 head 2aa66d04; k14 head 2aa66d04 + k15 increment -> published k15 head 54aaa796; k15 head 54aaa796 + k16 increment -> published k16 head a0aeb868; k16 head a0aeb868 + k17 increment -> published k17 head 5d4106a5; k17 head 5d4106a5 + k18 increment -> published k18 head 0efa02ca)",
 "kits": {"reescalation": "n11-twentyfifth-remainder-k19-415107-15m-reescalation-20261129 (c7329b1a; C++ scrutiny gate fresh pair + kit raws-at15m pair byte-identical dbe1d3dd; scratch-disclosed pair d4ffb682 wall_s-straddling like k16's, G2c wall_s-excluded node-identity; batch-summary cross-checked G2b; third_impl.js 08ea958f republished, G2d result-level corroboration LOSS(2) nodes 2889644; jsreplay runner not republished, amendment)"},
 "premeasure": "k19 LOSS-row adoption premeasure commit 2efe38c6 (SCEN cache eb147098 measured fresh at head 0efa02ca): ZERO class-status flips, ladder 796 with ZERO membership churn and exactly ONE cell churn (class 12264 rank-1 unknown_now 23 -> 22 via its OWN row), worklist 64,228 -> 64,227 (new head s5 415108 legal 87), update8 resolved 312 -> 313 inside baseline, joint greedy 43,163 -> 43,163 UNCHANGED (fourth zero-change step of the chain), exactly 1 per-root reroute (root 5, 2,855 -> 2,854); graph owner union [12264, 12303, 12328, 28007] (only 12264 inside the current closure ladder; co-owners 12303/12328/28007 each drop exactly one unknown child in the full s4_cost frame, dual-frame direct-superset arithmetic re-measured at the reaudit per the k17 precedent), the premeasure SCEN cache is byte-identical to this maker hand-merge output (expected_merged_sha256) - hand-merge calibrated on k12->k13, k13->k14, k14->k15, k15->k16, k16->k17 and k17->k18 (published heads reproduced byte-exact) and reproduced pre-declaration",

 "nodes_total_bookkeeping": 2543598,
 "status_guard": "adoption bookkeeping only; NO verdict consumed; LOSS row, not a class verdict, not a win-hit, not a coverage event; 11x11 UNKNOWN",
}
(KIT / "adoption-manifest.json").write_text(json.dumps(man, indent=1) + "\n")

# ---- G6 hand-merge x3 (calibrated procedure; merger not republished) ----
def hand_merge(base_bytes, inc_text):
    # merge rule (calibrated byte-exact against published k10->k11, k12->k13,
    # k13->k14, k14->k15, k15->k16, k16->k17 and k17->k18 bytes): keep the
    # BASE header line unchanged, keep all BASE rows, insert each increment
    # row at its (lo, hi) numeric-sorted position; verdict-symmetric (this
    # Part adopts only fresh keys, so no overwrite path is exercised).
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

inc_text = (KIT / "output" / "increment-k19-415107-15m-adoption-20261129.cache").read_text()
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
                     "k16 head a0aeb868 + k17 increment -> published k17 head of record 5d4106a5 (byte-exact, re-verified live on this host before this Part)",
                     "k17 head 5d4106a5 + k18 increment -> published k18 head of record 0efa02ca (byte-exact, re-verified live on this host before this Part by the published k19 premeasure commit 2efe38c6)"],
     "base_sha256": BASE_SHA,
     "increment_sha256": SHA(KIT / "output" / "increment-k19-415107-15m-adoption-20261129.cache"),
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
                  "increment_sha256": SHA(KIT / "output" / "increment-k19-415107-15m-adoption-20261129.cache"),
                  "merged_sha256": merged_sha,
                  "rows": OUT_ROWS, "win": OUT_WIN, "loss": OUT_LOSS,
                  "manifest_self_line_kits": self_line_kits}))
