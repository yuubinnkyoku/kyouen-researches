---
id: K2214
title: "対角連鎖 a=29..58 は単一の成長集合（入れ子構造の機械検証: witness(a) ⊂ witness(a+1)・|S₅₈ ∩ [0,a)²| = a+7）+ スライディングウィンドウ制限による 298件の下限一斉更新（cap(52,52) ≥ 61・cap(19,58) ≥ 48・cap(28,58) ≥ 61・cap(32,49) ≥ 59 など）+ 訂正: extras(40) の box-fit は a≥40 の対角で 60 を与え K2160 1645z の「a=41..51 既知最良」は過大"
kind: theorem
status: proved
topics: [circle-4, collinear-4, 2d-grid, capacity, diagonal-law, lower-bound, explicit-witness, embedding, growing-set, machine-checked]
aliases: [chain nesting, growing set, sliding window restriction, corner restriction, cap 52x52 61, cap 53x53 61, cap 19x58 48, cap 28x58 61, window restriction method]
relations:
- type: extends
  target: K2160
  note: 出版対角連鎖証人 a=29..58（1645z キット a=29..51・1710z キット a=52..58）の入れ子構造を機械検証（29/29 ステップで witness(a) ⊂ witness(a+1)・差は method 記録の追加点1点のみ）。対角値 cap(52,52) ≥ 61・cap(53,53) ≥ 61 を追加し、1645z 拡張の「a=41..51 は出版時点既知最良対角下限」記述を訂正（extras(40) box-fit が 60 を与えるため誤り・a=41..51 の chain 値 48..58 は最良ではない）。
- type: extends
  target: K2202
  note: タイトボックス埋め込み（box-fit）を一般化するスライディングウィンドウ制限を導入: 有効集合の任意の w×b 部分矩形はそのまま cap(w,b) の下限証人（box-fit は「窓=タイトボックス全体」の特別な場合）。S₅₈ の dihedral 8 × 全配置の窓最大値表（w=1..58・b=w..58）で w=19..32, b=28..58 の 296面+対角2件の下限を一斉更新（298/298 独立述語 WITNESS-OK）。
- type: related
  target: K2162
  note: extras 証人族（a=19..40）のタイトボックス（a=32 のみ 31×32・他は a×a）は baseline 計算に含め、extras(40)（60点・40×40）が a≥40 の対角に box-fit することを特定（1645z 記述訂正の根拠）。extras 証人族自体の窓制限は未監査（将来課題）。
artifacts:
- path: research/experiments/2d-chain-window-restriction-1735z-20261212/README.md
  role: proof
  note: 主張・方法・エピステミック区分・298件のハイライト（出版時点の一次記録）
- path: research/experiments/2d-chain-window-restriction-1735z-20261212/output/nesting_check.txt
  role: verification
  note: 入れ子検証 29/29（witness(a) ⊂ witness(a+1)・追加点一致・出版キット fetch 証人で実施）
- path: research/experiments/2d-chain-window-restriction-1735z-20261212/output/sw58_table.json
  role: data
  note: S₅₈ の窓最大値+argmax 全表（dihedral 8 × 全配置・2D累積和・決定的）
- path: research/experiments/2d-chain-window-restriction-1735z-20261212/output/faces_improved4.json
  role: data
  note: 298件（296面+対角2）の face/newLower/baseline/window/witnessVerified
- path: research/experiments/2d-chain-window-restriction-1735z-20261212/output/swfaces/
  role: data
  note: 窓制限証人 298ファイル（面盤面 index・独立述語検証結果同梱）
- path: research/experiments/2d-chain-window-restriction-1735z-20261212/output/verify_swfaces.txt
  role: verifier
  note: 298/298 WITNESS-OK（出版独立述語 verify_witness.py）
scope: >-
  曲線4点ゲーム（q=4）の2D格子容量。すべて構成的証人（存在主張）・
  UNSAT なし。入れ子構造は有限範囲 a=29..58 の機械検証（全称化
  ∀a≥8 は未証明・無限成長集合の構成が残課題）。窓制限の妥当性は
  「有効集合の部分集合は有効」による構成的自明性に加えて独立述語で
  298/298 機械確認。baseline は出版値全体（face 表 4種 + 出版証人族
  111 box 源の box-fit 最大値）。w≤18 の面は出版 strip 法則との
  baseline 比較が未整備のため未主張。
---

## 1. 入れ子構造（成長集合）

出版対角連鎖の証人 a=29..58 を用いて:

**定理（機械検証・有限範囲）**: witness(a) ⊂ witness(a+1)（Z² の座標単位）
が a=29..57 の全29ステップで成立し、witness(a+1) \ witness(a) は
各証人 JSON の method フィールドに記録された追加点1点と一致する。
したがって S₅₈ := witness(58)（65点・すべて x<32・y<58）は
**|S₅₈ ∩ [0,a)²| = a+7 を a=29..58 の全てで満たす**。
28→29 の入れ子は出版 1645z 第三者検証 X5（純平行移動）で既検証
（成長集合は a=28・35点まで遡る）。

含意: 対角連鎖は「各 a で独立に証人を探す」のではなく、**1つの
成長する点集合の a×a 切り出し**として実現している。全称予想
∀a≥8: cap(a,a) ≥ a+7 は「各ステップで禁止4点を作らずに点を
追加し続けられる無限集合 S の構成」に帰着する（紙証明は未解決・
追加点の閉形式は未発見・a=29..58 の追加点は18/29 が最上段 y=a）。

## 2. スライディングウィンドウ制限

有効点集合（4点禁止違反0）の任意の部分集合は有効。よって S₅₈ の
任意の w×b 軸平行矩形との共通部分は cap(w,b) ≥ |S₅₈ ∩ R| を与える。
dihedral 8 変換 × 全平行移動の全配置で最大値を取った表が
sw58_table.json（w=1..58・b=w..58）。この手法は:
- box-fit 埋め込み（出版 1520z/1555z/1645z/1710z の手法）=「窓が
  タイトボックス全体」の場合
- 角制限（原点角の切り出し）
を共に部分矩形の場合として含む。監査範囲 w=19..32, b=28..58 では
最適窓はすべて恒等角制限（dihedral 0・原点 (0,0)）だった（観測）。

## 3. 298件の下限更新

baseline = 出版 face 表 4種（1520z 83面・1555z 44面・1645z 218面・
1710z 28面）の newLower と出版証人族 111 box 源（1520z boxes.json・
K2162 extras_boxes.json・chain a=18..58 の再計算タイトボックス）の
box-fit の最大値。改善 face の窓証人を明示生成し出版独立述語で
**298/298 WITNESS-OK**（faces_improved4.json・swfaces/・verify_swfaces.txt）。

ハイライト（詳細はキット README・faces_improved4.json）:
- 対角: **cap(52,52) ≥ 61（a+9）・cap(53,53) ≥ 61（a+8）**
  （出版 60 = extras(40) box-fit）。
- 幅19: (19,32..58) 37→38..48（cap(19,58) ≥ 48 = b−10 級）。
- 幅20,21: (·,32..58) 37→38..51, 38..52。
- 幅22..28: (22,58) 48→54・(23,58) 48→56・(24,58) 50→57・
  (25,58) 51→58・(26,58) 51→59・(27,58) 54→60・(28,58) 54→61。
- 幅29..31: (·,54..58) 59→60..63（1710z 値を更新）。
- 幅32: (32,49..51) 58→59,60,60・(32,52..53) 60→61
  （1710z 監査は box-fit のみで角制限を見落としていた）。

## 4. 1645z 記述の訂正

K2160 1645z拡張の「a=41..51（T=48..58）は出版時点既知最良の対角下限」
は過大: K2162 extras(40)（60点・タイトボックス 40×40）は a≥40 の
対角に box-fit し cap(a,a) ≥ 60 を与える（a=41..51 で chain 値 48..58
を上回る）。窓制限が上回るのは a=52..53 のみ（61 vs 60）。
a=54 は chain a=55 ボックス 32×54 T=62 の box-fit と同値のため
非改善。同様に 1710z の「a=52..58 は出版時点既知最良」も a=52..53 に
対しては窓制限（61）で更新される。

## エピステミック状態

- 298件の下限はすべて構成的証人（存在主張）・UNSAT なし。
- 入れ子構造は有限範囲（a=29..58）の機械検証。全称化は未証明。
- 最適窓の角制限一致は観測（w=19..32, b=28..58 の範囲）。
- w≤18 の面は未主張（出版 strip 法則との baseline 比較が未整備）。
- extras 証人族・1520z 証人族の窓制限は未監査（将来課題・
  追加の改善を与える可能性）。
- 11×11 空盤は UNKNOWN のまま。verdicts 不消費。
- check.py/build.py 未実行（repo checkout なし・慣例開示）。

## 未解決（次回候補）

1. 連鎖 a=59.. の延長（S の成長継続・次の幅階梯 32→? の観測）。
   各ステップ ~2分。S が成長する限り全窓制限値が単調に更新される。
2. **無限成長集合の紙構成**（∀a≥8 の全称証明）: 追加点則の特定。
   現在の追加点は最上段偏好（18/29）だが内部行も出現（閉形式未発見）。
3. extras 証人族（a=19..40）・1520z 証人族の窓制限監査
   （sw58 と同様の累積和表で box-fit を超える面があるか）。
4. w≤18 の窓制限と出版 strip 法則（cap(9,b) ≥ b+7 系・
   K2202 未解決④）との関係整理。
5. 1710z キット・本キットの第三者検証（xcheck は長期レーン候補）。
