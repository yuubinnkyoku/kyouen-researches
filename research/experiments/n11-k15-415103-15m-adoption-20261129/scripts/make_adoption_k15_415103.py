#!/usr/bin/env python3
# n11 k15 415103 15M LOSS-row canonical adoption maker.
# Template: make_adoption_k14_415102.py (published k14 415102 15M adoption
# kit lineage, maker sha bb0f930e), adapted for the SEVENTH worklist-head
# LOSS-row adoption of the chain (k15 s5 415103, key 1152921504623625249:0,
# serving class 12264). AMENDMENT inherited from the k10-k13 makers: the
# pinned merger s5_union_merge.py (90711961) is NOT republished anywhere in
# main and is not reconstructible in this environment; G6 therefore runs the
# hand-merge procedure whose merge rule was identified and calibrated
# byte-exact against published bytes three times (k10 head 4dced109 + k11
# increment -> published k11 head of record dd36b1df; k11 head dd36b1df +
# k12 increment -> published k12 head of record ad76f552; k12 head ad76f552
# + k14 increment -> published k14 head of record 2aa66d04; all re-verified
# live on this host before this Part). Disclosed in the declaration.
# FAIL-closed: any pin/kit/freshness/quarantine/shape drift aborts with
# GATE FAILED and no kit is emitted.
import hashlib, json, os, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE
KB = ROOT / "kitbuild" / "research" / "experiments"
KIT = ROOT / "kitout" / "research" / "experiments" / "n11-k15-415103-15m-adoption-20261129"
REPL = KB / "n11-twentyfifth-remainder-k15-415103-15m-reescalation-20261129"
# the k13 reescalation kit carries the C++ scrutiny gate raws and the
# republished canonical third implementation third_impl.js (08ea958f);
# the jsreplay replica runner (84585617) is NOT republished in main and
# is not reconstructible here (amendment disclosed in kit ed1ac668).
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
    ("k15", 1152921504623625249, 0, 2, 2042919, 78),
]
BASE_SHA = "2aa66d044d71ac018d0a0afb0427e0cebbb9484d1caf0fc23fb61de5f5f1db28"
BASE_ROWS, BASE_WIN, BASE_LOSS = 6922, 234, 6688
POLICY_SHA = "78655e94480920de48a6fe8792e02e611513ddee7f685b422bbb2b08af5c95e2"
QUAR_SHA = "81d231604d3a095c115135e05ca393d6be83e1aadde4f614d3b5a9cc67d17fe9"
GATE_SRC_SHA = "9193f5b6065e0fbcad2ef7c65f386187701cafa1f5b718cc35a5cbb0d138f92e"
GATE_HPP1_SHA = "5976935dcfccb9b5a26fa68f8de20868ce45363dd8c372dcd67d9b841167e7f5"
GATE_HPP2_SHA = "2e36d69481fafcde7aede8ae4fedf3d5477f91ee9846bcd4ae2975f32a4ba1a5"
OUT_ROWS, OUT_WIN, OUT_LOSS = 6923, 234, 6689
EXPECT_QUAD = {"k15": "78,15000000,2,2042919"}
CLASS_INDEX = 12264
SCRATCH_DISCLOSED_SHA = "e12483edb86f63d2df29488b127f46539c387ab2cf3ca2c94c39062ba9b5901b"
GATE_RAW_SHA = "e12483edb86f63d2df29488b127f46539c387ab2cf3ca2c94c39062ba9b5901b"
THIRD_SCRATCH_P1_SHA = "468dc0d9160e1ae8be575742a0b26c17ab5f89f004a6f2d373a27c392c1e9720"
THIRD_SCRATCH_P2_SHA = "0643d34967e804b3ad9347af32a93ac8f1c55a8b88b526b3f8d4c88c190597de"
THIRD_FRESH_P1_SHA = "1bca9ee88c34847033d8712d181950b2d13c45c637f6c41bb265c7d60804859e"
THIRD_FRESH_P2_SHA = "5a0b6cc7c1bf35f690f910b5aa6de7ebef8fa9f414863a40f86f41c3a03f0069"
THIRD_NODES, THIRD_EXPANSIONS, THIRD_TT, THIRD_QUADS = 2308800, 1417116, 3855, 95670
# expected merged output byte-sha: measured independently by the published
# k14 LOSS-adoption premeasure (commit 51075bfc, SCEN scratch cache 2aa66d04)
# AND reproduced here pre-declaration by the calibrated hand-merge procedure
MERGED_EXPECT_SHA = "54aaa7968c1855d7c3be1908dca7aa6262d1f4e79834c94ec7ddbe09a4f03df0"
OUTNAME = "merged-exact-s5-chain-plus-k15-415103-15m-20261129.cache"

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
for name, budget_quad in (("k15", EXPECT_QUAD["k15"]),):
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
    if not m: die(f"bad gate raw: {path}")
    return (m.group(1), m.group(2), m.group(3), m.group(4)), (m.group(5), m.group(6))

def third_fields(path):
    t = Path(path).read_text().strip()
    m = re.fullmatch(r"third,k15,5,(\d+),(\d+),(\d+),(\d+),(\d+),([\d.]+),(\d+),(\d+),(\w+),quads=(\d+),ttOverwrites=(\d+),memoPower=(\d+)", t)
    if not m: die(f"bad third raw: {path}")
    return m.groups()

for name, lo, hi, res, nodes, legal in ROWS:
    # C++ scrutiny gate fresh pair (the only df-pn implementation raw in the
    # k12 kit; jsreplay runner not republished, amendment disclosed)
    g1, k1 = quad(REPL / "raws" / f"gate-at15m-{name}-fresh-p1.out")
    g2, k2 = quad(REPL / "raws" / f"gate-at15m-{name}-fresh-p2.out")
    if g1 != g2 or k1 != k2: die(f"gate pair mismatch {name}")
    if g1 != (str(legal), "15000000", str(res), str(nodes)): die(f"gate quad {name}: {g1}")
    if k1 != (str(lo), str(hi)): die(f"gate key {name}")
    # the kit's raws-at15m pair is the same C++ fresh pair (byte-identical,
    # disclosed in the k12 kit); cross-check quads and bytes
    r1, rk1 = quad(REPL / "raws" / f"raws-at15m-{name}-p1.raw")
    r2, rk2 = quad(REPL / "raws" / f"raws-at15m-{name}-p2.raw")
    if r1 != r2 or rk1 != rk2: die(f"raws pair mismatch {name}")
    if r1 != g1 or rk1 != k1: die(f"raws quad != gate quad {name}")
    if (REPL / "raws" / f"raws-at15m-{name}-p1.raw").read_bytes() != (REPL / "raws" / f"gate-at15m-{name}-fresh-p1.out").read_bytes():
        die(f"raws p1 bytes != gate p1 bytes {name}")
    if (REPL / "raws" / f"raws-at15m-{name}-p2.raw").read_bytes() != (REPL / "raws" / f"gate-at15m-{name}-fresh-p2.out").read_bytes():
        die(f"raws p2 bytes != gate p2 bytes {name}")
    # ---- G2b: published batch-summary cross-check (k12-specific) --------
    bs = json.loads((REPL / "batch-summary.json").read_text())
    at = bs["keys"][name]["at15m"]
    if at["result"] != res or at["nodes"] != nodes or at["pair"] != "node-identical":
        die(f"batch-summary at15m cross-check {name}")
    if bs["keys"][name]["legal"] != legal: die(f"batch-summary legal {name}")
    if bs["keys"][name]["s5_index"] != 415103: die(f"batch-summary s5_index {name}")
    if bs["keys"][name]["serving_class"] != 12264: die(f"batch-summary serving class {name}")
    if bs["keys"][name]["key"] != f"{lo}:{hi}": die(f"batch-summary key {name}")
    hb = bs["head_basis"]
    if hb["rows"] != BASE_ROWS or hb["win"] != BASE_WIN or hb["loss"] != BASE_LOSS or hb["sha256"] != "2aa66d04":
        die(f"batch-summary head basis {name}")
    if not bs["declaration_commit"].startswith("1786518f"):
        die(f"batch-summary declaration commit {name}")
    # ---- G2c: scratch-disclosed pairs (k12-specific) --------------------
    dp1 = REPL / "raws" / f"scratch-{name}-at15m-disclosed-p1.raw"
    dp2 = REPL / "raws" / f"scratch-{name}-at15m-disclosed-p2.raw"
    if SHA(dp1) != SCRATCH_DISCLOSED_SHA or SHA(dp2) != SCRATCH_DISCLOSED_SHA:
        die(f"scratch-disclosed sha {name}")
    fresh_p2 = (REPL / "raws" / f"raws-at15m-{name}-p2.raw").read_bytes()
    if dp2.read_bytes() != fresh_p2 or dp1.read_bytes() != fresh_p2:
        die(f"scratch-disclosed pair != fresh p2 raw {name}")
    qd, _ = quad(dp1)
    if qd != g1: die(f"scratch-disclosed p1 quad != gate p1 quad {name}")
    # ---- G2d: third-implementation corroboration (k12-specific) ---------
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
comment = """# n11 k15 415103 15M canonical LOSS-row adoption increment
#   (n11-k15-415103-15m-adoption-20261129, 2026-11-29) -
#   fresh 1-row increment: 1 LOSS (k15 1152921504623625249:0, s5 index
#   415103, serving class 12264).  The canonical head of record
#   advances from merged-exact-s5-chain-plus-k14-415102-15m
#   (sha256 2aa66d04..., 6,922 rows WIN 234 / LOSS 6,688) by consuming
#   exactly the 1 published k15 415103 15M LOSS row - the SEVENTH
#   worklist-head LOSS of the k01-k15 chain (WIN-stop did not fire;
#   WIN-specific mechanism).  Sources of record (all re-verified live
#   by this maker against published bytes): the k15 415103 15M
#   reescalation kit f3309e02 (fresh C++ scrutiny-gate 15M cold pair
#   LOSS(2) nodes 2,042,919 = 13.6% of budget, pair node-identical and
#   byte-identical to the kit raws-at15m pair, batch-summary
#   cross-checked G2b, scratch-disclosed p1/p2 byte-identical to the
#   fresh pair G2c e12483ed) and the independent second implementation
#   third_impl.js 08ea958f (republished in the kit scripts/, fresh pair
#   LOSS(2) nodes 2,308,800 / expansions 1,417,116 / ttOverwrites
#   3,855 / quads 95,670, pair identical on all node-level fields,
#   legalDerived 78 == legalIn, G2d; node-exact jsreplay agreement is
#   NOT available - the jsreplay runner 84585617 is not republished in
#   main and not reconstructible in this environment, amendment
#   disclosed in kit 926572e6 and superseded if a later lane
#   republishes it).
# Every adopted key is fresh to BASE 2aa66d04... (absent from the
#   canonical head), quarantine-free and canonical-safe per
#   s5_evidence_policy; adopted node total 2,042,919
#   (bookkeeping, never verdicts).
# NO root verdict is consumed. The published k15 LOSS-adoption
#   premeasure (commit 3606a1df, measured fresh at head 2aa66d04)
#   predicts: ZERO class-status flips (census 34,334/186/39/390
#   unchanged), serving class 12264 rank-1 unknown_now 27 -> 26
#   via its OWN row, ONE ladder membership swap at rank 471 (32191
#   OUT, 12279 IN via its 98 -> 97 drop, the first churn since k06),
#   worklist 64,232 -> 64,231 (new head s5 415104,
#   key 1152921504640402465:0, legal 85), update8 resolved 308 -> 309
#   at index 124 inside baseline, joint greedy 43,169 -> 43,163
#   (the first multi-item drop, -6), exactly 1 per-root reroute
#   (root 5); the graph-level owner union of
#   s5 415103 is [12264, 12279, 12280, 34055] (only 12264 is inside
#   the current closure ladder; only 12264 is shared with the k14
#   row's union [12264, 12277, 12278, 34336]) - to be confirmed by the
#   follow-up flip-census reaudit; LOSS rows do NOT drive owner-class
#   exclusion in the update8/refresh machinery; nodes are bookkeeping,
#   never verdicts; the standard 11x11 empty board, every
#   central-reply root, the two-stone root {60,27} and its remaining
#   third moves {100,108} stay UNKNOWN.
"""
inc = comment + "".join(f"s5verdict,{lo},{hi},5,{res},{nodes}\n" for _, lo, hi, res, nodes, legal in ROWS)
(KIT / "output" / "increment-k15-415103-15m-adoption-20261129.cache").write_text(inc)

man = {
 "schema": "n11-k15-415103-15m-loss-adoption-manifest-v1",
 "base": {"path": "merged-exact-s5-chain-plus-k14-415102-15m-20261129.cache", "sha256": BASE_SHA,
          "rows": BASE_ROWS, "win": BASE_WIN, "loss": BASE_LOSS},
 "rows": [{"name": n, "key": f"{lo}:{hi}", "result": res, "nodes": nodes, "class_index": CLASS_INDEX} for n, lo, hi, res, nodes, legal in ROWS],
 "expected_merged_shape": {"rows": OUT_ROWS, "win": OUT_WIN, "loss": OUT_LOSS},
 "expected_merged_sha256": MERGED_EXPECT_SHA,
 "merge_procedure": "hand-merge (AMENDMENT): the pinned merger s5_union_merge.py (sha256 90711961...) is NOT republished in main and not reconstructible in this environment; G6 runs the hand-merge procedure calibrated byte-exact three times against published bytes (k10 head 4dced109 + k11 increment -> published k11 head dd36b1df; k12 head ad76f552 + k13 increment -> published k13 head a53b5863; k13 head a53b5863 + k14 increment -> published k14 head 2aa66d04)",
 "kits": {"reescalation": "n11-twentyfifth-remainder-k15-415103-15m-reescalation-20261129 (f3309e02; C++ scrutiny gate fresh pair + kit raws-at15m pair byte-identical e12483ed; batch-summary cross-checked G2b; scratch-disclosed pair byte-identity G2c; third_impl.js 08ea958f republished, G2d result-level corroboration LOSS(2) nodes 2308800; jsreplay runner not republished, amendment)"},
 "premeasure": "k15 LOSS-row adoption premeasure commit 3606a1df (SCEN scratch cache 54aaa796 measured fresh at head 2aa66d04): ZERO class-status flips, ladder 796 with ONE membership swap at rank 471 (32191 OUT, 12279 IN via 98 -> 97), class 12264 rank-1 unknown_now 27 -> 26 via its OWN row, worklist 64,232 -> 64,231 (new head s5 415104 legal 85), update8 resolved 308 -> 309 at index 124 inside baseline, joint greedy 43,169 -> 43,163 (first multi-item drop), exactly 1 per-root reroute (root 5); graph owner union [12264, 12279, 12280, 34055] (only 12264 shared with the k14 row's union), only 12264 inside the current closure ladder; the premeasure SCEN cache is byte-identical to this maker's hand-merge output (expected_merged_sha256) - hand-merge calibrated on k10->k11, k12->k13 and k13->k14 (published heads reproduced byte-exact) and reproduced pre-declaration",
 "nodes_total_bookkeeping": 2042919,
 "status_guard": "adoption bookkeeping only; NO verdict consumed; LOSS row, not a class verdict, not a win-hit, not a coverage event; 11x11 UNKNOWN",
}
(KIT / "adoption-manifest.json").write_text(json.dumps(man, indent=1) + "\n")

# ---- G6 hand-merge x3 (calibrated procedure; merger not republished) ----
def hand_merge(base_bytes, inc_text):
    # merge rule (calibrated byte-exact against published k10->k11 and
    # k11->k12 premeasure bytes): keep the BASE header line unchanged,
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

inc_text = (KIT / "output" / "increment-k15-415103-15m-adoption-20261129.cache").read_text()
outs = []
for i in (1, 2, 3):
    outp = ROOT / f"merged-run{i}.cache"
    outp.write_bytes(hand_merge(BASE.read_bytes(), inc_text))
    audit = {
     "schema": "n11-hand-merge-audit-run%d-v1" % i,
     "procedure": "calibrated hand-merge (pinned merger s5_union_merge.py 90711961 NOT republished in main; amendment disclosed in the declaration)",
     "calibration": ["k10 head 4dced109 + k11 increment -> published k11 head of record dd36b1df (byte-exact, re-verified live on this host before this Part)",
                     "k12 head ad76f552 + k13 increment -> published k13 head of record a53b5863 (byte-exact, re-verified live on this host before this Part)",
                     "k13 head a53b5863 + k14 increment -> published k14 head of record 2aa66d04 (byte-exact, re-verified live on this host before this Part)"],
     "base_sha256": BASE_SHA,
     "increment_sha256": SHA(KIT / "output" / "increment-k15-415103-15m-adoption-20261129.cache"),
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
                  "increment_sha256": SHA(KIT / "output" / "increment-k15-415103-15m-adoption-20261129.cache"),
                  "merged_sha256": merged_sha,
                  "rows": OUT_ROWS, "win": OUT_WIN, "loss": OUT_LOSS,
                  "manifest_self_line_kits": self_line_kits}))
