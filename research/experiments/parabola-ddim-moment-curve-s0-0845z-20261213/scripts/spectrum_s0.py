#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
s0 != 0 のノルム・スペクトルのレジッド別解析（機械確定）。

準周期性（定理）より、スペクトル全体（μ_k と witness 構造を含む）は
s0 mod 2d のレジッドごとに確定すれば全 s0 に翻訳される:
  norm(T+1) = norm(T) + 2*sum(T) + 2d
  ⟹ spectrum_d(s0+2d) = spectrum_d(s0) + (2*s0+2d)（要素ごとの加算・重複度保存）

本スクリプト:
  S1: d=3..6, 各レジッド r=0..2d-1（s0=r）で N_d(r) から N_d(r)+margin までの
      スペクトルを網羅列挙（窓は網羅的）し、μ1, μ2, μ3 と witness 数を確定。
  S2: 準周期性のスペクトル全体での確認（s0=r と s0=r+2d の列挙結果比較・数点）。
  S3: 鏡映対称の確認（s0=r と s0=-r・数点）。
  S4: pred 公式の確認: witness T の (bottom, top) 対交換
      T∖{x,y}∪{x-1,y+1}（x≠y, x-1≠y+1）が列挙されたスペクトルと一致するか
      （μ2 の witness が pred に含まれるか・pred の norm 最小値が μ2 と一致するか）。
"""
import json
import sys
import time
from math import isqrt

from s0_minnorm_theorem import (all_sets_norm_le, candidate, norm_of,
                                blocks_of)


def spectrum(d, s0, cap):
    sets = all_sets_norm_le(d, s0, cap)
    spec = {}
    for nrm, T in sets:
        spec.setdefault(nrm, []).append(T)
    return spec


def main():
    dmax = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    margin = int(sys.argv[2]) if len(sys.argv) > 2 else 26
    t0 = time.time()
    lines = []
    fails = 0
    results = {}
    for d in range(3, dmax + 1):
        for r in range(0, 2 * d):
            s0 = r
            T1 = candidate(d, s0)
            mu1 = norm_of(T1)
            cap = mu1 + margin
            spec = spectrum(d, s0, cap)
            norms = sorted(spec)
            assert norms[0] == mu1 and len(spec[mu1]) == 1
            mus = norms[:4]
            counts = [len(spec[n]) for n in mus]
            results[f"{d},{s0}"] = {
                "mu": mus, "counts": counts,
                "witnesses2": [list(T) for T in spec.get(mus[1] if len(mus) > 1 else None, [])] if len(mus) > 1 else [],
            }
            lines.append(f"S1 d={d} r={r}: mu1={mus[0]} (witness {list(T1)}) "
                         f"next={[f'{m}x{c}' for m, c in zip(mus[1:], counts[1:])]}")
            # gap check: mu2 - mu1
            if len(mus) > 1:
                gap = mus[1] - mus[0]
                lines.append(f"   gap mu2-mu1 = {gap} (2d = {2*d})")
    # S2: quasi-periodicity of the whole spectrum (spot checks)
    for d, r in [(3, 1), (3, 5), (4, 3), (5, 2)]:
        s0a, s0b = r, r + 2 * d
        Ta = candidate(d, s0a)
        mu1a = norm_of(Ta)
        shift = 2 * s0a + 2 * d
        capa = mu1a + margin
        specA = spectrum(d, s0a, capa)
        specB = spectrum(d, s0b, capa + shift)
        ok = True
        for nrm, ws in specA.items():
            tgt = nrm + shift
            if tgt not in specB:
                ok = False
                break
            trans = {tuple(t + 1 for t in T) for T in ws}
            if trans != set(specB[tgt]):
                ok = False
                break
        # 逆方向: specB の要素で (norm - shift) が capa 以下のものはすべて specA+shift に対応
        for nrm, ws in specB.items():
            if nrm - shift <= capa and nrm - shift > 0:
                if nrm - shift not in specA:
                    ok = False
                    break
        fails += 0 if ok else 1
        lines.append(f"S2 d={d} r={r}: spectrum translation s0={s0a}->{s0b} "
                     f"{'OK' if ok else 'FAIL'}")
    # S3: mirror (spot checks)
    for d, r in [(3, 1), (3, 2), (4, 5), (5, 3)]:
        Ta = candidate(d, r)
        mu1 = norm_of(Ta)
        specA = spectrum(d, r, mu1 + margin)
        specM = spectrum(d, -r, mu1 + margin)
        ok = sorted(specA) == sorted(specM)
        if ok:
            for nrm in specA:
                if {tuple(sorted(-t for t in T)) for T in specA[nrm]} != set(specM[nrm]):
                    ok = False
                    break
        fails += 0 if ok else 1
        lines.append(f"S3 d={d} r={r}: mirror spectrum {'OK' if ok else 'FAIL'}")
    # S4: pred formula
    for d in range(3, dmax + 1):
        for r in range(0, 2 * d):
            s0 = r
            T = candidate(d, s0)
            mu1 = norm_of(T)
            bs = blocks_of(T)
            bottoms = [a for a, _ in bs]
            tops = [b for _, b in bs]
            preds = {}
            for x in bottoms:
                for y in tops:
                    if x == y or x - 1 == y + 1:
                        continue
                    X = tuple(sorted([t for t in T if t != x and t != y] + [x - 1, y + 1]))
                    if len(set(X)) != 2 * d:
                        continue
                    if sum(X) != s0:
                        continue
                    preds.setdefault(norm_of(X), []).append(X)
            spec = spectrum(d, s0, mu1 + margin)
            # μ2 witness は pred に含まれるか
            norms = sorted(spec)
            mu2 = norms[1]
            ok = True
            wit2 = set(spec[mu2])
            pred2 = set(preds.get(mu2, []))
            if not wit2 <= pred2:
                ok = False
                lines.append(f"S4 d={d} r={r}: mu2 witnesses not all in pred: "
                             f"{sorted(wit2 - pred2)}")
            # pred の最小 norm は μ2 と一致するか（μ2 < mu1+8 なら chain 論法で一致するはず）
            if preds:
                pmin = min(preds)
                if mu2 < mu1 + 8 and pmin != mu2:
                    ok = False
                    lines.append(f"S4 d={d} r={r}: pred min {pmin} != mu2 {mu2}")
            fails += 0 if ok else 1
            results[f"{d},{s0}"]["pred_min"] = min(preds) if preds else None
            results[f"{d},{s0}"]["pred_norms"] = sorted(preds)
    lines.append(f"S4: pred formula checks done (see json)")
    verdict = "ALL PASS" if fails == 0 else "FAIL"
    lines.append(f"# spectrum_s0: fails={fails} {verdict} (wall {time.time()-t0:.1f}s)")
    print("\n".join(lines))
    with open("spectrum_s0.log", "w") as f:
        f.write("\n".join(lines) + "\n")
    with open("spectrum_s0.json", "w") as f:
        json.dump(results, f, indent=1)


if __name__ == "__main__":
    main()
