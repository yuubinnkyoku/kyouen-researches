#!/usr/bin/env python3
"""check_subsequence_cap16.py — D_16 ⊂ D_17 ordered-subsequence verification
(declaration ef9d0e57c preliminary check) + verdict consistency:
the published K1384 cap16 packed records must reappear, at their subsequence
positions in the cap17 canonical enumeration, with identical (sv, fl, states).
cap16 atoms come from the byte-cloned cap16 verifier's direct_constrained(16)
(sha-pinned 07a0b5a4... REFERENCE machinery lineage).
Usage: python3 check_subsequence_cap16.py <cap16_joined.jsonl> <cap17_full_sweep.jsonl> <out.json> <cap16_scripts_dir>
"""
import json, os, sys

def main():
    cap16_path, cap17_path, out_path, scripts_dir = sys.argv[1:5]
    sys.path.insert(0, scripts_dir)
    import verify_remo_k_branch_cap16_boundary as V16
    atoms16 = V16.direct_constrained(16)
    assert len(atoms16) == 285252, len(atoms16)
    # cap17 full records
    atoms17 = [None]*419181
    full17 = [None]*419181
    with open(cap17_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line: continue
            r = json.loads(line)
            atoms17[r["i"]] = tuple(r["atoms"])
            full17[r["i"]] = r
    assert all(a is not None for a in atoms17)
    assert len(set(atoms17)) == 419181, "cap17 atoms not unique"
    # cap16 packed records
    cap16 = []
    with open(cap16_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line: cap16.append(json.loads(line))
    assert len(cap16) == 285252, len(cap16)
    # greedy ordered-subsequence match
    idx = 0
    pos_of = {}
    for i17, a in enumerate(atoms17):
        if idx < len(atoms16) and a == atoms16[idx]:
            pos_of[idx] = i17
            idx += 1
    assert idx == 285252, "subsequence match reached only %d" % idx
    mism = 0
    for k, (i16, sv, fl, st) in enumerate(cap16):
        r = full17[pos_of[k]]
        sv17 = 0
        for p in r["survivors"]: sv17 |= 1 << p
        fl17 = 0
        for p in r["first_losers"]: fl17 |= 1 << p
        if sv17 != sv or fl17 != fl or r["states"] != st:
            mism += 1
    res = {"cap16_records": len(cap16), "cap17_records": len(atoms17),
           "subsequence_matched": idx, "verdict_mismatches": mism,
           "pass": idx == 285252 and mism == 0}
    with open(out_path, "w") as f: json.dump(res, f, indent=1)
    print(json.dumps(res))

if __name__ == "__main__":
    main()
