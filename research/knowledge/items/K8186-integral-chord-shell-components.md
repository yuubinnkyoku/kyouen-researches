---
id: K8186
title: 整数格子円周の整数弦グラフは平方半径二乗ならクリーク、非平方なら均衡完全二部成分に分解
kind: proposition
status: proved
topics: [geometry, verification]
aliases: []
relations:
- type: related
  target: K8004
  note: Gaussian整数による格子円周点計数から別の弦隣接分類を調べる。
artifacts:
- path: research/experiments/integer-chord-shell-20261231/README.md
  role: proof
  note: Gaussian平方類による全隣接と成分多重集合の証明、先行研究。
- path: research/experiments/integer-chord-shell-20261231/verify.py
  role: verifier
  note: 座標列挙および整数平方根による全隣接監査。
- path: research/experiments/integer-chord-shell-20261231/results.json
  role: data
  note: N≤50000の1205174点対。
- path: research/experiments/integer-chord-shell-20261231/audit_chords.py
  role: verifier
  note: 別実装で成分・辺数・完全二部分割を直接検査。
- path: research/experiments/integer-chord-shell-20261231/chords.txt
  role: data
  note: N≤4000の76518点対。
- path: research/experiments/integer-chord-shell-20261231/MANIFEST.sha256
  role: manifest
  note: 証明と監査のhash。
scope: 正整数Nに対する全格子円周 x²+y²=N（または整数平行移動）、異なる点間のユークリッド距離が整数の場合のみ隣接。有限窓や任意有理中心は対象外。
evidence: Gaussian一意分解による平方類分類と直接整数座標監査。
---

N=2^a ∏q^(2f_q) ∏p^(e_p)（q≡3, p≡1 mod 4）。qの奇数指数があれば空円周。他の場合、分裂素数pの個数をsとし、Gaussian単元指数と各分裂素数割当指数の偶奇を並べたビット列bで点を2^(s+1)個の非空binに分ける。binのサイズは h(b)=2∏_p (floor((e_p−b_p)/2)+1)。

同じノルムNの異なるz,wについて |z−w|²=−(z−w)² N/(zw) なので、整数弦 iff zw/N=z/conj(w) がQ(i)の平方。Gaussian素因数分解から隣接先のbinは b XOR δ（δ=(a mod 2,(e_p mod 2)_p)）に限られ、そのbinの全点（自己を除く）に隣接する。

Nが平方ならδ=0で完全グラフの直和、最大クリークは2∏_p(e_p/2+1)。非平方ならδ≠0で対になる各binのサイズが等しく、2^s個の均衡完全二部グラフの直和（整数長三角形なし）。N=25では2 K4と2 K2、N=50ではK4,4とK2,2。

全N≤50000の非空殻12460、157092点、1205174点対、173702整数弦、37540成分の直接座標検査に一致。別実装でもN≤4000の76518点対を照合した。最大整数距離集合の既存構成と整合するが、学術的初出、素因数分解込み計算量、勝敗判定への速度改善を主張しない。
