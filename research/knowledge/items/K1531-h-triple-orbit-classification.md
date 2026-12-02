---
id: K1531
title: "H=p0^⊥ に含まれる三点集合の G0 軌道の完全分類: 族辞書（方向重複度・p0 所属・共線性でちょうど6族・w57 精製キーと1:1）と、全族の軌道数・軌道サイズ・安定化群位数の閉形式。F1=K1530 定理B（高さ不変量 I）、F2/F3/F4=単一軌道（標準形 {(e0,0),(e2,0),(e2,1)}・{p0,(e0,0),(e2,0)}・{p0,(e0,0),(e0,1)}）、F5=p0 通過直線上は高さ差の調和比 ρ∈F_q∖{0,1} の S3(アンハーモニック)類と軌道が全単射（Burnside 閉形式 N(q)=((q−2)+3[odd]+2n3)/6・n3=#{ρ:ρ²−ρ+1=0}・|Stab|=6q³/|C|）、F6=p0 避け直線上は PSL(2,q) の P¹ 3点部分集合（q≡1 mod 4 でちょうど2軌道・分離不変量 χ(det積)・|Stab|=12q、他は単一軌道・|Stab|=6q）"
kind: theorem
status: proved
topics: [geometry, group-theory, verification]
aliases: [w58, h-triple-classification, anharmonic-ratio, vandermonde-character]
relations:
  - {type: extends, target: K1530, note: "次候補 (a)（残る分裂族の完全分類）のうち H 内三点全般を閉じた。K1530 の H 族（定理B・F1）を退化・共線ケースまで含む6族辞書に拡張し、三点センサスの残る H 内クラスの軌道構造をすべて全称決定。H 内に留まらない分裂族（H 外点を含む族）は引き続き open。"}
  - {type: extends, target: K1507, note: "ペア軌道分類（K1507/K1511/K1516）の三点版のうち H 内を完全に決定。F6 は PSL(2,q) の P¹ 無秩序3点への作用（q≡1 mod 4 のみ2軌道）という古典的帰結に帰着し、F5 は AGL(1,q) の F_q 無秩序3点への作用のアンハーモニック類に帰着。"}
  - {type: extends, target: K1511, note: "G0=P0・基本式 g=l_Mκ(u,x3)・H 上誘導作用 (v,h)↦(Mv,h+u·v) を全面利用。"}
  - {type: extended_by, target: K1532, note: "K1532 が次候補 (a) のうち外部点ちょうど1個の三点族（E1）と外部ペアを完全決定。nExt=0（本項）と nExt=1（K1532）で三点分類の前半が確定。nExt∈{2,3} は open。"}
  - {type: extended_by, target: K1536, note: "K1536 が四点ランク上げ（次候補 (b)）のうち H 内（nExt=0）を有限 q∈{2,3,4,5,7,8,9}（非素体 GF(4)/GF(8)/GF(9) 含む）で完全センサス。部分三点の本項クラス多重集合からなる sieve は purity 検証済み軌道不変量。part22 軌道数予想（奇 (q−1)/2・偶 q−1）と q=8 part4 特別軌道を含む。q≥4 の residual splits と H 外点 4 点族は open。"}
artifacts:
  - {path: research/experiments/w58-h-triple-classification-20261202/w58-PROOF.md, role: proof, note: "全称証明（全標数・全素数冪 q）: 族辞書と計数、F2/F3/F4 標準形の一意化、F5 の Stab(ℓ)≅AGL(1,q) 解析と Burnside、F6 の Stab(m₀)≅PSL(2,q) 解析と χ(−1) による軌道数分岐"}
  - {path: research/experiments/w58-h-triple-classification-20261202/w58.js, role: verifier, note: "H 内三点全列挙 → 6族分割 → G0 生成元による全数軌道分解 → 予測照合（族サイズ・軌道数・サイズ・|Stab| 整合・F5 クラス⟺軌道全単射・F6 χ(D)⟺軌道全単射・Burnside 閉形式）。q∈{2,3,4,5,7,8,9,11,13} 全 ALL PASS"}
  - {path: research/experiments/w58-h-triple-classification-20261202/README.md, role: manifest, note: "主張と根拠の区別・再現方法・慣例的開示"}
  - {path: research/experiments/w58-h-triple-classification-20261202/outputs/w58_q13.txt, role: output, note: "最大検証: H 三点 1,003,863 個・F1 6軌道×123,032・F5 3クラス（|C|=6,3,2・|Stab|=2197,4394,6591）・F6 2軌道×30,758（|Stab|=156=12q）・約2秒"}
  - {path: research/experiments/w58-h-triple-classification-20261202/outputs/w58_q9.txt, role: output, note: "拡大体かつ q≡1 mod 4: F6 2軌道（χ(−1)=+1 は整数 q mod 4 で決まる）・F5 2軌道（char 3 で n3=1）"}
---

## 命題・範囲

K1505/K1507/K1511/K1516/K1530 と同一設定（V=F_q⁴、交代形式 B、p0=e3、
H=p0^⊥、G0={g∈Sp(4,q): gp0=p0}、|G0|=q⁴(q²−1)）。対象は「H に含まれる
互いに異なる3射影点の無秩序集合」。全標数・全素数冪 q。

**定理（完全分類）**: H 内三点は方向重複度・p0 所属・共線性でちょうど6族
F1..F6 に分かれ（辞書は w57 精製キーと1:1・下表）、各族の G0 軌道分解は:

| 族 | キー | 族サイズ | 軌道数 | 軌道サイズ | \|Stab\| |
|----|------|---------|--------|-----------|---------|
| F1 | NL\|P2;P2;P2\|p0m0p0s1\|r1:alz:p0 | C(q+1,3)q²(q−1) | (q−1)/2 奇 / q−1 偶 | 2C(q+1,3)q² / C(q+1,3)q² | 3q / 6q |
| F2 | NL\|P2;P2;P3\|p0m0p0s1\|r1:alz:p0 | (q+1)C(q,2)q² | 1 | — | 2q |
| F3 | NL\|P2;P3;P3\|p0m1p0s1\|r1:alz:p0 | q³(q+1)/2 | 1 | — | 2q(q−1) |
| F4 | L\|P3;P3;P3\|p0m1p0s1\|rL | (q+1)q(q−1)/2 | 1 | — | 2q³ |
| F5 | L\|P3;P3;P3\|p0m0p0s1\|rL | (q+1)C(q,3) | N(q) | (q+1)q(q−1)\|C\|/6 | 6q³/\|C\| |
| F6 | L\|P2;P2;P2\|p0m0p0s1\|r0 | q²C(q+1,3) | 2 (q≡1 mod 4) / 1 | q³(q²−1)/12 or /6 | 12q / 6q |

- F1 は K1530 定理B の再述（高さ不変量 I ∈ F_q*/{±}）。
- F2/F3/F4 は標準形の一意化により単一軌道。
- F5: 軌道 ⟺ 高さ差の調和比 ρ=(h3−h1)/(h2−h1) の S3（アンハーモニック）
  類 C ⊂ F_q∖{0,1}。軌道数は Burnside 閉形式
  **N(q) = ((q−2)+3[char odd]+2·n3)/6**（n3=#{ρ∈F_q∖{0,1}: ρ²−ρ+1=0}）。
- F6: 軌道 ⟺ PSL(2,q) の P¹(F_q) 無秩序3点集合への作用の軌道。
  奇 q かつ **q ≡ 1 (mod 4)** のときちょうど2軌道で、分離不変量は
  任意リフトの D = det(v1,v2)det(v2,v3)det(v3,v1) の平方剰余文字 χ(D)
  （SL 不変・平方倍不変・χ(−1)=+1 により無秩序 well-defined）。
  それ以外（q 偶数・q≡3 mod 4）は単一軌道（並べ替えが順序付き類を割るため）。

## 現在の根拠と限界

- 証明: w58-PROOF.md（全称・全標数・成分比較と標準形計算）。
- 機械検証: w58.js が q∈{2,3,4,5,7,8,9,11,13}（素体・GF(4)(8)・GF(9)(27 の
  うち 9)・偶奇・q mod 4 両方・char 3 を含む9値）で H 内三点を全数軌道分解し、
  族サイズ・軌道数・軌道サイズ・|Stab| 整合性・F5 の「クラス⟺軌道」全単射・
  F6 の「χ(D)⟺軌道」全単射・Burnside 閉形式をすべて照合 ALL PASS。
- クロス検証: q=3/4/5 の w57 出版 census の H 内6クラスの計数・安定化群位数
  と完全一致。
- 有限確認は q≤13（q=16 は sandbox メモリ上限で OOM-kill・未実施）。
  全称主張の根拠は証明側にある。

## 限界・開示

- H に留まらない一般三点の分裂族（H 外点を含む族・p0∉span の族）は
  本項では扱わない（K1530 次候補の残りとして open）。
- check.py/build.py は sandbox に repo 全体が無く未実行（K1525/K1527/K1528/
  K1530 と同じ慣例的開示）。
- 標準11×11空盤・19 roots・二石root {60,27}・第三手 {100,108}・全closure class
  は全時点 UNKNOWN・verdict 不消費・本項は k-chain 測定なし（新規 WIN/LOSS
  行なし）・WIN 行裁定は chain owner 待ち。

## 次候補

- (a) H 外点を含む三点族（p0∉span・radical ∉ H の族）の不変量と完全分類。
  F6 の χ(D)・F5 のアンハーモニック比が H 内で閉じたのは「Stab(line) の
  作用が古典群（AGL/PSL）に帰着」したためで、H 外点が混ざると
  Stab(r)^⊥ 構造（S = r^⊥・Stab(r) の S 内作用）が新しい局面を与える。
- (b) 四点（quadruple）へのランク上げ（F5/F6 の不変量の4点版）。
- (c) K1504 §5 の n_i 表への三点軌道計数の接続。
