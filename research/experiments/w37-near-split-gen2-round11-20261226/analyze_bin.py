"""Analyse binary SA records: exact load stats, join gen2 profile statuses."""
from __future__ import annotations
import argparse, gzip, json, struct, sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
R10 = ROOT / "research/experiments/w37-switch-closure-round10-20261226/output"
REC = struct.Struct("<Iii5IHH200H")
assert REC.size == 436

def load(path):
    data = Path(path).read_bytes()
    assert len(data) % REC.size == 0
    out = []
    for t in REC.iter_unpack(data):
        idx, E, D, h0, h1, h2, h3, h4, nsel, pad = t[:10]
        H = t[10:]
        out.append(dict(idx=idx, E=E, D=D, hist=[h0, h1, h2, h3, h4], nsel=nsel,
                        H=list(H[:nsel]) if nsel <= 200 else []))
    return out

def gen2_meta():
    masks = [x.strip() for x in (HERE / "masks_gen2.txt").read_text().splitlines() if x.strip()]
    meta = {}
    with gzip.open(R10 / "gen2_profiles_all.jsonl.gz", "rt") as f:
        for line in f:
            r = json.loads(line)
            hx = format(int(r["mask"], 16), "0100x")
            meta[hx] = dict(skew_hist=r["skew_hist"], class_id=r["profile_class_id"],
                            overlap_Y0=r["overlap_Y0"])
    # statuses from profile summary classes
    s = json.load(open(R10 / "profile_gen2_summary.json"))
    cls_status = {c["class_id"]: c["status"] for c in s["classes"]}
    for hx, m in meta.items():
        m["status"] = cls_status[m["class_id"]]
        m["canonical"] = hx == masks[masks.index(hx)] if False else None
    return masks, meta

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("bin")
    ap.add_argument("--which", choices=["gen2", "r9"], required=True)
    ap.add_argument("--out", default="")
    args = ap.parse_args()
    recs = load(args.bin)
    masks = [x.strip() for x in (HERE / f"masks_{args.which}.txt").read_text().splitlines() if x.strip()]
    assert len(recs) == len(masks)
    # verify idx order
    assert all(r["idx"] == i for i, r in enumerate(recs))
    # recompute exact energy from geometry for every record (independent of C)
    geom = [list(map(int, line.split())) for line in (HERE / "geom.txt").read_text().splitlines() if line.strip()]
    bad = 0
    for r in recs:
        ld = [0] * 400
        for l in r["H"]:
            for p in geom[l]:
                ld[p] += 1
        h = [0] * 5
        for v in ld:
            assert 0 <= v <= 4
            h[v] += 1
        if h != r["hist"]:
            bad += 1
        Ee = sum(max(v - 2, 0) for v in ld)
        De = sum(abs(v - 2) for v in ld)
        if Ee != r["E"] or De != r["D"]:
            bad += 1
    print(f"{args.bin}: n={len(recs)} geometry_mismatch={bad}")
    vals = Counter(r["E"] for r in recs)
    print("E histogram:", dict(sorted(vals.items())))
    # also D histogram for free mode
    dvals = Counter(r["D"] for r in recs)
    print("D histogram:", dict(sorted(dvals.items())))
    if args.which == "gen2":
        gmeta = gen2_meta()
        meta = gmeta[1]
        # canonical status per mask: canonical if in canonical_pairs canonical_hex
        can = set()
        with gzip.open(R10 / "gen2_canonical_pairs.jsonl.gz", "rt") as f:
            for line in f:
                r = json.loads(line)
                can.add(format(int(r["canonical_hex"], 16), "0100x"))
        for i, r in enumerate(recs):
            hx = masks[i]
            r["hex"] = hx
            r["status"] = meta[hx]["status"]
            r["class_id"] = meta[hx]["class_id"]
            r["overlap_Y0"] = meta[hx]["overlap_Y0"]
            r["skew_hist"] = meta[hx]["skew_hist"]
            r["canonical_member"] = hx in can
        for status in sorted(set(r["status"] for r in recs)):
            sub = [r for r in recs if r["status"] == status]
            print(f"status {status}: n={len(sub)} minE={min(r['E'] for r in sub)} E_hist={dict(sorted(Counter(r['E'] for r in sub).items()))}")
            subc = [r for r in sub if r["canonical_member"]]
            print(f"   canonical only: n={len(subc)} minE={min(r['E'] for r in subc)} E_hist={dict(sorted(Counter(r['E'] for r in subc).items()))}")
        # low E candidates
        for thr in (16, 24, 26, 30):
            low = [r for r in recs if r["E"] <= thr]
            print(f"E<={thr}: {len(low)} covers; statuses={dict(Counter(r['status'] for r in low))}; classes={len(set(r['class_id'] for r in low))}")
        low16 = [r for r in recs if r["E"] <= 16]
        print("E=16 class distribution:", dict(sorted(Counter(r["class_id"] for r in low16).items())))
        print("E=16 canonical:", sum(r["canonical_member"] for r in low16), "complement:", sum(not r["canonical_member"] for r in low16))
        print("E<=26 class distribution:", dict(sorted(Counter(r["class_id"] for r in recs if r["E"] <= 26).items())))
        print("E<=26 statuses by class:", {c: sorted(set(r["status"] for r in recs if r["class_id"] == c)) for c in sorted(set(r["class_id"] for r in recs if r["E"] <= 26))})
        # new-only E16 list
        if args.out:
            out = []
            for r in recs:
                if r["E"] <= 30:
                    out.append({k: r[k] for k in ("idx", "hex", "E", "D", "hist", "nsel", "status", "class_id", "overlap_Y0", "skew_hist", "canonical_member", "H")})
            Path(args.out).write_text(json.dumps(out, indent=0) + "\n")
            print("wrote", args.out, len(out))
    else:
        for i, r in enumerate(recs):
            r["hex"] = masks[i]
        low = [r for r in recs if r["E"] <= 16]
        print("r9 E=16 idx/hex/loads:")
        for r in low:
            print(" ", r["idx"], r["hex"], r["E"], r["D"], r["hist"])
        if args.out:
            out = []
            for r in recs:
                if r["E"] <= 30:
                    out.append({k: r[k] for k in ("idx", "hex", "E", "D", "hist", "nsel", "H")})
            Path(args.out).write_text(json.dumps(out, indent=0) + "\n")
            print("wrote", args.out, len(out))

if __name__ == "__main__":
    main()
