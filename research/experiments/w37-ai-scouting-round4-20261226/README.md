# w37-ai-scouting-round4-20261226

Round 4 の opencode Muse 探索と scout の小さな有界プローブ。確定した K3313/K3314 や
root の zero-fixed involution 実験とは区別する。scratchから必要物を移して整理。

## 呼び出し

モデル `opencode/muse-ember-1.1-free#max`、`--format json`、stdlib subprocess wrapper。

- brainstorm: exit0, 177.95 s, stdout11680B, one text step/no tools。
- critique: 同じセッション?に自分の回答+scout事実を渡し exit0, 86.13 s。
- 生 stdout/stderr/meta、prompt、抽出回答 `muse_round4_answer.md`,
  `muse_round4_critique_answer.md`, `report.md` を保存。
- round3と異なり両呼び出しともツール呼び出しなしで完走。

## Museの提案（critique calibrated）

1. **Involution-swapped pair search**: 対合gで不変な m4 parent Cが固定直線を持たず、
   `C=H⊔g(H)` となる2-cover Hを探す。Phase0（固定直線を除くg不変m4存在）、
   Phase1（各2元軌道から1本選ぶ2-cover/400点荷重2）。
2. **Seed-and-repair**: 新しいm4 C,D・交差・差を種にL1欠損最適の100直線部分集合を作り、
   Hamming距離 R=24..96でCP-SAT修復。scoutは交差で最小欠損192を確認。有界探索。
3. **One-trade splittable neighbour**: a=8 tradeで新しいm4から分割可能m4へ。重い未実行。
4. **B不変2-cover全数**とdisjoint pair。既知1428は部分列挙。
5. **Free disjoint pair** 800変数flag正規化。最大級でtimeout予想。

Muse/Scoutの重要な訂正: 奇数位数g不変m4が非不変な半分を持つ可能性を
「gが2つの半分を置換する」と考えるのは誤り。g(H)はHでもう一方でもなくてもよい。
rootの通常分割MILP/CaDiCaLはそのような非反転半分も全て含めて判定している。

## Scoutの有界プローブ

- Phase0（固定直線除外, HiGHS20s）: A_inner_diag infeasible0.01s、
  B_pseudo/C_outer/D_class4はtime limit20s。rootが正しい強制0処理で再実行し、
  B parent存在、A×2根矛盾、D infeasible、C120s不明を K3314/zero-fixed READMEに記録。
- Pure swapped-H CaDiCaL（B392vars/24388節、C390vars/24131節）は90s timeout。
  rootはBの有効parent Cについて100vars/4000節CNFで反転半分UNSATを確認。
- B不変m2はHiGHS14.76sで既知解（100直線）。A/C/D m2/m4は15s limit。
- 8個の新C/D各々にspread subsetはHiGHS infeasible0.07–0.11s。
  max-overlap-2cover probeは4件とも30s limit。
- Boolean combinations of known covers:
  4新Cの全16真理値では2-coverなし。4新C/8新C+D/8新+known12のMILPはinfeasible。
  all56 known setsは400 patterns・30s time limit。**有界負であり一般Boolean組合せの否定ではない**。
- 線グラフ最小固有値は新8個で約−7.98..−7.89 > −8。行列 M^T M=A+8I から
  分割は固有値−8を必要とするが十分ではない、というMuse観察は整合。
  ただし実際の分割不能判定はroot/teammatesのexact MILP/CNFで行った。

## 実際に実った方向

Muse Idea1のPhase0/1はrootが実行し、疑似対合に固定直線を持たないm4 parent Cを発見、
通常分割・反転分割とも不能と確認。K3314および
`w37-zero-fixed-involution-20261226` を参照。A/Dは閉じたがC外部/Bの他のparentは未決。
他のIdeaは有界プローブ/未実行で、新しい2-coverやdisjoint pairは得ていない。
