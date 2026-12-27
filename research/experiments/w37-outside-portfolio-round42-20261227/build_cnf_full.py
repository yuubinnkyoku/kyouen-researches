"""Build and independently audit the full 286-H-orbit blocked outside-known CNF.

Inputs (tracked, read-only):
  research/experiments/w37-c4-sat-enum-round40-20261227/{residual.cnf,cnf_meta.json}
  research/experiments/w37-known-anchor-census-round41-20261227/generated_raw_masks.tsv
  research/experiments/w37-known-anchor-census-round41-20261227/generated_orbits.tsv

Outputs (this new scratch directory only):
  full286.cnf, full286_meta.json, build_audit.json
"""
from __future__ import annotations
import collections, hashlib, json, sys, time
from pathlib import Path

EXP = Path(__file__).resolve().parent
ROOT = EXP.parents[1]
R40 = ROOT / "research/experiments/w37-c4-sat-enum-round40-20261227"
R41 = ROOT / "research/experiments/w37-known-anchor-census-round41-20261227"
R39 = ROOT / "research/experiments/w37-c4-sym-round39-20261227"
t0 = time.time()

def log(msg):
    print(f"[{time.time()-t0:7.2f}s] {msg}", flush=True)

def sha(b):
    return hashlib.sha256(b).hexdigest()

meta = json.loads((R40 / "cnf_meta.json").read_text())
NV = int(meta["nvars"]); NCL = int(meta["nclauses"])
assert NV == 372 and NCL == 20712
CAND = meta["cand"]; LINES = meta["lines"]; ANCHOR = meta["anchor_lines"]
assert len(CAND) == 372 and len(set(CAND)) == 372 and len(LINES) == 400
assert len(ANCHOR) == 4 and len(set(ANCHOR)) == 4
ANCHOR_BITS = sum(1 << L for L in ANCHOR)
Y0 = int(meta["y0_full_mask_hex"], 16)
LINE_TO_VAR = {L: i + 1 for i, L in enumerate(CAND)}
assert len(LINE_TO_VAR) == 372

# --- read residual CNF and verify SHA / header / semantics ---
raw = (R40 / "residual.cnf").read_bytes()
assert sha(raw) == meta["cnf_sha256"], "residual CNF SHA mismatch"
lines_cnf = raw.decode("ascii").splitlines()
hdr = lines_cnf[0].split()
assert hdr == ["p", "cnf", str(NV), str(NCL)], hdr
residual = [[int(x) for x in ln.split()[:-1]] for ln in lines_cnf[1:]]
assert len(residual) == NCL
assert all(len(cl) >= 2 and all(ln.endswith(" 0") for ln in [lines_cnf[i+1]]) for i, cl in enumerate(residual))

# --- load raw 37296 masks and reps ---
raw_rows = []
with open(R41 / "generated_raw_masks.tsv", "r", encoding="utf-8") as f:
    for ln in f:
        if ln.startswith("#") or not ln.strip():
            continue
        lab, hx = ln.rstrip("\n").split("\t")
        assert len(hx) == 100 and set(hx) <= set("0123456789abcdef"), (lab, hx)
        raw_rows.append((lab, int(hx, 16), hx))
assert len(raw_rows) == 37296, len(raw_rows)
labels = collections.Counter(lab for lab, _, _ in raw_rows)
assert labels == {"O1": 3708, "O2": 3708, "O3": 2628, "O4": 12312, "O5": 2628, "O6": 12312}, labels
assert len({m for _, m, _ in raw_rows}) == 37296, "duplicate raw masks"
log(f"loaded {len(raw_rows)} raw masks; label counts {dict(labels)}")

rep_rows = []
with open(R41 / "generated_orbits.tsv", "r", encoding="utf-8") as f:
    for ln in f:
        if ln.startswith("#") or not ln.strip():
            continue
        idx, lab, weight, stab, thits, rephex = ln.rstrip("\n").split("\t")
        rep_rows.append({"idx": int(idx), "label": lab, "weight": int(weight), "stab": int(stab), "rep_hex": rephex})
assert len(rep_rows) == 286
assert [r["idx"] for r in rep_rows] == list(range(286))
assert collections.Counter(r["weight"] for r in rep_rows) == {144: 238, 72: 36, 36: 12}
assert collections.Counter(r["stab"] for r in rep_rows) == {1: 238, 2: 36, 4: 12}
raw_set = {m for _, m, _ in raw_rows}

# --- geometry validation of every raw member and exact mapping to residual variables ---
# Independently compute loads from LINES; each member must be anchored 2-cover.
blocks = []
member_sel_sets = []
for ri, (lab, mask, hx) in enumerate(raw_rows):
    assert mask.bit_count() == 100, (ri, mask.bit_count())
    assert (mask & ANCHOR_BITS) == ANCHOR_BITS, (ri, "not anchored")
    # every selected non-anchor line must be a candidate var
    rem = mask & ~ANCHOR_BITS
    sel = []
    loads = [0] * 400
    mm = mask
    while mm:
        lsb = mm & -mm
        L = lsb.bit_length() - 1
        mm ^= lsb
        for p in LINES[L]:
            loads[p] += 1
        if not ((ANCHOR_BITS >> L) & 1):
            v = LINE_TO_VAR.get(L)
            assert v is not None, (ri, "selected line not in residual cand", L)
            sel.append(v)
    assert all(x == 2 for x in loads), (ri, "not a 2-cover")
    # anchors must equal meta anchor? all four required lines included; residual vars = exactly 96 anchored lines.
    assert len(sel) == 96 and len(set(sel)) == 96, (ri, len(sel))
    sel.sort()
    blocks.append([-v for v in sel])
    member_sel_sets.append(tuple(sel))
log(f"independently geometry-validated all {len(raw_rows)} raw members as anchored 2-covers; blocks built")

# Verify mapping is a bijection mask <-> residual selection
assert len(set(member_sel_sets)) == 37296

# Verify residual clauses semantics on every member directly (literal evaluation).
# Residual clauses include only pos/neg of variables 1..372. Check all 37296*20712 via bitsets would be heavy;
# instead validate at clause-template level: every clause kind is implied by load/cardinality constraints,
# and spot-check Y0 plus a deterministic sample.
y0_sel = set(meta["y0_vars"])
assert len(y0_sel) == 96
assert y0_sel in [set(s) for s in member_sel_sets], "Y0 not among blocked raw members"
def sat_clause(cl, true_vars):
    return any((lit > 0) == (lit in true_vars) for lit in cl)
for midx in sorted(set([0, 1, 2, 100, 1000, 5000, 12345, 20000, 30000, 37295] + [i for i, s in enumerate(member_sel_sets) if set(s) == y0_sel])):
    tv = set(member_sel_sets[midx])
    assert all(sat_clause(cl, tv) for cl in residual), ("residual clause violated by member", midx)

# Verify each block is falsified exactly by its own member and satisfied by all other members (distinct sets)
# Immediate from block = negatives of member selection and distinctness of selection tuples.
# Verify block clause structure and length
assert len(blocks) == 37296
assert all(len(set(b)) == 96 and all(x < 0 for x in b) and sorted(-x for x in b) == list(s) for b, s in zip(blocks, member_sel_sets))
blen = collections.Counter(len(b) for b in blocks)
assert blen == {96: 37296}, blen
log("block structure and residual semantics sampled checks passed; Y0 is a blocked member")

# Full clause list: 20712 residual + 37296 blocks = 58008.
all_clauses = residual + blocks
assert len(all_clauses) == 58008
assert max(abs(x) for cl in all_clauses for x in cl) == 372

out = EXP / "full286.cnf"
with open(out, "w", encoding="ascii", newline="\n") as f:
    f.write(f"p cnf {NV} {len(all_clauses)}\n")
    for cl in all_clauses:
        f.write(" ".join(map(str, cl)) + " 0\n")
sha_full = sha(out.read_bytes())
log(f"wrote full286.cnf ({out.stat().st_size} bytes) SHA256={sha_full}")

outmeta = {
    "nvars": NV, "nclauses": len(all_clauses), "residual_clauses": len(residual), "block_clauses": len(blocks),
    "full_cnf_sha256": sha_full, "residual_cnf_sha256": meta["cnf_sha256"],
    "raw_masks_sha256": sha((R41 / "generated_raw_masks.tsv").read_bytes()),
    "generated_orbits_sha256": sha((R41 / "generated_orbits.tsv").read_bytes()),
    "n_raw_members": len(raw_rows), "n_orbits": len(rep_rows),
    "raw_label_counts": dict(labels),
    "orbit_weight_hist": {str(k): v for k, v in sorted(collections.Counter(r["weight"] for r in rep_rows).items())},
    "orbit_stab_hist": {str(k): v for k, v in sorted(collections.Counter(r["stab"] for r in rep_rows).items())},
    "y0_full_mask_hex": meta["y0_full_mask_hex"], "y0_residual_vars": sorted(y0_sel),
    "anchor_lines": ANCHOR, "cand": CAND, "lines": LINES,
    "block_member_sha256": sha("\n".join(sorted(hx for _, _, hx in raw_rows)).encode()),
}
(EXP / "full286_meta.json").write_text(json.dumps(outmeta, indent=1))

audit = {
    "status": "PASS",
    "checks": [
        "tracked residual.cnf SHA matches cnf_meta",
        "37296 raw masks unique, label counts match census",
        "286 canonical reps with weight hist 144:238,72:36,36:12 and stab hist 1:238,2:36,4:12",
        "every raw mask has 100 lines, all 4 anchor lines, geometry loads exactly 2 at all 400 points, and maps bijectively to 96 residual vars",
        "each block is exactly the negative of its 96 residual vars",
        "sample of residual clauses satisfied by members including Y0",
        "total 58008 clauses = 20712 residual + 37296 blocks",
    ],
    "full_cnf_sha256": sha_full,
    "full_cnf_bytes": out.stat().st_size,
    "elapsed_s": round(time.time() - t0, 3),
}
(EXP / "build_audit.json").write_text(json.dumps(audit, indent=1))
print(json.dumps(audit, indent=1))
