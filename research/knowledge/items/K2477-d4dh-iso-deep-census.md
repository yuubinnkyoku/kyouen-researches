---
id: K2477
title: "D4dH変種の深層独立census相互検証 (D4DH-ISO-DEEP): φ=H4/2（Hadamard・直交対合）は ambient スケールで φ(Λ^H_m)=Λ^T_m（全m≥2）を満たし、witness恒等式 φ(g1)=m·t1−2·t2−2·t3−t4・φ(g2)=t3・φ(g3)=t4・φ(g4)=t2・φ(g5)=t1 がm記号層（係数比較+deg2消滅）と20値評価層の双方で機械検証される（K2475のCramer輸送に対する第2独立実装）。さらにD4dH_m=⟨(m,−m,0,0),(0,m,−m,0),(0,0,m,−m),(0,0,m,m),(1,1,1,1)⟩=B_H（det=2m³）の全census量（rel・f-vector・facet_sizes・rho²・minNorm²・detGram・重心on-set・ach・Delaunay胞型）を偶数m∈{2..20}+奇数m∈{3..21}の20値で移送に頼らず直接再計算し、K2423/K2427/K2469からの移送予測と全項目一致（偶数 rel=8・f=(16,32,24,8)・rho²=(3m²+4)/4m²・onset {2:8,4:24,8:32,16:16}・cells {16,32,24,8:16}／奇数 rel=26・f=(56,144,114,26)・rho²=(3m²+1)/4m²・onset {2:26,3:114,4:144,5:40,8:16}・cells {5,10,10,5:40,8,24,32,16:16}）。出版D4D-ALLM pin（m∈{2,4,8,3,9}）全項目一致・φ-pin（出版D4d rel→φ→出版D4dH rel・5値集合等式）・minNorm²=4の2-case全称証明（m²[(b−c)²+(c−d)²+d²]≥4 else 4a²≥4）。Delaunay胞型はconv(S)の境界f-vectorを超平面列挙（4D外積法線・片面判定・法線rankによる面抽出）で組合せ的に確定。3,866 checks failures=0・3回byte-identical"
kind: proposition
status: proved
topics: [geometry, variants, verification, lattices]
aliases: [D4DH-ISO-DEEP, D4DH-CENSUS-20, D4DH-HADAMARD-WITNESS, D4DH-DELAUNAY-FVECTOR]
relations:
  - {type: verifies, target: K2475, note: "D4DH-ISOM（T=H/2格子同値・全m）の独立相互検証。差分: (1) K2475はtrue scale（𝟙/m）でCramer輸送係数、本kitはambientスケール（m倍）でwitness恒等式をm記号線形結合として機械検証（記号層の係数比較+20値評価層・deg2成分の消滅確認）という別形式の第2実装。(2) K2475が「census量は再計算せず移送で確定・計量スポットチェックのみ」とした部分を、本kitはrel・f-vector・facet_sizes・rho²・onset・ach・cellsの全census量を20値で直接再計算して移送予測と全一致を確認（K2471/K2472/K2473の3独立実装と同型の相互検証構造）。両kitの同型主張はスケールmを除き同一命题"}
  - {type: verifies, target: K2466, note: "D4D-ALLM出版D4dH census（m∈{2,4,8,3,9}）の全pin（basis相互メンバーシップ・detGram・minNorm²・f-vector・facet_sizes・relevant_set・rho²・ach・onset_hist・cell_types）と本kitの独立ambient censusが全一致。φ-pin: φ（=H4/2）が出版D4d_m rel keysを出版D4dH_m rel keysへ写す（5値・集合等式・手計算φ-pinの機械確定）。cstar_*系フィールドは再検証せず（開示）"}
  - {type: related, target: K2423, note: "K2423の奇数m全称構造（rel=26・rho²・on-set）のD4dHへの移送予測（K2475帰結）を、D4dH_mの直接census（奇数m∈{3..21}・10値）で全項目確認。移送予測と独立計算の二重確認"}
  - {type: related, target: K2427, note: "K2427の偶数m全称構造（rel=8・f=(16,32,24,8)・relint spectrum・胞型）のD4dHへの移送予測（K2475帰結）を、D4dH_mの直接census（偶数m∈{2..20}・10値）で全項目確認"}
  - {type: related, target: K2469, note: "重心relint規約（c_F=面の頂点平均・on-set=窓argmin）によるface on-setヒストグラム {1d:4,2d:3,3d:2}+頂点{5,8}/{16} がD4dH側20値でも再現（移送予測と一致）"}
artifacts:
  - {path: research/experiments/diag-d4dh-iso-2315z-20261215/scripts/d4dh_iso.js, role: verifier, note: "D4DH-ISO深層検証kit（純JS・依存なし・決定論的・BigInt/Frac・float不使用・自己sha256）。Part H（φ直交+対合+det4/adj4 self-test）・Part I（witness恒等式: 記号層+20値評価層）・Part B（B_H基底9恒等式+det=2m³）・Part N（minNorm²=4の2-case+box検証+per-m窓最小）・Part R（20値独立ambient census: 窓|W|²≤4m²・coset criterion relevant・C(rel,4) Cramer頂点・rank3辺・rank2 2-face・超平面列挙による境界f-vector胞型分類・重心on-set・Euler）・Part P（φ-pin+出版pin全照合+basis相互メンバーシップ）。3,866 checks failures=0・3回byte-identical・約1.5秒"}
  - {path: research/experiments/diag-d4dh-iso-2315z-20261215/output/d4dhiso-log.json, role: data, note: "正本（18,505 bytes・3回byte-identical・sha256 bc27c53b…・20値census完全データ+isometry witness記録+minNorm²全称証明記録）"}
  - {path: research/experiments/diag-d4dh-iso-2315z-20261215/output/run1.log, role: data, note: "実行stdout（3回byte-identical・sha256 7c064a16…・stderrは環境由来node警告のみ・PIDはrunごとに異なる）"}
  - {path: research/experiments/diag-d4dh-iso-2315z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest（script・log.json・run{1,2,3}.{log,err}）"}
---

# D4dH変種の深層独立census相互検証 (D4DH-ISO-DEEP)

## 命題

K2475（D4DH-ISOM）が確定した「Hadamard変換による D4dH_m ≅ D4d_m（全m）」
について、本itemは2層の独立検証を機械実装する:

1. **同型の第2独立実装（witness形式）**: φ = H4/2（H4は4次正規
   Hadamard・直交対合）は ambient スケールの格子に対して
   **φ(Λ^H_m) = Λ^T_m（全m≥2）** を満たす。ここで
   Λ^H_m = ⟨(m,−m,0,0),(0,m,−m,0),(0,0,m,−m),(0,0,m,m),(1,1,1,1)⟩
   = B_H = ⟨(1,1,1,1),(0,m,−m,0),(0,0,m,−m),(0,0,0,2m)⟩（det=2m³）、
   Λ^T_m = ⟨(2,0,0,0),(m,−m,0,0),(0,m,−m,0),(0,0,m,−m)⟩（T座標D4d_m）。
   witness恒等式 φ(g1)=m·t1−2·t2−2·t3−t4・φ(g2)=t3・φ(g3)=t4・
   φ(g4)=t2・φ(g5)=t1 は (a) m記号層: 各成分がm線形形式の係数比較で
   成立しdeg2成分が消滅、(b) 評価層: 20値すべてで整数ベクトル等式、
   の双方で機械検証される（両方向包含で格子等式）。
2. **census量の直接再計算**: D4dH_m の rel集合・f-vector・facet_sizes・
   rho²・minNorm²・detGram・重心on-setヒストグラム・ach・Delaunay胞型を
   偶数m∈{2..20}・奇数m∈{3..21}の20値で独立ambient censusにより
   直接計算し、K2423/K2427/K2469からの移送予測（K2475帰結）と全一致。

## census結果（20値・全項目・移送予測と一致）

- **偶数m**: rel=8・f=(16,32,24,8)・facet_sizes {8:8}・
  rho²_Λ=(3m²+4)/4（true scale (3m²+4)/4m²）・
  onset {facet 2:8, face2 4:24, edge 8:32, vertex 16:16}・ach [2,4,8,16]・
  cells {16,32,24,8:16}。
- **奇数m**: rel=26・f=(56,144,114,26)・facet_sizes {8:14,12:12}・
  rho²_Λ=(3m²+1)/4・onset {facet 2:26, face2 3:114, edge 4:144,
  vertex 5:40,8:16}・ach [2,3,4,5,8]・cells {5,10,10,5:40,8,24,32,16:16}。
- 全値: minNorm²=4（ambient）=4/m²（true）・detGram=4/m²・Euler 0。
- 出版D4D-ALLM pin（m∈{2,4,8,3,9}）全項目一致・φ-pin 5値集合等式。
- m∈{5,6,7,10,11,12,13,14,15,16,17,18,19,20,21}の15値は
  D4dH側の新規直接censusデータ（いずれも移送予測と一致）。

## 方法論的な新規寄与

- **Delaunay胞型の組合せ的確定**: conv(S(v)) の境界f-vectorを超平面列挙で
  直接計算する（4点部分集合の4D外積による整数法線・片面判定・
  tight集合dedupe・頂点=incident facet法線のrank4・辺=共通facet法線rank3・
  2-face=facet対rank2+共通tight点のaffine rank2・Euler検証）。
  これにより '16,32,24,8'（4-cube型）・'8,24,32,16'（cross型）・
  '5,10,10,5'（単体）を、符号和や対称性の前提なしに組合せ論的に確定
  （開発中に判明した教訓: 反対ペア代表の符号和は4-cubeの線形像の
  正しい判定法ではない。境界f-vectorは全胞型に効く一般解法）。
- **minNorm²(Λ^H_m)=4 の全称2-case証明**: v=a·𝟙+m·(b,c,d,e)（D4要素）
  について (b,c,d)≠0 なら m²[(b−c)²+(c−d)²+d²]≥m²≥4、
  そうでなければ 4a²≥4（a≠0）。3変数和の平方の消滅⟺全零はbox検証。
  per-m窓最小値=4も20値で確認。

## エピステミックな位置づけ

- K2475の全称性の根拠は恒等式（m非依存）にあり、本kitの20値censusは
  独立有限相互検証。census量のD4dH全称確定自体はK2475の輸送で完了済みで、
  本itemはそれを直接計算で二重確認する（K2471/K2472/K2473と同型の
  3独立実装構造のD4dH版: K2475=輸送実装、本kit=直接census実装）。
- D4dH censusのcstar_*系フィールドは本kitでは再検証しない
  （D4D-ALLM出版値のまま・開示）。
- 11×11空盤はUNKNOWN（不変）・verdicts不消費・check.py/build.pyは
  統合時に実行（本セッションはPC到達不可のため未実行）。
