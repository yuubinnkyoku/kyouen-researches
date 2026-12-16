# diag-d4dh-iso-2315z-20261215 (K2477): D4dH変種の深層独立census相互検証 (D4DH-ISO-DEEP) — φ=H4/2 同型の第2独立実装（ambient整数座標・witness恒等式のm記号検証）+ D4dH_m の全census量を20値で直接再計算し移送予測と全一致 + 出版D4D-ALLM pin全照合

## スコープ

K2475（d4dh-isom-2306z・並走レーン）は Hadamard変換 T=H/2 による格子同値
T(D4dH_m)=D4d_m（全m≥2）を輸送係数ベースで機械証明し、K2423(e)/K2427(c)を
決着した。ただし同kitは「f-vector/rel/rho²等のcensus量は再計算せず移送で
確定」（計量スポットチェックのみ）とした。本kitはその補完的相互検証として、

1. **同型の第2独立実装**: φ = H4/2 を ambient 整数座標（true scaleでなく
   格子そのもの）に作用させ、5生成元の像をT座標D4d_m基底の
   m記号付き線形結合で表す witness 恒等式
   φ(g1)=m·t1−2·t2−2·t3−t4, φ(g2)=t3, φ(g3)=t4, φ(g4)=t2, φ(g5)=t1
   を (a) mに関する記号層（係数比較・deg2成分の消滅）と (b) 20値での
   整数評価層の両方で機械検証。両方向包含で φ(Λ^H_m)=Λ^T_m（全m）。
2. **D4dH_m の全census量を直接再計算**（移送に頼らない）:
   rel集合・f-vector・facet_sizes・rho²・minNorm²・detGram・
   重心on-setヒストグラム（K2469規約）・ach・Delaunay胞型を
   偶数m∈{2..20}・奇数m∈{3..21}の20値で独立ambient censusにより計算し、
   K2423/K2427/K2469からの移送予測と全項目一致。
3. **出版pin全照合**: D4D-ALLM kit（diag-d4d-allm-1945z）の出版
   D4dH census（m∈{2,4,8,3,9}・basis/detGram/minNorm²/f-vector/
   facet_sizes/relevant_set/rho²/ach/onset_hist/cell_types）と全一致、
   および φ が出版 D4d_m rel集合を出版 D4dH_m rel集合へ写すこと
   （φ-pin・5値・集合等式）を機械検証。
4. **minNorm²(Λ^H_m)=4 の全称2-case証明**:
   (b,c,d)≠0 → m²[(b−c)²+(c−d)²+d²]≥m²≥4、else 4a²≥4。
   和の3乗の消滅⟺全零をbox検証、per-m窓最小値=4も確認。

**3,866 checks failures=0・3回実行byte-identical（stdout・log.jsonとも）・約1.5秒。**

## 定式化（K2475との差分）

- K2475: true scale（𝟙/m等の有理座標）で D4dH_m = Z-span{𝟙/m,(0,1,−1,0),
  (0,0,1,−1),(0,0,0,2)}、T=H/2、輸送はCramer整数係数。
- 本kit: ambient スケール（K2475のm倍）で Λ^H_m = m·D4+Z·𝟙 =
  ⟨(m,−m,0,0),(0,m,−m,0),(0,0,m,−m),(0,0,m,m),(1,1,1,1)⟩ =
  B_H = ⟨𝟙,(0,m,−m,0),(0,0,m,−m),(0,0,0,2m)⟩（det=2m³・Part Bで
  9恒等式+detを機械検証）、Λ^T_m = ⟨(2,0,0,0),(m,−m,0,0),(0,m,−m,0),
  (0,0,m,−m)⟩。φ=H4/2（H4は4次正規Hadamard）。両者はスケールmを除き
  同一の同型で、witnessの形が異なる（m記号線形結合 vs Cramer輸送係数）。
  K2475の構造同定 D4dH_m=(D4∩{x₁=0})+Z𝟙/m は本kitの窓パラメータ化
  (0,b,c−b,2d−c)·m+a·𝟙（x+y+z偶）と一致。

## kitの構成（d4dh_iso.js・純JS・依存なし・決定論的・BigInt/Frac・float不使用）

- **Part H**: H4·H4ᵀ=4I・H4·H4=4I（φ直交+involution・32 checks）+
  det4/adj4 self-test（M·adj(M)=det(M)·I）。
- **Part I**: witness恒等式の記号層（m線形形式の係数比較・deg2消滅・20成分）
  + 評価層（20値×5生成元×4成分=400整数ベクトル等式）。
- **Part B**: B_H基底と5生成元の相互移送（9恒等式）・det(B_H)=2m³（20値）。
- **Part N**: minNorm²=4の2-case証明（box検証）+per-m窓最小値。
- **Part R**: 20値の独立ambient census。窓 |W|²≤4m²（on-set・胞の
  距離上限2ρから正当化・ρ²_Λ=(3m²+4)/4m²偶数・(3m²+1)/4m²奇数）。
  relevant判定はcoset criterion（v relevant ⟺ v·u+|u|²>0 ∀u∈L,
  0<|u|²<|v|²）。Voronoi頂点はC(rel,4)のCramer厳密解（adj4・整数）の
  feasibility+tight記録・gcd正規化でdedupe。辺は頂点対のtight共通部分の
  rank=3（BigInt掃き出し・厳密）。2-faceはrel対rank2+tight頂点のaffine
  rank2（頂点集合でdedupe）。facetはrel。重心on-setは窓argmin（BigInt）。
  **Delaunay胞型はconv(S)の境界f-vectorを超平面列挙で直接計算**
  （4点部分集合の4D外積で法線・片面判定・tight集合dedupe・
  頂点=incident facet法線rank4・辺=共通facet法線rank3・
  2-face=facet対rank2+共通tight affine rank2・Euler検証）。
  これにより胞型 '16,32,24,8'（4-cube型）・'8,24,32,16'（cross型）・
  '5,10,10,5'（単体）を符号和によらず組合せ的に確定。
- **Part P**: φ-pin（出版D4d_m rel keys →φ→ 出版D4dH_m rel keys・5値集合等式）
  + 出版D4dH pin全項目照合（rel_set・rel_count・f_vector・facet_sizes・
  rho2・minNorm2・detGram・ach・onset_hist・cell_types）+
  出版basisとB_Hの相互メンバーシップ（Cramer厳密解）・det一致。

## 結果（全20値・全項目・移送予測と一致）

- 偶数m（2..20）: rel=8・f=(16,32,24,8)・facet_sizes {8:8}・
  rho²_Λ=(3m²+4)/4（true scale (3m²+4)/4m²）・
  onset {facet 2:8, face2 4:24, edge 8:32, vertex 16:16}・
  ach [2,4,8,16]・cells {16,32,24,8:16}。
- 奇数m（3..21）: rel=26・f=(56,144,114,26)・facet_sizes {8:14,12:12}・
  rho²_Λ=(3m²+1)/4・onset {facet 2:26, face2 3:114, edge 4:144,
  vertex 5:40,8:16}・ach [2,3,4,5,8]・cells {5,10,10,5:40, 8,24,32,16:16}。
- minNorm²=4（ambient）=4/m²（true）・detGram=4/m²・Euler 0・全値。
- 出版5値pin（D4D-ALLM）・φ-pin全一致。m∈{6,10,12,14,16,18,20,5,7,11,13,
  15,17,19,21}の15値はD4dH側の新規直接census（移送予測と一致）。

## エピステミックな位置づけ

- K2475の全称性の根拠（m非依存の整数/有理恒等式）に対し、本kitは
  (1) witnessの別形式による同型の独立機械証明、(2) census量の移送予測を
  直接再計算で全値確認、の2層で相互検証する。D4dHのcensus量そのものは
  K2475の輸送で既に全称確定しており、本kitの直接計算は独立確認
  （K2471/K2472/K2473の3独立実装と同型の相互検証構造）。
- D4dH censusのcstar_*系フィールドは本kitでは再検証しない
  （D4D-ALLM出版値のまま・開示）。
- 11×11空盤はUNKNOWN（不変）・verdicts不消費・check.py/build.py未実行
  （PC到達不可のため・統合時に実行）。

## 実行

```sh
node scripts/d4dh_iso.js output/d4dhiso-log.json
```

出力: log.json（正本・18,505 bytes・sha256 bc27c53b…）+ stdout
（3回byte-identical・sha256 7c064a16…）。stderrは環境由来のnode警告のみ
（PID入り・runごとに異なる）。
