---
id: K1541
title: "PGL(2,q) の P¹(F_q) k-部分集合軌道数 N_k^PGL(q) の全称 Burnside 閉形式（任意の k ≥ 0・任意の素数冪 q・元の 3 型分類とサイクル長一様性による）と補対称性 N_k = N_{q+1−k}、K1538 の k=4 閉形式への specialize、k≥5 の PSL 分裂実測値"
kind: proposition
status: proved
topics: [group-theory, combinatorics, verification]
aliases: [w69, pgl-k-subset-burnside, mobius-cycle-structure, p0-avoid-line-k-family]
relations:
  - {type: extended_by, target: K1542, note: "w70/K1542 が PSL 側の全称 Burnside 閉形式（split は平方 λ で位数 | (q−1)/2・nonsplit は torus∩PSL で位数 | (q+1)/2・unipotent は全所属・位数 2 は q mod 4 で片方）と、本項が open として残した G_split（分裂軌道数）の全称閉形式を与えた。K1541 の有限 PSL 値 80 個（q ≤ 32 × k ≤ 6）は K1542 閉形式と全照合一致。"}
  - {type: extends, target: K1538, note: "K1538 定理 R・補題C・定理P4 の PGL 側個数を任意の k に拡張。k=4 は K1538 の出版閉形式（奇 char≠3 (q−5−2e)/6+1+e・char3 (q+3)/6・偶 (q−2+4e)/6）に specialize し 14 値機械一致。k=5,6 の PSL 分裂数（例: q=13 k=5 で PGL 3 + 2 分裂・q=25 k=6 で PGL 28 + 17 分裂）が初めて実測蓄積。定理 R の全単射は k 非依存に全称成立しているため、p0 避け直線上 k 点族の Γ-軌道数 = N^PSL_k(q)（各 q の値）が全 k で確定。"}
  - {type: related, target: K1540, note: "w68/K1540 の AGL(1,q) 版と対をなす: 単一方向族（p0 通過直線）は AGL(1,q) 帰着で全称閉形式化、p0 避け直線族は PGL(2,q) 帰着で全称閉形式化。差異の本体は不動点数（AGL: α≠1 で常に 1 個・PGL: 0/1/2 個の 3 型）で、f_split_d の C(2,i) 選択項と位数 2 の中心化群倍化（q(q±1)/2 類）が PGL 固有の構造。"}
artifacts:
  - {path: research/experiments/w69-pgl-k-subset-burnside-20261202/proof.md, role: proof, note: "全称証明: 補題1（Möbius 元の 3 型: unipotent fp=1・位数 p / split fp=2・位数 ord(λ) / nonsplit fp=0・位数 | q+1）、補題2（不動でない軌道長 = ord(g) の一様性: g^m の不動点数 ≤ 2 より m+f ≤ 2、m=2/f=0 の排除は [[0,α],[β,0]] 型だと g² = αβ·id になることによる）、補題3（元の計数: split/nonsplit の位数 d≥3 は q(q±1)φ(d)/2 個・位数 2 は中心化群倍化で q(q±1)/2 個・char 2 で半単純対合なし）、Burnside 閉形式、補対称性、k=2,3 の特化、PSL/Γ 接続の範囲明示。§7 に base.js Schreier-Sims の誤位数の発見記録（96 vs 120）。"}
  - {path: research/experiments/w69-pgl-k-subset-burnside-20261202/README.md, role: manifest, note: "主張と根拠の区別・数値表（k=2..8 × q≤81 閉形式）・PSL 分裂の実測例・検証範囲（全要素列挙 q≤32 × k=2..6）・SS 異常の監査フラグ・再現方法。"}
  - {path: research/experiments/w69-pgl-k-subset-burnside-20261202/w69.js, role: verifier, note: "PGL 全要素列挙（正準スケーリング一意化・|PGL| 一致・PSL 要素数一致）+ サイクル構造一様性の全要素直接検証 + 3 系统一致（閉形式 = 要素ごと Burnside = BFS センサス・PGL/PSL 両側）× k=2..6、q ∈ {2,3,4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32} 全 ALL PASS。生成元の群位数は closure BFS で厳密検証。"}
  - {path: research/experiments/w69-pgl-k-subset-burnside-20261202/outputs/w69_nk_pgl_table.txt, role: output, note: "閉形式 N_k^PGL(q) 表（k=2..8 × q∈{2,...,81}・BigInt・計数恒等式 1+(q²−1)+split+nonsplit = q(q²−1) の全 q 検証・補対称性検証）+ K1538 k=4 閉形式との 14 値一致。"}
  - {path: research/experiments/w69-pgl-k-subset-burnside-20261202/outputs/w69_q13.txt, role: output, note: "q=13 全要素列挙（2184 元・PSL 1092 元）× k=2..6: N^PGL = 1,1,3,3,5・N^PSL = 1,2,4,5,7（分裂 0,1,1,2,2）。w66 出版 PSL 値（k=2..4: 1,2,4）と一致。"}
  - {path: research/experiments/w69-pgl-k-subset-burnside-20261202/outputs/w69_q32.txt, role: output, note: "最大全要素列挙ケース（32736 元・char 2・PSL=PGL）: k=2..6 で 1,1,5,11,53。"}
---

## 命題・範囲

任意の素数冪 q と 0 ≤ k ≤ q+1 に対し、PGL(2,q) の P¹(F_q) 上の
k-部分集合軌道数は（p = 標数・φ = Euler 関数）

**N_k^PGL(q) = [ C(q+1,k) + (q²−1)·f_unip(k)
  + Σ_{d|q−1,d≥3} q(q+1)φ(d)/2·f_split_d(k) + [q奇]·q(q+1)/2·f_split_2(k)
  + Σ_{d|q+1,d≥3} q(q−1)φ(d)/2·f_non_d(k)   + [q奇]·q(q−1)/2·f_non_2(k) ]
  / (q(q²−1))**

- f_unip(k) = Σ_{i=0..1} C(1,i)·[p | k−i]·C(q/p, (k−i)/p)
- f_split_d(k) = Σ_{i=0..2} C(2,i)·[d | k−i]·C((q−1)/d, (k−i)/d)
- f_non_d(k) = [d | k]·C((q+1)/d, k/d)

さらに:

1. **補対称性**: N_k^PGL(q) = N_{q+1−k}^PGL(q)。
2. **特化**: N_2 = N_3 = 1（鋭い 3-推移性）。k = 4 は K1538 の
   出版閉形式（3 パリティ場合分け）に一致（14 値機械照合）。
3. **PSL（有限計算）**: N^PSL_k = N^PGL_k + 分裂軌道数（各 PGL 軌道は
   指数 2 により高々 2 分裂）。分裂の全称閉形式は主張しない
   （K1538 の G_split と同じ open）。q ≤ 32 × k ≤ 6 の正確な値を
   要素ごと Burnside + BFS で確定。
4. **Γ 接続**: K1538 定理 R（全称・k 非依存）により p0 避け直線上
   k 点族の Γ-軌道数 = N^PSL_k(q)。

## 現在の根拠と限界

- 証明は proof.md に全称記述。補題2（サイクル長一様性）は
  列挙全要素（q ≤ 32・10 万元以上）で直接機械検証済み。
- 有限検証: 閉形式 = 要素ごと Burnside = BFS の 3 系统一致
  （q ≤ 32 × k = 2..6）・w66 出版 PSL 値 26+1 個一致・
  K1538 k=4 閉形式 14 値一致。
- 表の q ≥ 37 行は閉形式のみ（計数恒等式・補対称性は全 q で検証済み）。
- N^PSL の全称閉形式（分裂の一般則）は K1542 で解消（全称・全 k・全 q・G_split 含む）。

## 監査フラグ（主張せず・次回課題）

- base.js 継承の schreierSimsOrder が小さい生成元組で誤位数を返す
  （q=5・[x↦x+1, x↦2x, x↦1/x] で 96・closure 真値 120・96 は 120 の
  約数でない）。w69 は closure BFS に置換。w67/w68 の結論は
  SS 非依存の検査（独立 AGL センサス・軌道サイズ恒等式・方向バランス）で
  全て整合するため影響なしと判断するが、SS の再監査を明示的に残す。

