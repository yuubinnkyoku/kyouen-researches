#!/usr/bin/env python3
"""check_subsequence_cap15.py — D_15 ⊂ D_16 ordered-subsequence verification
(declaration 7a1008623 acceptance condition 2) + verdict consistency:
the published K0886 cap15 packed records must reappear, at their subsequence
positions in the cap16 canonical enumeration, with identical (sv, fl, states).
cap15 atoms come from the byte-cloned cap15 verifier's direct_constrained(15).
Usage: python3 check_subsequence_cap15.py <cap15_joined.jsonl> <cap16_full_sweep.jsonl> <out.json> <scripts_dir>
"""
import json, os, sys

def main():
    cap15_path, cap16_path, out_path, scripts_dir = sys.argv[1:5]
    sys.path.insert(0, scripts_dir)
    import verify_cap15_REFERENCE as V
    atoms15 = V.direct_constrained(15)
    assert len(atoms15) == 189864, len(atoms15)
    # cap16 full records
    atoms16 = [None]*285252
    full16 = [None]*285252
    with open(cap16_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line: continue
            r = json.loads(line)
            atoms16[r["i"]] = tuple(r["atoms"])
            full16[r["i"]] = r
    assert all(a is not None for a in atoms16)
    assert len(set(atoms16)) == 285252, "cap16 atoms not unique"
    # cap15 packed records
    cap15 = []
    with open(cap15_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line: cap15.append(json.loads(line))
    assert len(cap15) == 189864, len(cap15)
    # greedy ordered-subsequence match
    idx = 0
    pos_of = {}
    for i16, a in enumerate(atoms16):
        if idx < len(atoms15) and a == atoms15[idx]:
            pos_of[idx] = i16
            idx += 1
    assert idx == 189864, "subsequence match reached only %d" % idx
    mism = 0
    for k, (i15, sv, fl, st) in enumerate(cap15):
        r = full16[pos_of[k]]
        sv16 = 0
        for p in r["survivors"]: sv16 |= 1 << p
        fl16 = 0
        for p in r["first_losers"]: fl16 |= 1 << p
        if sv16 != sv or fl16 != fl or r["states"] != st:
            mism += 1
    res = {"cap15_records": len(cap15), "cap16_records": len(atoms16),
           "subsequence_matched": idx, "verdict_mismatches": mism,
           "pass": idx == 189864 and mism == 0}
    with open(out_path, "w") as f: json.dump(res, f, indent=1)
    print(json.dumps(res))

if __name__ == "__main__":
    main()
