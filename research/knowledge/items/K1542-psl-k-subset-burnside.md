---
id: K1542
title: "PSL(2,q) の P¹(F_q) k-部分集合軌道数 N_k^PSL(q) の全称 Burnside 閉形式（unipotent 全所属・split は平方 λ で ord | (q−1)/2・nonsplit は torus∩PSL で ord | (q+1)/2・位数 2 は q mod 4 で片方）と、PGL 軌道の PSL 分裂数 G_split(k,q) の全称閉形式（K1538 の open を解消）"
kind: proposition
status: proved
topics: [group-theory, combinatorics, verification]
aliases: [w70, psl-k-subset-burnside, g-split-closed-form, p0-avoid-line-k-family-psl]
relations:
  - {type: extends, target: K1541, note: "K1541 の PGL 側閉形式の PSL 版。K1541 が「分裂の全称閉形式は主張しない（K1538 の G_split と同一の open）」と残した点を解消: G_split(k,q) = N^PSL − N^PGL を分子展開した全称閉形式（定理2・GsplitCF）で与える。PGL との構造的差分は 3 点: split の位数が (q−1)/2 の約数に制限（λ 平方）・nonsplit が (q+1)/2 の約数に制限（torus∩PSL）・位数 2 の両項が q mod 4 で片方だけ寄与。unipotent は det=1 で PSL に全所属し個数 q²−1 のまま群だけ半分になる。"}
  - {type: resolves, target: K1538, note: "K1538 定理 P4 の G_split（各 q の有限計算に残されていた）の全称閉形式を k 非依存に与える。k=3 では G_split = [q≡1 mod 4] に特化し、K1531 F6 / K1538 K3 の『三点 2 軌道則 ⟺ χ(−1)=+1』を独立に再現。k=4 では w66/w69 出版 PSL 値（q ≤ 32・本項 V6 で 80 値照合）と全一致し、P4 の harmonic/equianharmonic 場合分けの総和として整合。per-orbit 分裂判定（どの cross-ratio 類が割れるか）は k=4 で P4 が既に全称解決済みで、k ≥ 5 は open のまま。"}
  - {type: related, target: K1540, note: "AGL(1,q) 版（単一方向族）と対をなす。AGL 側は並進群の全所属で軌道数が N_k(q) に落ちたのと同様、PSL 側は unipotent 全所属が構造の核。p0 通過直線族は AGL 帰着・p0 避け直線族は PSL 帰着で、H 内 k 点族の両大腿が閉形式化完了。"}
artifacts:
  - {path: research/experiments/w70-psl-k-subset-burnside-20261202/proof.md, role: proof, note: "全称証明: 補題A（det 平方類判定の well-definedness）・補題B（PSL の元の型別計数: unipotent q²−1 全所属 / split d|(q−1)/2 で q(q+1)φ(d)/2 / split 対合 [q≡1 mod4] q(q+1)/2 / nonsplit d|(q+1)/2 で q(q−1)φ(d)/2 / nonsplit 対合 [q≡3 mod4] q(q−1)/2）・計数恒等式（184 体 BigInt 検証・q=3,5,7,9 で A₄/A₅/PSL(2,7)/A₆ の位数別個数と手照合）・定理1（Burnside 閉形式）・定理2（G_split 分子展開）・系（補対称性・N_2=1・N_3 則）・Γ 接続。"}
  - {path: research/experiments/w70-psl-k-subset-burnside-20261202/w70.js, role: verifier, note: "21 体（q ∈ {2,...,49} 素数冪 + 16/32）で PGL 全要素列挙（perm 全単射性検査・|PSL| = q(q²−1)/2）+ PSL 所属を det の Frobenius 平方判定で直接分類（生成元・closure BFS・Schreier-Sims 不使用）+ 要素ごと Burnside（PSL/PGL 両側・BigInt・k=2..8）= 閉形式 = GsplitCF の 3 系统一致 ALL OK + 独立 orbit センサス（全要素 orbit walking・q ∈ {3,5,7,9,11,13} × k=2..6・PSL/PGL/split の 3 項照合）ALL OK。"}
  - {path: research/experiments/w70-psl-k-subset-burnside-20261202/w70_w69_cross.js, role: verifier, note: "w69 出版 outputs 18 ファイルから burnsidePSL/bfsPSL/split を正規表現抽出（手転写なし・lesson 対応）し 80 値を本閉形式と照合・ALL MATCH（K1538 k=4 旧 PSL 値を含む）。"}
  - {path: research/experiments/w70-psl-k-subset-burnside-20261202/w70_identity_table.js, role: verifier, note: "計数恒等式を奇素数冪 q ≤ 1000 の 184 体で BigInt 検証（不一致 0）・補対称性を q ≤ 300 素数冪 × 全 k で検証（0）・N_k^PSL と G_split の表（q ≤ 293・k=2..6）を生成。"}
  - {path: research/experiments/w70-psl-k-subset-burnside-20261202/outputs/w70_output.txt, role: output, note: "主検証の全出力（21 体 × k=2..8 の psl_el/psl_cf/pgl_el/pgl_cf/gsplit_cf の一致表 + センサス 24 ケース）。"}
  - {path: research/experiments/w70-psl-k-subset-burnside-20261202/outputs/w70_w69_cross.txt, role: output, note: "w69 出版値 80 個との照合表（total=80 mismatch=0）。"}
  - {path: research/experiments/w70-psl-k-subset-burnside-20261202/outputs/w70_identity_table.txt, role: output, note: "恒等式・補対称性検証結果 + 大域表（例: q=25 k=6 で N^PSL=45=28+17・q=37 k=5 で 29 = 15+14・q=49 k=6 で 324 = 185+139）。"}
---

## 命題・範囲

任意の素数冪 q と 0 ≤ k ≤ q+1 に対し（q 奇・φ = Euler 関数・
f_unip/f_split_d/f_non_d は K1541 と同一）:

**N_k^PSL(q) = [ C(q+1,k) + (q²−1)·f_unip(k)
  + Σ_{d|(q−1)/2, d≥3} q(q+1)φ(d)/2·f_split_d(k) + [q≡1 mod 4]·q(q+1)/2·f_split_2(k)
  + Σ_{d|(q+1)/2, d≥3} q(q−1)φ(d)/2·f_non_d(k)  + [q≡3 mod 4]·q(q−1)/2·f_non_2(k) ]
  / (q(q²−1)/2)**　（q 偶は PSL = PGL で K1541 式）

さらに:

1. **補対称性**: N_k^PSL(q) = N_{q+1−k}^PSL(q)。
2. **特化**: N_2^PSL = 1・N_3^PSL = 2 ⟺ q ≡ 1 (mod 4)
   （K1531/K1538 の 2 軌道則の独立再現）。
3. **G_split の全称閉形式（定理2）**: K1538 が各 q の有限計算に残した
   PGL 軌道の PSL 分裂数 G_split(k,q) = N^PSL − N^PGL の
   分子展開閉形式（proof.md §4）。
4. **Γ 接続**: K1538 定理 R により p0 避け直線上 k 点族の Γ-軌道数
   = N_k^PSL(q) が**全 k・全 q で閉形式で確定**
   （K1541 では各 q の有限値のみ）。

## 現在の根拠と限界

- 証明は proof.md に全称記述（補題A/B・計数恒等式・Burnside・分子展開）。
- 有限検証 8 系統（README の表 V1–V8）すべて ALL PASS:
  21 体全要素列挙 × k=2..8 の 3 系统一致・
  独立センサス 24 ケース・w69 出版値 80 個照合・
  恒等式 184 体・補対称性 q ≤ 300。
- k ≥ 5 の per-orbit 分裂判定（cross-ratio 類の一般化）は open。
- 標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108} の
  verdict は不消費（全時点 UNKNOWN）。

