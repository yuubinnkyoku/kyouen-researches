"""Build natural-order full-H lex-leader CNF and validate canonical set on all
286 known H-orbits / 37,296 raw anchored-C4 models."""
import collections, hashlib, json, os, time
import numpy as np
from common import *
from lexcnf import build_lex_nvorder, canonical_e_for_row, lex_encoding_for_row
from census import load_census

t0 = time.time()
order = list(range(NV))
orbs, rows = load_census(verbose=False)
print("census loaded %.2fs" % (time.time() - t0), flush=True)

orig = load_cnf()
assert len(orig) == 20712
lex_clauses, nvars_total, rows_info = build_lex_nvorder(order)
lex_clauses = [list(map(int, c)) for c in lex_clauses]
nvars = nvars_total
print("lex clauses=%d aux_vars=%d total_vars=%d total_clauses=%d build %.2fs" % (
    len(lex_clauses), nvars - NV, nvars, len(orig) + len(lex_clauses), time.time() - t0), flush=True)

# --- write DIMACS for provenance / external solver use ---
cnf_path = os.path.join(HERE, "lex_natural.cnf")
with open(cnf_path, "w") as f:
    f.write("p cnf %d %d\n" % (nvars, len(orig) + len(lex_clauses)))
    for c in orig:
        f.write(" ".join(map(str, c)) + " 0\n")
    for c in lex_clauses:
        f.write(" ".join(map(str, c)) + " 0\n")
cnf_sha = hashlib.sha256(open(cnf_path, "rb").read()).hexdigest()

# --- direct structural validation over all 37296 raw models ---
masks = []
canon_masks = []
orbit_of_mask = {}
for key, v in orbs.items():
    for m, mk in zip(v["members"], v["masks"]):
        masks.append(mk)
        orbit_of_mask[mk] = key
        if m == key:
            canon_masks.append(mk)
assert len(masks) == 37296 and len(set(masks)) == 37296
assert len(canon_masks) == 286 and len(set(canon_masks)) == 286
M = np.zeros((len(masks), NV), dtype=bool)
for i, mk in enumerate(masks):
    M[i, mask_to_sel0(mk)] = True
canon_set = set(canon_masks)
canon_idx = {mk: i for i, mk in enumerate(masks) if mk in canon_set}

# vectorized direct lex comparison for all rows
def direct_lex_stats(Xm, indices):
    Xo = Xm[indices]
    n = len(indices)
    nviol = np.zeros(n, dtype=np.int16)
    earliest = np.full(n, NV, dtype=np.int16)
    for r in range(1, H_ORDER):
        Yo = Xm[:, H_INV[r]][:, :][indices]  # y_i = x_{H_INV[r,i]}
        diff = Xo ^ Yo
        has = diff.any(axis=1)
        fd = np.argmax(diff, axis=1)
        viol = has & Xo[np.arange(n), fd]
        nviol += viol
        earliest = np.where(viol & (fd < earliest), fd, earliest)
    earliest = np.where(earliest >= NV, -1, earliest)
    return nviol, earliest

all_idx = np.arange(len(masks))
nviol_all, earliest_all = direct_lex_stats(M, all_idx)
canon_list = sorted(canon_idx.values())
canon_index_set = set(canon_list)
noncanon_list = [i for i in all_idx if i not in canon_index_set]
nv_c, e_c = direct_lex_stats(M, np.array(canon_list))
nv_n, e_n = direct_lex_stats(M, np.array(noncanon_list))
assert (nv_c == 0).all(), ("canonical fails", int((nv_c > 0).sum()))
assert (nv_n >= 1).all(), ("noncanonical passes all", int((nv_n == 0).sum()))
direct = {
    "canonical_count": len(canon_list), "canonical_satisfying_all_143_lex": int((nv_c == 0).sum()),
    "noncanonical_count": len(noncanon_list), "noncanonical_violating_at_least_one": int((nv_n >= 1).sum()),
    "noncanonical_with_zero_violations": int((nv_n == 0).sum()),
    "violated_constraints_hist_noncanon": {int(k): int(v) for k, v in zip(*np.unique(nv_n, return_counts=True))},
    "earliest_violation_position_hist": {int(k): int(v) for k, v in zip(*np.unique(earliest_all, return_counts=True))},
}
print("direct lex validation:", {k: direct[k] for k in ["canonical_count", "canonical_satisfying_all_143_lex", "noncanonical_count", "noncanonical_violating_at_least_one"]}, flush=True)
print("canonical earliest-viol hist:", {int(k): int(v) for k, v in zip(*np.unique(e_c, return_counts=True))}, flush=True)

# --- verify canonical auxiliary assignment satisfies every clause including original ---
lex_eval_fail = 0
for key, v in orbs.items():
    sel = set(key)
    # original clauses
    # canonical aux extension check over all rows via clause eval using direct check
    a_start = NV + 1
    okall = True
    for r in range(1, H_ORDER):
        ok, nxt, auxvals = canonical_e_for_row(r, sel, order, a_start)
        if not ok:
            okall = False; break
        a_start = nxt
    if not okall:
        lex_eval_fail += 1
assert lex_eval_fail == 0, lex_eval_fail
print("canonical aux extensions satisfy all lex clauses for all 286 reps", flush=True)

meta = {
    "order": "natural candidate index 0..371 (0-based); bits read in this order, 0<1",
    "n_orig_vars": NV, "n_orig_clauses": len(orig),
    "lex_clauses": len(lex_clauses), "aux_vars": nvars - NV, "nvars": nvars,
    "nclauses": len(orig) + len(lex_clauses),
    "lex_cnf_sha256": cnf_sha, "lex_cnf_bytes": os.path.getsize(cnf_path),
    "row_moved_stats": {"min": min(r["moved"] for r in rows_info), "max": max(r["moved"] for r in rows_info),
                        "mean": sum(r["moved"] for r in rows_info) / len(rows_info),
                        "aux_total": sum(r["aux"] for r in rows_info)},
    "rows_info": rows_info,
    "direct_validation": direct,
    "canonical_aux_extensions_all_satisfy": True,
}
json.dump(meta, open(os.path.join(HERE, "lex_meta.json"), "w"), indent=1)
# save canonical masks mapping census idx -> canonical mask hex / selected
canon_out = os.path.join(HERE, "census_canonical286.tsv")
with open(canon_out, "w") as f:
    f.write("#census_idx\tlabel\tweight\tstab\tcanonical_hex\tselected_0based\n")
    for key, v in sorted(orbs.items(), key=lambda kv: kv[1]["idx"]):
        mk = v["masks"][v["members"].index(key)]
        f.write("%d\t%s\t%d\t%d\t%0100x\t%s\n" % (v["idx"], v["label"], v["weight"], v["stab"], mk,
                                               " ".join(map(str, key))))
print("built %s sha=%s bytes=%d in %.2fs" % (cnf_path, cnf_sha[:16], os.path.getsize(cnf_path), time.time() - t0), flush=True)
