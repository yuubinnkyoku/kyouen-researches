"""Build and independently validate the shared known-orbit registry.

Two independent layers:
  A. Rebuild round40 known91 H-orbits from tracked round38 baseline + round40
     c4sat/c4canon reps; validate all 12,708 raw members.
  B. Read lead's deterministic PSp-transport census generated286 H-orbits
     (scratch/known-anchor-gen-round41), recompute every H-orbit from each
     canonical rep using tracked Hcand_144x372, validate all 37,296 raw masks
     as anchored 2-covers, require exact partition/weight/stab matches, and
     require known91 subset of generated286.

Writes only scratch/orbit-portfolio-round41/*.
"""
from __future__ import annotations

import collections
import json
import sys
import time

sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parent))
from common import *  # noqa

GEN = ROOT / "scratch/known-anchor-gen-round41"
t0 = time.time()


def log(msg):
    print(f"[{time.time()-t0:7.2f}s] {msg}", flush=True)


# ---------------- Layer A: tracked known91 ----------------
known = {}  # key -> dict
known_order = []


def add_orbit(mask, source, rep_hex=None, allow_dup=False):
    o = validated_orbit(mask)
    key = o["key_hex"]
    if key in known:
        assert allow_dup, ("duplicate orbit while building known", key)
        assert mask in known[key]["member_masks"], "raw model not member of already-seen orbit"
        return known[key]
    o["source"] = source
    o["rep_hex"] = rep_hex or o["raw_hex"]
    known[key] = o
    known_order.append(key)
    return o


with open(ROUND38 / "base_out.tsv", "r", encoding="utf-8") as f:
    base_rows = [ln.split() for ln in f if ln.strip()]
assert len(base_rows) == 118
raw_labels38 = []
for parts in base_rows:
    rep_hex = parts[1]
    assert len(rep_hex) == 100
    add_orbit(int(rep_hex, 16), "tracked_round38_baseline87", rep_hex, allow_dup=True)
log(f"round38 baseline raw models={len(base_rows)} -> distinct H-orbits={len(known)} "
    f"raw members={sum(o['orbit_size'] for o in known.values())}")
assert len(known) == 87
assert sum(o["orbit_size"] for o in known.values()) == 12132

c4sat_reps = []
with open(ROUND40 / "run_cad195_y0_pre_orbits.tsv", "r", encoding="utf-8") as f:
    for ln in f:
        if ln.startswith("#") or not ln.strip():
            continue
        p = ln.split()
        assert len(p) == 7 + 96, len(p)
        c4sat_reps.append((p[6], int(p[3]), int(p[4])))
assert len(c4sat_reps) == 3
for rep_hex, osize, stab in c4sat_reps:
    o = add_orbit(int(rep_hex, 16), "tracked_round40_c4sat_O6", rep_hex)
    assert o["orbit_size"] == osize == 144 and o["stab_order"] == stab == 1
log(f"after round40 c4sat3: orbits={len(known)} raw={sum(o['orbit_size'] for o in known.values())}")

canon_hex = "308855008842b0441a4042224192c090409280cc24068241429090a8101889248184a0134095050180a41240404081010481"
o = add_orbit(int(canon_hex, 16), "tracked_round40_c4canon_O1", canon_hex)
assert o["orbit_size"] == 144 and o["stab_order"] == 1
log(f"after round40 c4canon1: orbits={len(known)} raw={sum(o['orbit_size'] for o in known.values())}")
assert len(known) == 91
assert sum(o["orbit_size"] for o in known.values()) == 12708
known91_keys = list(known_order)
known91_raw = set()
for o in known.values():
    known91_raw.update(o["member_masks"])
assert len(known91_raw) == 12708
known91_hist = dict(collections.Counter(o["orbit_size"] for o in known.values()))
log(f"known91 validated raw={len(known91_raw)} orbit_size_hist={known91_hist}")

# ---------------- Layer B: generated286 census ----------------
gen_rows = []
with open(GEN / "generated_orbits.tsv", "r", encoding="utf-8") as f:
    for ln in f:
        if ln.startswith("#") or not ln.strip():
            continue
        idx, lab, weight, stab, thits, rephex = ln.rstrip("\n").split("\t")
        assert len(rephex) == 100 and set(rephex) <= set("0123456789abcdef")
        gen_rows.append({"idx": int(idx), "label": lab, "weight": int(weight),
                         "stab": int(stab), "thits": int(thits), "rep_hex": rephex})
assert len(gen_rows) == 286
assert [r["idx"] for r in gen_rows] == list(range(286))
assert {r["label"] for r in gen_rows} == {"O1", "O2", "O3", "O4", "O5", "O6"}
log(f"parsed generated_orbits rows={len(gen_rows)}")

raw_file = {}
raw_file_order = []
with open(GEN / "generated_raw_masks.tsv", "r", encoding="utf-8") as f:
    for ln in f:
        if ln.startswith("#") or not ln.strip():
            continue
        lab, hx = ln.rstrip("\n").split("\t")
        assert len(hx) == 100 and set(hx) <= set("0123456789abcdef")
        m = int(hx, 16)
        assert m not in raw_file, ("duplicate generated_raw_masks hex", hx)
        raw_file[m] = lab
        raw_file_order.append((m, lab, hx))
assert len(raw_file) == 37296
log(f"parsed generated_raw_masks rows={len(raw_file)}")

# Independent expansion under tracked Hcand: validate every raw mask as geometry.
gen = {}
gen_order = []
union_gen = set()
for r in gen_rows:
    o = validated_orbit(int(r["rep_hex"], 16))
    key = o["key_hex"]
    assert key == r["rep_hex"], ("generated rep is not numeric/lex H-min", r["idx"])
    assert key not in gen, ("duplicate generated H-orbit", key)
    assert o["orbit_size"] == r["weight"], ("weight mismatch", r["idx"], o["orbit_size"], r["weight"])
    assert o["stab_order"] == r["stab"] == H_ORDER // r["weight"], ("stab mismatch", r["idx"])
    o["label"] = r["label"]
    o["gen_idx"] = r["idx"]
    o["source"] = f"generated286:{r['label']}:idx{r['idx']}"
    o["rep_hex"] = r["rep_hex"]
    gen[key] = o
    gen_order.append(key)
    assert not (union_gen & set(o["member_masks"])), ("overlapping generated H-orbits", r["idx"])
    union_gen.update(o["member_masks"])
    if (len(gen)) % 50 == 0:
        log(f"expanded+validated generated orbits {len(gen)}/286 union_raw={len(union_gen)}")
log(f"expanded+validated generated286: orbits={len(gen)} union_raw={len(union_gen)} "
    f"sum_weights={sum(o['orbit_size'] for o in gen.values())}")

assert len(gen_order) == 286
assert len({o["key_hex"] for o in gen.values()}) == 286
assert len(union_gen) == 37296
assert union_gen == set(raw_file), ("union expanded H-orbits != generated_raw_masks set",
                                    len(union_gen - set(raw_file)), len(set(raw_file) - union_gen))
log("EXACT partition check: union of 286 independently expanded H-orbits == generated_raw_masks (37296)")

# Label agreement: every expanded member's raw file label equals its orbit label.
mismatch = 0
for key in gen_order:
    o = gen[key]
    for m in o["member_masks"]:
        if raw_file[m] != o["label"]:
            mismatch += 1
assert mismatch == 0
raw_label_counts = dict(sorted(collections.Counter(raw_file.values()).items()))
orbit_by_label = {}
raw_by_label = {}
for key in gen_order:
    o = gen[key]
    orbit_by_label[o["label"]] = orbit_by_label.get(o["label"], 0) + 1
    raw_by_label[o["label"]] = raw_by_label.get(o["label"], 0) + o["orbit_size"]
assert raw_label_counts == {"O1": 3708, "O2": 3708, "O3": 2628, "O4": 12312, "O5": 2628, "O6": 12312}
assert orbit_by_label == {"O1": 29, "O2": 29, "O3": 23, "O4": 91, "O5": 23, "O6": 91}
assert raw_by_label == raw_label_counts
gen_hist = dict(sorted(collections.Counter(o["orbit_size"] for o in gen.values()).items()))
gen_stab_hist = dict(sorted(collections.Counter(o["stab_order"] for o in gen.values()).items()))
assert gen_hist == {36: 12, 72: 36, 144: 238}, gen_hist
assert gen_stab_hist == {1: 238, 2: 36, 4: 12}, gen_stab_hist
log(f"label agreement 37296/37296; orbit_by_label={orbit_by_label} raw_by_label={raw_by_label}")
log(f"weight_hist={gen_hist} stab_hist={gen_stab_hist}")

# ---------------- Cross-check known91 subset generated286 ----------------
missing91 = [k for k in known91_keys if k not in gen]
assert not missing91, ("known91 keys absent from generated286", len(missing91))
assert known91_raw <= union_gen
overlap_raw = len(known91_raw & union_gen)
assert overlap_raw == 12708
new_to_gen = len(gen) - 91
known91_map = []
for k in known91_keys:
    o = known[k]
    go = gen[k]
    known91_map.append({
        "known91_source": o["source"], "key_hex": k,
        "known91_raw_rep_hex": o["rep_hex"], "known91_orbit_size": o["orbit_size"],
        "generated_idx": go["gen_idx"], "generated_label": go["label"],
        "generated_weight": go["orbit_size"], "generated_rep_hex": go["rep_hex"],
    })
# Round40 explicitly-classified reps must have matching generated labels.
for k in known91_keys:
    o = known[k]
    if o["source"] == "tracked_round40_c4sat_O6":
        assert gen[k]["label"] == "O6", (k, gen[k]["label"])
    if o["source"] == "tracked_round40_c4canon_O1":
        assert gen[k]["label"] == "O1", (k, gen[k]["label"])
log(f"known91 subset generated286: {91}/91 H-orbits, raw overlap={overlap_raw}/12708; "
    f"generated adds {new_to_gen} known H-orbits")

# ---------------- Write shared known files + initial registry ----------------
wall = now_iso()
with open(KNOWN_ORBITS, "w", encoding="utf-8", newline="\n") as f:
    f.write("#orbit_id\tkey_hex\traw_hex\torbit_size\tstab_order\tsource\tgenerated_idx\tlabel\n")
    for i, k in enumerate(gen_order, 1):
        o = gen[k]
        f.write(f"{i}\t{k}\t{o['rep_hex']}\t{o['orbit_size']}\t{o['stab_order']}\t{o['source']}\t{o['gen_idx']}\t{o['label']}\n")

with open(KNOWN_MEMBERS, "w", encoding="utf-8", newline="\n") as f:
    n = 0
    for k in gen_order:
        o = gen[k]
        # member_hexes are in same order as validated_orbit sorted members; all unique
        for hx in o["member_hexes"]:
            f.write(hx + "\n")
            n += 1
assert n == 37296

with open(REGISTRY, "w", encoding="utf-8", newline="\n") as f:
    f.write("\t".join(REGISTRY_HEADER) + "\n")
    for i, k in enumerate(gen_order, 1):
        o = gen[k]
        f.write("\t".join(map(str, [
            i, k, o["rep_hex"], o["orbit_size"], o["stab_order"],
            "preloaded-286", wall, "0", "0", f"KNOWN_SIX_{o['label']}_GENERATED",
        ])) + "\n")

with open(EXP / "known91_map_to_generated286.tsv", "w", encoding="utf-8", newline="\n") as f:
    cols = ["known91_source", "key_hex", "known91_raw_rep_hex", "known91_orbit_size",
            "generated_idx", "generated_label", "generated_weight", "generated_rep_hex"]
    f.write("\t".join(cols) + "\n")
    for row in known91_map:
        f.write("\t".join(str(row[c]) for c in cols) + "\n")

summary = {
    "wall_time": wall,
    "known91": {
        "n_orbits": 91, "n_raw_members": 12708, "orbit_size_hist": known91_hist,
        "sources": dict(collections.Counter(o["source"] for o in known.values())),
        "raw_set_sha256": __import__("hashlib").sha256(
            "\n".join(sorted(mask_to_hex(m) for m in known91_raw)).encode()).hexdigest(),
    },
    "generated286": {
        "source_dir_readonly": str(GEN.relative_to(ROOT)),
        "n_orbits": 286, "n_raw_members": 37296,
        "orbit_size_hist": {str(k): v for k, v in gen_hist.items()},
        "stab_order_hist": {str(k): v for k, v in gen_stab_hist.items()},
        "orbit_by_label": orbit_by_label, "raw_by_label": raw_by_label,
        "exact_union_equals_generated_raw_masks": True,
        "all_37296_members_geometry_validated": True,
        "all_reps_are_H_numeric_min": True,
        "label_agreement_members": 37296,
        "weight_stab_all_match": True,
    },
    "subset": {
        "known91_found_in_generated286": 91,
        "known91_missing": 0,
        "known91_raw_in_generated": 12708,
        "known91_keys_all_present": True,
        "generated_new_known_orbits_beyond91": 195,
    },
    "registry_rows_initial": 286,
    "known_members_lines": 37296,
    "files_sha256": {
        "known_orbits.tsv": sha256_file(KNOWN_ORBITS),
        "known_members.tsv": sha256_file(KNOWN_MEMBERS),
        "known91_map_to_generated286.tsv": sha256_file(EXP / "known91_map_to_generated286.tsv"),
        "registry.tsv": sha256_file(REGISTRY),
        "tracked_CNF": sha256_file(CNF_PATH),
        "tracked_Hcand": H_SHA,
        "generated_orbits.tsv_source": sha256_file(GEN / "generated_orbits.tsv"),
        "generated_raw_masks.tsv_source": sha256_file(GEN / "generated_raw_masks.tsv"),
    },
    "elapsed_s": time.time() - t0,
}
(EXP / "known_summary.json").write_text(json.dumps(summary, indent=1))
log(f"WROTE known_orbits.tsv(286) known_members.tsv(37296) registry.tsv(286) known_summary.json; total {time.time()-t0:.2f}s")
