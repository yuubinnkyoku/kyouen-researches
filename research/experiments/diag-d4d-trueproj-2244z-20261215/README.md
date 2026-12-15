# diag-d4d-trueproj-2244z-20261215 (K2472): D4d族奇数mの真射影on-setの独立全称機械証明 (D4D-TRUEPROJ) — u=1/m²領域のSturm符号チャート・case A/B二分法・全340面+内部

## スコープ

K2471（D4D-PROJ・diag-d4d-proj-2218z）は射影足をM=m²の記号多項式とし
Sturm根計数で on-set(p_F(m²))==W*_F（全284面・dim≥1）を機械証明し、
K2469(a)(c)を決着した。本kitは同じ真射影on-set定理を**独立な手法**
（u=1/m²領域のSturm符号チャート・Q(u)有理関数の足・候補殻）で再証明し、
**dim-0頂点56面と内部を含む全341対象**を扱い、さらに**case A/B二分法**
という構造同定を与える:

1. **独立相互検証**: 足を u=1/m² の有理関数（β=b₀+b₁u・j=κ・detG>0
   チャート認証）として導出し、26パターン制約・候補cmp・bounds証明書の
   全てを u∈(0,1/9] の符号チャートで分類。K2471（M領域・根計数・帯解析）
   とは実装・手法が完全に独立で、同じヒストグラム
   {1d:1:64, 1d:4:80, 2d:2:24, 2d:3:90, 3d:2:26}・dim-0 {5:40, 8:16}
   に到達（相互検証）。
2. **case A/B二分法（新規構造）**: 各面の足fについて26制約チャートで
   - **case A**（252面 = 56頂点+80辺+90四角+26 facet）: f∈V（違反なし）。
     0が弱大域argminで on-set = {0} ∪ T_F ∪ 同伴点。
     T_F = fで恒等的tightなパターン（== T(F)・face格子と照合）。
   - **case B**（88面 = 64辺+24三角形）: fがVの外。violated集合 V_F
     （|V_F|∈{1,2}・全m≥3でstrict違反・violTail）を持ち、
     **on-set = V_F（0を含まない）**。p0∈V_F は f−p0∈V₂₆
     （26 membershipチャートで機械証明・V=V₂₆はK2423 S1+S3引用）
     ゆえ弱大域argminでbeatされない。V_F内のペアは恒等的tie。
   - K2471のrelint分類（196面relint/88面非relint）と整合:
     dim≥1では case A ⟺ relint（case A ∩ dim≥1 = 196面）。
     dim-0は足=頂点∈∂Vで case A だがrelintではない。
3. **候補殻の健全性（新規正当化）**: tie w は f−w∈V̄（弱argmin）ゆえ
   VのT-facet制約から |j_w−j_f(u)|≤1 for ALL u、かつ
   |β_f(u)−b|²≤Bf（box+証明書チャート）⟹ 有限殻が全奇数m≥3を一括被覆。
   殻は非パターン同伴点も自然に発見: **dim-0 iso頂点のon-set 8点目**
   w*=((1,1,1),1)型（K2423 S5の非relevant同伴点・恒等的tie）が
   殻から発見され、hist {5:40, 8:16} の8が構造的に導出される。
   dim≥1では同伴点なし（殻の全候補走査で機械確認）。

## 証明構造（Part P）

- **P1**: prefix整合（先頭49,530 bytes == K2469出版kit・sha256照合）。
- **P2**: Sturm規約ユニットテスト（(x,y]根計数・b19-strip・flip符号・
  msInInterval境界）。
- **P3**: 全340面の足導出（footOfFace: Cramer・Q(u)有理関数・
  detG>0 on (0,1/9] チャート認証）と26制約チャート。
  分類は全て**正確評価**（各奇数mでppEval(poly,1/m²)を直接テスト）:
  gapとroot区間は(0,1/9]を(lo,hi]ブロックで分割被覆し、最初のgap
  (0,hi]は無限尾（大きいm）で violTail/beatsTail フラグ化。
  root区間内の 1/m² は実際には根でない場合があるため正確テスト必須。
- **P4**: on-set決定。case Bは26 membershipチャート（f−p0のviolation
  ≡ constraintPoly(foot,p) − (2b·q.b + 2u·c·q.c)/2·detG ≤ 0）で
  f−p0∈V₂₆を認証。Bf・β-box・j-rangeは証明書チャート（GE0/LE0）で
  全m被覆を認証してから候補殻を列挙（gap2(b)≤Bf・パリティ付き・
  anchor除外）。tieはident（恒等）または正確評価、beatは例外記録。
- **P5**: hist照合（12値census・pins-trueproj.json・case分割252/88）。
- **P6**: m∈{3,25}のwindow完全走査（独立実装・onset/trueHullCenter）で
  341対象×2のon-setが予測集合と**集合単位で**一致・dist²・tight・
  有理足==ambient LS中心（footOfFace独立検証・4成分一致）。

## 結果

- **346 checks failures=0**（D4DTRUEPROJ_OK）。
- hist（dim≥1）= {1d:1:64, 1d:4:80, 2d:2:24, 2d:3:90, 3d:2:26}・
  dim-0 = {5:40, 8:16}（12値census・K2471・K2469出版pinと同一値）。
- case A 252 / case B 88（B_viol1=64 辺・B_viol2=24 三角形）。
- exceptional=0・beats=0・全bounds認証済み。
- 3回実行stdout byte-identical・log.json決定論的。

## スコープの区別（エピステミック）

- **全称機械証明**: 全341対象（340面+内部）のon-set決定（case A/B）・
  case Bのf−p0∈V₂₆ membership・Bf/box/j-range証明書・候補殻の完全被覆・
  tie/beat/tightAtの正確評価・hist・12値census照合。
- **引用（既証明）**: V=V₂₆（K2423 D4D-ODD-SYM S1+S3・status: proved）。
  本kitの殻の正当化（f−w∈V̄ ⟹ |j_w−j_f|≤1 はVのT-facet制約）と
  no-beats（f−p0∈V̄ ⟹ p0は弱argmin）はV=V₂₆の上に構築。
- **標準理論（証明文）**: 弱argminのon-set=window tie（beatなし時）・
  tie ⟹ f−w∈V̄（閉胞=弱argmin集合）・射影の一意性（LS中心の基底非依存）。
- **有限census（相互検証）**: m∈{3..25}奇数12値・m∈{3,25}集合単位。
- 11×11空盤はUNKNOWN（不変）・verdicts不消費・check.py/build.py未実行
  （repo checkoutなし・fast-lane慣例・開示）。PC到達不可（scheduled task）。

## 実装上の注意（今回のデバッグで確定した点）

- `classifyLE0/GE0`は符号チャートだけに頼ると、root区間内の1/m²（実際は
  根でない）をtightと誤分類し、また全て数値のviol配列で「有限例外」と
  「全称違反」を区別できなくなる。**正確評価+尾フラグ**が必須。
- FracにvalueOfがないためNumber(Frac)はNaN。floor/ceilはBigInt剰余で
  正確化（flrF/ceiF）・√上界は整数kでF(k²)≥Bfを正確検証（sqrtUp）。
- case Bのペアtieを事前pushすると殻が同一点を再発見して二重計上される。
  事前チェック（ident照合）と殻の発見は分離する。
- P6の予測集合構築はベクトルの配列（[[0,0,0,0]].concat(...)）でなければ
  ならない（ベクトルをフラット化しない）。
- 有理足とambient LS中心の比較は座標変換（fromBT・τ=j/m）を挟む。

## ファイル

- scripts/d4d_trueproj.js: 検証kit本体（K2469 base 49,530 bytes verbatim +
  Part P・87,999 bytes）
- scripts/pins.json, scripts/pins-trueproj.json: K2469出版pin（無変更）
- output/log.json: 正本（80,560 bytes・3回byte-identical）+ run{1,2,3}.{log,err}
- MANIFEST-sha256: sha256 manifest
