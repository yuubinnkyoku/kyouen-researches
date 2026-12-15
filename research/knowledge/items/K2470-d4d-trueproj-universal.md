---
id: K2470
title: "D4d族奇数mの真射影on-setの独立全称機械証明 (D4D-TRUEPROJ): u=1/m²領域のSturm符号チャート（Q(u)有理関数の足・正確評価+尾フラグ分類）で全341対象（340面+内部）のon-setを決定。case A/B二分法: case A（252面・足∈V）はon-set={0}∪T_F∪同伴点・case B（88面=64辺+24三角形・足がVの外・violated集合V_F）はon-set=V_F（0を含まない）で、no-beatsはf−p0∈V₂₆の26 membershipチャート（V=V₂₆はK2423 S1+S3引用）で機械証明。候補殻はtie wのf−w∈V̄からT-facet制約|j_w−j_f(u)|≤1とgap2(b)≤Bf（box+証明書チャート）で全奇数m≥3を一括被覆し、dim-0 iso頂点の非パターン同伴点w*（K2423 S5）を自然に発見。hist {1d:1:64,1d:4:80,2d:2:24,2d:3:90,3d:2:26}・dim-0 {5:40,8:16}がK2471（M領域・根計数・独立実装）と同一値で相互検証。346 checks failures=0・3回byte-identical"
kind: proposition
status: proved
topics: [geometry, variants, verification, lattices]
aliases: [D4D-TRUEPROJ, D4D-TRUE-PROJECTION-ONSET-INDEPENDENT, D4D-CASE-AB-DICHOTOMY, D4D-CANDIDATE-SHELL-TFACET]
relations:
  - {type: verifies, target: K2471, note: "K2471（D4D-PROJ）の on-set(p_F(m²))==W*_F for ALL odd m≥3（全284面・dim≥1）を独立実装で相互検証。手法の違い: K2471は足をM=m²の記号多項式P/(2Δ)としSturm根計数+帯解析（半径補題ρ²≤7/9・S∞≤0・拡大極限帯・候補5334件排除）で証明。本itemは足をu=1/m²のQ(u)有理関数（β=b₀+b₁u・j=κ・detG>0チャート認証）とし、(0,1/9]をgap+root区間の(lo,hi]ブロックで分割して各奇数mで正確評価（ppEval(poly,1/m²)直接テスト・最初のgap(0,hi]は無限尾でviolTail/beatsTailフラグ化）、on-setはcase A/B二分法+候補殻（T-facet正当化）で決定。両者は同じヒストグラム{1d:1:64,1d:4:80,2d:2:24,2d:3:90,3d:2:26}に到達し、dim-0 {5:40,8:16}（本itemはdim-0も真射影規約で包含）もK2469 U3と一致。実装・領域・証明構造が完全に独立した相互検証"}
  - {type: extends, target: K2471, note: "K2471が扱わなかった構造的同定を追加: (1) case A/B二分法 — case A（252面=56頂点+80辺+90四角+26 facet）は足f∈V（26制約チャートで違反なし）でon-set={0}∪T_F∪同伴点（T_F=fで恒等的tightなパターン==T(F)・face格子と照合）。case B（88面=64辺+24三角形）は足がVの外でviolated集合V_F（|V_F|∈{1,2}・violTail）を持ちon-set=V_F（0はstrict違反でon-set外）。dim≥1ではcase A⟺relint（case A∩dim≥1=196面=K2471のrelint分類と一致）・dim-0は足=頂点∈∂Vでcase Aだがrelintでない、というK2471のrelint分類との整合関係も確定。(2) case Bのno-beats補題の構造 — f−p0∈V₂₆を26 membershipチャート（violation_p(f−p0)≡constraintPoly(foot,p)−(2b·q.b+2u·c·q.c)/2·detG ≤ 0）で機械証明し、p0が弱大域argmin（beatされない）を導く。V_F内ペアは恒等的tie（ident照合）。(3) 候補殻のT-facet正当化 — tie wはf−w∈V̄（閉胞=弱argmin集合）ゆえVのT-facet制約から|j_w−j_f(u)|≤1 for ALL u・|β_f(u)−b|²≤Bf（box+証明書チャート）で有限殻が全奇数m≥3を一括被覆（K2471の帯解析に代わる殻アプローチ）。殻は非パターン同伴点を自然に発見し、dim-0 iso頂点のon-set 8点目w*（K2423 S5の非relevant同伴点・恒等的tie）がhist {5:40,8:16}の8として構造的に導出される。dim≥1では同伴点なし（殻全候補走査で機械確認）"}
  - {type: uses, target: K2423, note: "V=V₂₆（K2423 D4D-ODD-SYM S1+S3・status: proved）を引用: 殻の正当化（f−w∈V̄⟹T-facet制約で|j_w−j_f|≤1）とcase B no-beats（f−p0∈V₂₆⟹p0は弱argmin）はV=V₂₆の上に構築。K2423 S5のiso頂点非パターン同伴点w*が本kitの殻から再発見され（恒等的tie・patIdx外・dim-0 hist 8の由来）、機械検証で確認"}
  - {type: verifies, target: K2469, note: "K2469出版の真射影統計pin（pins-trueproj.json・12値census）とhist照合（P5）・m∈{3,25}で341対象のwindow on-setが予測集合と集合単位で一致（P6・独立実装onset/trueHullCenter経路）・有理足==ambient LS中心の4成分一致（footOfFace独立検証）・tight(foot)==T(F)（face格子incidence照合）"}
artifacts:
  - {path: research/experiments/diag-d4d-trueproj-2244z-20261215/scripts/d4d_trueproj.js, role: verifier, note: "真射影on-set独立検証kit（純JS・依存なし・決定論的・BigInt Frac・float不使用）。K2469 base 49,530 bytes verbatim（P1でsha256照合）+Part P（Q[u]多項式・signChart・正確評価classify・footOfFace・constraintPoly/cmpPoly/distPoly・analyzeFace・候補殻・P5/P6検証）。346 checks failures=0・3回byte-identical・約15秒"}
  - {path: research/experiments/diag-d4d-trueproj-2244z-20261215/output/log.json, role: data, note: "正本（80,560 bytes・3回byte-identical・universal層partP（hist・cases・per_face・failures全ゼロ）+12値census完全データ+pin照合結果）"}
  - {path: research/experiments/diag-d4d-trueproj-2244z-20261215/output/run1.log, role: data, note: "実行stdout（3回byte-identical・sha256 69f6a131…・stderrは環境由来node警告のみ・PIDはrunごとに異なる）"}
  - {path: research/experiments/diag-d4d-trueproj-2244z-20261215/MANIFEST-sha256, role: manifest, note: "sha256 manifest（script・pins×2・log.json・run{1,2,3}.{log,err}）"}
---

# D4d族奇数mの真射影on-setの独立全称機械証明 (D4D-TRUEPROJ)

K2471（D4D-PROJ）がM=m²領域のSturm根計数で真射影on-setの全称決定
（K2469(a)決着）を行ったのと独立に、本itemは同じ定理をu=1/m²領域の
符号チャートで再証明し、全340面+内部を対象にcase A/B二分法という
構造同定を与える。両実装は同じヒストグラムに到達し（相互検証）、
D4d族奇数mの真射影on-setは2つの独立な機械証明を持つ。

## 1. 手法: u領域の正確評価分類

足f（0からaff(F)への射影）をQ(u)有理関数として導出する
（β_f=b₀+b₁u・j_f=κ・分母detG>0をチャートで認証）。
全ての判定多項式（26制約violations・候補cmp・bounds証明書）を
u∈(0,1/9]の符号チャートで解析するが、**分類は正確評価**による:

- gapとroot区間は(0,1/9]を(lo,hi]ブロックで分割被覆し、各奇数m≥3は
  1/m²を含むブロックで ppEval(poly, 1/m²) を直接テスト
  （viol/tight/feasを正確に判定）。root区間内の1/m²は実際には根でない
  場合があるため、符号チャートだけの分類は誤る。
- 最初のgap (0,hi]は大きいmの無限尾で、正（負）ならviolTail（beatsTail）
  フラグ: 全十分大きいmで違反（beat）。有限個のmだけ正確列挙。
- この規約で「有限例外m」と「全称違反」が機械的に区別される
  （exceptional=0を厳密に検証）。

## 2. case A/B二分法

26制約チャートの分類結果で各面（+内部）は2つに分かれる:

- **case A（252面+内部）**: 足f∈V（違反なし）。0は弱大域argminで、
  on-set = {0} ∪ T_F ∪ 同伴点。T_F（fで恒等的tightなパターン）は
  face格子のT(F)（頂点maskのAND）と一致（独立照合）。
  パターンpがtie ⟺ f∈H_p ⟺ p∈T_F が恒等的に成立し、
  非パターン同伴点はdim-0 iso頂点のみ（各1点・K2423 S5のw*）。
- **case B（88面 = 64辺+24三角形）**: 足fがVの外。violated集合V_F
  （|V_F|∈{1,2}・violTail=全m≥3でstrict違反）を持ち、
  **on-set = V_F（0を含まない）**。
  - **no-beats補題（機械証明）**: p0=V_F[0]に対し f−p0∈V₂₆ を
    26 membershipチャートで認証（violation_p(f−p0)≤0・全m）。
    V=V₂₆（K2423 S1+S3）よりp0は弱大域argminで、いかなる格子点も
    p0にstrictに勝てない（beats=0・機械確認）。
  - V_F内ペアは恒等的tie（ident照合・pairTie）。
  - 0はp0の制約をstrict違反（|f−p0|<|f|）でon-set外。

K2471のrelint分類（196面relint/88面非relint）との整合:
dim≥1では **case A ⟺ relint**（case A∩dim≥1 = 80辺+90四角+26 facet
=196面）。dim-0は足=頂点∈∂Vでcase Aだがrelintではない。

## 3. 候補殻（T-facet正当化）

tie w（|f−w|²=R）は弱argminメンバーで f−w∈V̄（閉胞=弱argmin集合）。
よってVのT-facet制約から |j_w| ≤ 1+j_f(u) for ALL u、すなわち
j_w∈[jlo−1, jhi+1]（j_fの証明書つき全域）。また
|β_f(u)−b|²≤|f−w|²=R(u)≤Bf（Bf証明書チャート）で
gap2(b)=dist²(b, box)≤Bf。よって有限殻
（b∈box+√Bf近傍・パリティ付き格子点・anchor除外）が
**全奇数m≥3のtie候補を一括被覆**する。各候補はcmp多項式
（|f−w|²−|f−anchor|²）・detGで正確分類され、tie/beat/tightAtが
決定される。殻は非パターン同伴点も自然に発見し、dim-0 iso頂点では
w*=((1,1,1),1)型（恒等的tie・K2423 S5）が見つかり、
hist dim-0 {5:40, 8:16} の8が導出される（dim≥1では同伴点0個を
殻全候補走査で機械確認）。

## 4. 結果と相互検証

- hist（dim≥1）= {1d:1:64, 1d:4:80, 2d:2:24, 2d:3:90, 3d:2:26}・
  dim-0 = {5:40, 8:16}。case A 252 / case B 88
  （B_viol1=64・B_viol2=24）。exceptional=0・beats=0。
- K2471（独立実装・M領域）と同一値・K2469の12値census・
  pins-trueproj.jsonと照合（P5）。
- m∈{3,25}で341対象のwindow完全走査on-setが予測集合と集合単位で一致
  （P6・682/682）・dist²・tight(foot)==T(F)・
  有理足==ambient LS中心（footOfFace独立検証）も全一致。

## 5. スコープの区別（エピステミック）

- **全称機械証明**: 全341対象のon-set（case A/B）・case Bの
  f−p0∈V₂₆ membership・Bf/box/j-range証明書・殻の完全被覆・
  正確評価による例外ゼロ・hist・census照合。
- **引用（既証明）**: V=V₂₆（K2423 S1+S3）・w*の存在（K2423 S5）。
- **標準理論（証明文）**: 閉胞=弱argmin集合・弱argminのon-set=window tie
  （beatなし時）・射影の一意性（LS中心の基底非依存性）。
- **有限census（相互検証）**: 12値・m∈{3,25}集合単位。
- 11×11空盤はUNKNOWN（不変）・verdicts不消費・check.py/build.py未実行
  （repo checkoutなし・fast-lane慣例・開示）。PC到達不可（scheduled task）。

## 6. 検証

kit: research/experiments/diag-d4d-trueproj-2244z-20261215/
（scripts/d4d_trueproj.js 87,999 bytes・scripts/pins.json・
scripts/pins-trueproj.json・output/log.json 80,560 bytes・
run{1,2,3}.{log,err}・MANIFEST-sha256・README.md）。
**346 checks failures=0**（D4DTRUEPROJ_OK）・3回実行stdout
byte-identical（sha256 69f6a131…）・log.json決定論的
（sha256 c7693e86…）。stderrは環境由来node [UNDICI-EHPA]警告のみ。
約15秒（node v22）。

## 7. 次課題

- (a) K2427（D4D-PARITY）偶数m側への本手法（u領域符号チャート・
  case A/B・殻）の適用（K2471次課題(a)と同軸・どちらか一方でよい）。
- (b) 11×11接続は長期レーン（不変）。
