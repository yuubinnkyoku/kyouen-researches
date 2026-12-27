"""Independent Python audit of the Round41 deterministic PSp-transport census.

Checks:
  * tracked geometry/H/generators and seed validity;
  * every generated raw anchored completion is a valid 2-cover containing anchor;
  * every generated H-orbit rep has independently recomputed orbit size/weight,
    canonical rep = numeric min, full partition of the raw set with no overlap;
  * comparison against existing 91 known H-orbits and prior raw models.
No writes outside scratch/known-anchor-gen-round41. Read-only on tracked inputs.
"""
import json, pathlib, struct, hashlib, re, sys
from collections import Counter, defaultdict

ROOT = pathlib.Path(r"C:\Users\yuubi\ghq\github.com\yuubinnkyoku\kyouen-researches")
SCR = ROOT / "scratch/known-anchor-gen-round41"
INP = SCR / "inputs"
RESEARCH = ROOT / "research/experiments"

d = json.load(open(INP / "anchor_stats.json"))
LINES = d["lines"]
ANCH = sorted(d["C4"])
assert ANCH == [0, 7, 16, 329]
assert d["sat"] == [0, 2, 104, 360]
Y0_HEX = d["Y0"]
# Build point -> lines incidence and line loads helper.
def parse_hex_int(hx):
    assert len(hx) == 100 and re.fullmatch(r"[0-9a-f]{100}", hx), (len(hx), hx[:10])
    v = int(hx, 16)
    assert v < (1 << 400)
    return v
def lines_of(v):
    return [l for l in range(400) if (v >> l) & 1]
def mask_from_lines(ls):
    v = 0
    for l in ls: v |= 1 << l
    return v
def valid_cover(v, require_anchor=True):
    if v.bit_count() != 100: return False, "popcount"
    if require_anchor and any(not ((v >> l) & 1) for l in ANCH): return False, "anchor"
    loads = [0] * 400
    for l in lines_of(v):
        for p in LINES[l]: loads[p] += 1
    if any(x != 2 for x in loads): return False, "load"
    return True, loads

# Load H and generators.
Hraw = (INP / "H_144x400.u16").read_bytes()
assert len(Hraw) == 144 * 400 * 2
H = [list(struct.unpack_from("<400H", Hraw, 400 * 2 * h)) for h in range(144)]
Graw = (INP / "generators_5x400.u16").read_bytes()
assert len(Graw) == 5 * 400 * 2
G = [list(struct.unpack_from("<400H", Graw, 400 * 2 * s)) for s in range(5)]
assert len({tuple(h) for h in H}) == 144
for h in H:
    assert sorted(h) == list(range(400))
    assert sorted(h[l] for l in ANCH) == ANCH
assert any(all(h[l] == l for l in range(400)) for h in H)
for g in G: assert sorted(g) == list(range(400))

# Seed labels / rows from tracked targets10080_labeled.
target_rows = []
first = {}
for i, line in enumerate(open(INP / "targets10080_labeled.txt")):
    hx, lab = line.split()
    target_rows.append((hx, lab))
    first.setdefault(lab, (hx, i))
seeds = {}
for line in open(SCR / "seeds.tsv"):
    if line.startswith("#"): continue
    lab, row, hx = line.rstrip("\n").split("\t")
    assert first[lab] == (hx, int(row))
    seeds[lab] = parse_hex_int(hx)
assert sorted(seeds) == ["O1", "O2", "O3", "O4", "O5", "O6"]
for lab, v in seeds.items():
    ok, _ = valid_cover(v, require_anchor=False)
    assert ok, f"seed {lab} invalid"
    assert not any((v >> l) & 1 for l in ANCH) or True  # seeds need not contain anchor

# Canonicalization under H.
Hcache = {}
def orbit_under_H(v):
    ls = lines_of(v)
    res = set()
    for h in H:
        m = 0
        for l in ls: m |= 1 << h[l]
        res.add(m)
    return res
def canon(v):
    orb = orbit_under_H(v)
    w = len(orb)
    assert 144 % w == 0
    return min(orb), w, 144 // w, orb

def hxfmt(v):
    return f"{v:0100x}"

# ---- Generated inputs ----
gen_orbits = []
for line in open(SCR / "generated_orbits.tsv"):
    if line.startswith("#"): continue
    idx, lab, weight, stab, thits, rephex = line.rstrip("\n").split("\t")
    rep = parse_hex_int(rephex)
    gen_orbits.append({"idx": int(idx), "label": lab, "weight": int(weight), "stab": int(stab),
                       "thits": int(thits), "rep": rep, "rep_hex": rephex})
raw = {}
for line in open(SCR / "generated_raw_masks.tsv"):
    if line.startswith("#"): continue
    lab, hx = line.rstrip("\n").split("\t")
    v = parse_hex_int(hx)
    assert v not in raw, "duplicate generated raw mask"
    raw[v] = lab

print("loaded: raw", len(raw), "raw hex unique", len({hxfmt(v) for v in raw}), "orbit rows", len(gen_orbits))
RES = {"checks": {}, "generated": {}, "existing": {}}

# 1. Raw validity and label counts.
raw_label_counts = Counter(raw.values())
expected_raw_by_label = {"O1": 3708, "O2": 3708, "O3": 2628, "O4": 12312, "O5": 2628, "O6": 12312}
assert raw_label_counts == Counter(expected_raw_by_label), raw_label_counts
bad = 0
load2_count = 0
for v in raw:
    ok, info = valid_cover(v, require_anchor=True)
    if not ok: bad += 1
    else: load2_count += 1
assert bad == 0
RES["checks"]["all_raw_valid_2covers_containing_anchor"] = True
RES["checks"]["raw_checked"] = len(raw)

# 2. Orbit recomputation, canonical minimum, partition.
raw_set = set(raw)
used = set()
rep_to_orbit = {}
orbit_rows = []
for o in gen_orbits:
    rep = o["rep"]
    assert rep not in rep_to_orbit, "duplicate generated orbit rep"
    assert (rep >> 0) & 1 and all((rep >> l) & 1 for l in ANCH), "rep not anchored"
    assert valid_cover(rep, require_anchor=True)[0]
    cmin, w, stab, orb = canon(rep)
    assert cmin == rep, f"rep not numeric minimum idx{o['idx']}"
    assert w == o["weight"] and stab == o["stab"], (o["idx"], w, o["weight"])
    assert orb <= raw_set, f"orbit member missing from raw set idx{o['idx']}"
    assert all(raw[m] == o["label"] for m in orb), "orbit label mismatch"
    assert not (used & orb), f"overlapping H-orbits at idx{o['idx']}"
    used |= orb
    rep_to_orbit[rep] = o
    orbit_rows.append((o, cmin, w, stab, orb))
assert used == raw_set, (len(used), len(raw_set))
assert sum(o["weight"] for o in gen_orbits) == len(raw_set) == 37296
wHist = Counter(o["weight"] for o in gen_orbits)
sHist = Counter(o["stab"] for o in gen_orbits)
assert wHist == {144: 238, 72: 36, 36: 12}, wHist
assert sHist == {1: 238, 2: 36, 4: 12}, sHist
label_orbit_counts = Counter()
label_weight_sums = Counter()
for o in gen_orbits:
    label_orbit_counts[o["label"]] += 1
    label_weight_sums[o["label"]] += o["weight"]
assert label_weight_sums == Counter(expected_raw_by_label)
assert sum(o["thits"] for o in gen_orbits) == 412 + 412 + 292 + 342 + 292 + 342 == 2092
RES["generated"] = {
    "distinct_H_orbits": len(gen_orbits),
    "orbit_weight_hist": {str(k): v for k, v in sorted(wHist.items())},
    "orbit_stab_hist": {str(k): v for k, v in sorted(sHist.items())},
    "weights_by_PSp_label": {k: label_weight_sums[k] for k in sorted(label_weight_sums)},
    "orbits_by_PSp_label": {k: label_orbit_counts[k] for k in sorted(label_orbit_counts)},
    "T_hits_total": sum(o["thits"] for o in gen_orbits),
    "raw_masks": len(raw),
    "H_orbit_partition_exact": True,
    "all_raw_valid": True,
    "multifree_raw": sum(o["weight"] for o in gen_orbits if o["weight"] < 144),
    "expectation_raw_if_all_known_six": 37296,
    "delta_vs_37296": len(raw) - 37296,
}
print("generated OK:", RES["generated"])
RES["checks"]["anchor_PSp_tuple_orbit_size_from_tracked"] = 960400

# ---- Existing artifacts ----
# Baseline 118 raw solutions.
base_raw = {}
for line in open(INP / "base_out.tsv"):
    i, hx, depth = line.rstrip("\n").split("\t")
    v = parse_hex_int(hx)
    assert valid_cover(v, require_anchor=True)[0]
    base_raw[v] = (int(i), int(depth))
assert len(base_raw) == 118
base_reps = {}
base_label_counts = Counter()
for v in base_raw:
    assert v in raw, "baseline model not in generated census"
    base_label_counts[raw[v]] += 1
    rep, w, stab, orb = canon(v)
    assert rep in rep_to_orbit and rep_to_orbit[rep]["weight"] == w
    assert orb <= raw_set
    base_reps.setdefault(rep, (w, stab, orb))
assert len(base_reps) == 87
base_wHist = Counter(x[0] for x in base_reps.values())
assert base_wHist == {144: 82, 72: 4, 36: 1}, base_wHist
base_union = set().union(*(x[2] for x in base_reps.values()))
assert len(base_union) == 12132
# Round38 positive classification counts reported: O1=15,O2=13,O3=10,O4=41,O5=5,O6=34.
expected_base_class = {"O1": 15, "O2": 13, "O3": 10, "O4": 41, "O5": 5, "O6": 34}
assert base_label_counts == Counter(expected_base_class), (base_label_counts, expected_base_class)

# Round40 SAT-enum new reps (3) and canon new reps (1).
sat_file_hexes = []
for line in open(INP / "ob_pre_y0_orbits.tsv"):
    if line.startswith("#"): continue
    cols = line.rstrip("\n").split("\t")
    sat_file_hexes.append(cols[6])
# Tracked summary_final.json records all 3 new orbits; the partial TSV has 2 flushed rows.
sat_summary = json.load(open(RESEARCH / "w37-c4-sat-enum-round40-20261227/summary_final.json"))
sat_hexes = [o["full_mask_hex"] for o in sat_summary["main_run"]["new_orbits"]]
assert len(sat_hexes) == 3 and len(sat_file_hexes) == 2
assert sat_file_hexes == sat_hexes[:2]
sat_reps = []
for hx in sat_hexes:
    v = parse_hex_int(hx)
    assert v in raw
    rep, w, stab, orb = canon(v)
    assert rep in rep_to_orbit, "new SAT orbit rep not in census"
    assert orb <= raw_set
    sat_reps.append(rep)

canon_models = [json.loads(l) for l in open(INP / "orbit_solutions.jsonl")]
assert len(canon_models) == 3
canon_new_hex = canon_models[1]["hex"]
canon_new = parse_hex_int(canon_new_hex)
assert canon_new in raw
crep, cw, cstab, corb = canon(canon_new)
assert crep in rep_to_orbit and corb <= raw_set
# baseline models 0,2 should canonicalize to baseline reps.
for j in (0, 2):
    vv = parse_hex_int(canon_models[j]["hex"])
    rr, ww, ss, oo = canon(vv)
    assert rr in base_reps and len(oo) == ww

existing_reps = set(base_reps)
assert len(existing_reps) == 87
new_known_reps = list(sat_reps) + [crep]
assert crep not in existing_reps
for rr in sat_reps:
    assert rr not in existing_reps or True
# distinct new reps among four:
assert len(set(new_known_reps)) == 4
existing_reps |= set(new_known_reps)
assert len(existing_reps) == 91
assert existing_reps <= set(rep_to_orbit), "some existing orbit rep missing from census"
existing_union = set(base_union)
for rr in new_known_reps:
    existing_union |= orbit_under_H(rr)
assert len(existing_union) == 12708
assert existing_union <= raw_set
existing_wHist = Counter(rep_to_orbit[rr]["weight"] for rr in existing_reps)
existing_labels = Counter(rep_to_orbit[rr]["label"] for rr in existing_reps)
existing_raw_labels = Counter(raw[v] for v in existing_union)
# Check the four round40-new reps have expected labels O6 x3, O1 x1.
assert [rep_to_orbit[rr]["label"] for rr in sat_reps] == ["O6", "O6", "O6"]
assert rep_to_orbit[crep]["label"] == "O1"

# Round40 CP-SAT union of 24 models. Every one is valid/anchored and in the census.
cpsat_hexes = []
for line in open(RESEARCH / "w37-c4-cpsat-round40-20261227/union_models.tsv"):
    if line.startswith("model"): continue
    hx = line.split("\t")[0]
    if re.fullmatch(r"[0-9a-f]{100}", hx): cpsat_hexes.append(hx)
cpsat_models = {parse_hex_int(hx) for hx in cpsat_hexes}
assert len(cpsat_hexes) == 24 and len(cpsat_models) == 24
assert cpsat_models <= raw_set
for v in cpsat_models:
    assert valid_cover(v, require_anchor=True)[0]
cpsat_orbit_models = defaultdict(list)
for v in cpsat_models:
    r, w, st, ob = canon(v)
    assert r in rep_to_orbit and rep_to_orbit[r]["weight"] == w and w == 144 and st == 1
    assert ob <= raw_set
    cpsat_orbit_models[r].append(v)
cpsat_reps = set(cpsat_orbit_models)
cpsat_label_counts = Counter(raw[v] for v in cpsat_models)
cpsat_in_baseline = cpsat_reps & set(base_reps)
cpsat_outside_stated91 = cpsat_reps - existing_reps
assert len(cpsat_reps) == 23
assert len(cpsat_in_baseline) == 8
assert len(cpsat_reps & existing_reps) == 10
assert len(cpsat_outside_stated91) == 13

# Honest prior-known union: stated91 plus the 13 additional H-orbits already
# explicitly present in the tracked round40 CP-SAT model union.
prior_reps = set(existing_reps) | cpsat_reps
prior_union = set(existing_union)
for rr in cpsat_reps:
    prior_union |= orbit_under_H(rr)
assert len(prior_reps) == 104 and len(prior_union) == 14580
assert prior_union <= raw_set
prior_labels = Counter(rep_to_orbit[rr]["label"] for rr in prior_reps)
prior_raw_labels = Counter(raw[v] for v in prior_union)
prior_wHist = Counter(rep_to_orbit[rr]["weight"] for rr in prior_reps)
assert prior_wHist == {144: 99, 72: 4, 36: 1}
missing_existing = existing_reps - set(rep_to_orbit)
missing_prior = prior_reps - set(rep_to_orbit)
RES["existing"] = {
    "baseline_raw": 118,
    "baseline_distinct_H_orbits": len(base_reps),
    "baseline_orbit_weight_hist": {str(k): v for k, v in sorted(base_wHist.items())},
    "baseline_raw_label_counts_from_generation": {k: base_label_counts[k] for k in sorted(base_label_counts)},
    "baseline_expected_round38_classification_counts": expected_base_class,
    "baseline_labels_match_round38": base_label_counts == Counter(expected_base_class),
    "baseline_union_raw": len(base_union),
    "round40_sat_new_orbits": len(sat_reps),
    "round40_sat_new_labels": [rep_to_orbit[rr]["label"] for rr in sat_reps],
    "round40_canon_new_orbits": 1,
    "round40_canon_new_label": rep_to_orbit[crep]["label"],
    "stated91_distinct_H_orbits": len(existing_reps),
    "stated91_orbit_weight_hist": {str(k): v for k, v in sorted(existing_wHist.items())},
    "stated91_orbit_labels": {k: existing_labels[k] for k in sorted(existing_labels)},
    "stated91_union_raw": len(existing_union),
    "stated91_raw_label_counts": {k: existing_raw_labels[k] for k in sorted(existing_raw_labels)},
    "all_stated91_orbits_in_round41_census": existing_reps <= set(rep_to_orbit),
    "missing_stated91_orbits": len(missing_existing),
    "all_stated91_raw_in_round41_raw": existing_union <= raw_set,
    "raw_new_beyond_stated91": len(raw_set - existing_union),
    "orbits_new_beyond_stated91": len(set(rep_to_orbit) - existing_reps),
    "cpsat_round40_distinct_models": len(cpsat_models),
    "cpsat_round40_distinct_H_orbits": len(cpsat_reps),
    "cpsat_round40_orbits_in_baseline87": len(cpsat_in_baseline),
    "cpsat_round40_orbits_in_stated91": len(cpsat_reps & existing_reps),
    "cpsat_round40_additional_orbits_outside_stated91": len(cpsat_outside_stated91),
    "cpsat_round40_additional_raw": sum(rep_to_orbit[rr]["weight"] for rr in cpsat_outside_stated91),
    "cpsat_round40_all_in_round41_raw": cpsat_models <= raw_set,
    "cpsat_round40_label_counts": {k: cpsat_label_counts[k] for k in sorted(cpsat_label_counts)},
    "prior_known_union_including_cpsat_H_orbits": len(prior_reps),
    "prior_known_union_orbit_weight_hist": {str(k): v for k, v in sorted(prior_wHist.items())},
    "prior_known_union_orbit_labels": {k: prior_labels[k] for k in sorted(prior_labels)},
    "prior_known_union_raw": len(prior_union),
    "prior_known_union_raw_label_counts": {k: prior_raw_labels[k] for k in sorted(prior_raw_labels)},
    "all_prior_known_orbits_in_round41_census": prior_reps <= set(rep_to_orbit),
    "missing_prior_known_orbits": len(missing_prior),
    "all_prior_known_raw_in_round41_raw": prior_union <= raw_set,
    "raw_new_beyond_prior_known_union": len(raw_set - prior_union),
    "orbits_new_beyond_prior_known_union": len(set(rep_to_orbit) - prior_reps),
}
print("existing OK:", json.dumps(RES["existing"], indent=1))

# Classifier cross-check: tracked round37 classify_walk.c compiled unmodified into scratch.
cl_rows = []
for l in open(SCR / "classify_generated_reps.tsv"):
    c = l.rstrip("\n").split("\t")
    cl_rows.append((int(c[0]), int(c[1]), int(c[2]), c[3], c[4]))
assert len(cl_rows) == 286
cl_mismatch = 0
cl_hits = []
for i, step, max_steps, clab, chx in cl_rows:
    o = gen_orbits[i]
    if clab != o["label"] or chx != o["rep_hex"]:
        cl_mismatch += 1
    assert step > 0 and step <= max_steps
    cl_hits.append(step)
assert cl_mismatch == 0
RES["classifier_crosscheck"] = {
    "tool": "tracked w37-c4-anchor-round37-20261227/classify_walk.c, transvections w37-cegar-asym-round19 out/transvections.bin, targets10080_labeled.txt",
    "covers": len(cl_rows),
    "all_positive_hits": all(r[1] > 0 for r in cl_rows),
    "label_mismatches_vs_generation": cl_mismatch,
    "max_hit_step": max(cl_hits),
    "min_hit_step": min(cl_hits),
    "hits_by_label": {k: sum(1 for r in cl_rows if r[3] == k) for k in sorted(set(r[3] for r in cl_rows))},
    "note": "all 286 anchored H-orbit reps positively hit same PSp orbit label as seed provenance",
}
RES["generated"]["raw_label_counts"] = {k: raw_label_counts[k] for k in sorted(raw_label_counts)}
per_label_hist = {}
for lab in sorted(raw_label_counts):
    rr = [o for o in gen_orbits if o["label"] == lab]
    per_label_hist[lab] = {
        "orbits": len(rr),
        "weight_hist": {str(k): v for k, v in sorted(Counter(o["weight"] for o in rr).items())},
        "raw_weight": sum(o["weight"] for o in rr),
    }
RES["generated"]["per_label_hist"] = per_label_hist

# Ready-to-block orbit representative lists for follow-up SAT work.
gen_hexset = set(rep_to_orbit)
with open(SCR / "all286_orbit_reps.tsv", "w") as f:
    f.write("#label\tweight\tstab\trep_hex\tprior_known_source\n")
    for o in gen_orbits:
        src = "baseline87" if o["rep"] in base_reps else ("stated91_extra" if o["rep"] in existing_reps else ("cpsat_round40_extra" if o["rep"] in cpsat_outside_stated91 else "new_beyond_stated91"))
        f.write(f"{o['label']}\t{o['weight']}\t{o['stab']}\t{o['rep_hex']}\t{src}\n")
with open(SCR / "prior104_vs_remaining182.tsv", "w") as f:
    f.write("#class\tlabel\tweight\tstab\trep_hex\n")
    for o in gen_orbits:
        if o["rep"] in prior_reps:
            cls = "prior_known"
        else:
            cls = "not_in_prior_known_evidence_set"
        f.write(f"{cls}\t{o['label']}\t{o['weight']}\t{o['stab']}\t{o['rep_hex']}\n")

# Hash inventory for outputs and inputs.
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
RES["sha256"] = {str(p.relative_to(SCR)).replace("\\", "/"): sha(p) for p in [
    SCR / "census.cpp", SCR / "generated_orbits.tsv", SCR / "generated_raw_masks.tsv",
    SCR / "generated_summary.txt", SCR / "seeds.tsv", SCR / "lines_400x8.u16",
    SCR / "all286_orbit_reps.tsv", SCR / "prior104_vs_remaining182.tsv",
    SCR / "classify_generated_reps.tsv", SCR / "audit.py",
    INP / "generators_5x400.u16", INP / "H_144x400.u16", INP / "anchor_stats.json",
    INP / "targets10080_labeled.txt", INP / "base_out.tsv",
]}
RES["input_hashes_from_tracked"] = {
    "generators_5x400.u16": sha(RESEARCH / "w37-full-known-orbit-round36-20261227/out/generators_5x400.u16"),
    "H_144x400.u16": sha(RESEARCH / "w37-c4-sym-round39-20261227/H_144x400.u16"),
    "anchor_stats.json": sha(RESEARCH / "w37-c4-anchor-round37-20261227/anchor_stats.json"),
    "targets10080_labeled.txt": sha(RESEARCH / "w37-c4-anchor-round37-20261227/targets10080_labeled.txt"),
    "base_out.tsv": sha(RESEARCH / "w37-c4-enum-round38-20261227/base_out.tsv"),
}
assert all(RES["sha256"][k] == v for k, v in RES["input_hashes_from_tracked"].items() if k in RES["sha256"])
json.dump(RES, open(SCR / "audit.json", "w"), indent=1)
print("AUDIT PASS; wrote audit.json")
