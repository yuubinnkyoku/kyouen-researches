---
claim_id: claim-2026-12-26-1050z-kparam-thm
session: 2026-12-26 fastlane 高速レーン（単独セッション）
status: CLOSED
created: 2026-12-26
items: [K3434]
---

# claim: K-PARAM の独立第二証明と root-2 の構造（K3434）

## 目標

K3432 open question 1「K-PARAM（m | tb）の全称証明または反例」を
短時間で厳密に解決する。あわせて k-パラメータ化の完全性
（kscan の漏れなさ）と root-2 受理の構造を確定する。

## 主張

K-PARAM は本セッションの進行中に並走 1100z セッションが K3433 K-DIV
（x-gap ルート・EQ-GAP2-GEN で h | X = y2+y3・k = X/h）として
全称解決した（10:53:22Z 先着）。本 claim は**独立の第二証明**と
本セッション独自の構造を出版する:

1. **THM-KPARAM-ALG（証明済み・全称）**: root-1 積分性
   （2h | tb+h²−m）+ 原始性（gcd(kx, 2h) = 1）⟹ m | tb。
   短縮形（kx = m mod 2h ⟹ gcd(m, 2h)=1 ⟹ 付値矛盾）と
   場合分け形（M1/M2/X1/X2）の 2 ルート。クラス実現を仮定しない
   （K-DIV が仮定する原始三点点組より軽い仮定・(m,n) 系の解全般に適用可）。
2. **ROOT2-EXCLUSION-A（証明済み・全称）**: root-2 根の A 値
   tb+h²−m < A2 = tb−h² ⟺ m > 2h² で Case A と矛盾 ⟹
   Case-A witness は root-1 受理。K3433 の y3− < 0 の A 値版
   （CASEB-EMPTY 非依存）。
3. **K-HEIGHT・KSCAN-COMPLETENES（証明済み・全称・K3433 と同時独立
   再導出）**: k = (y2+y3)/h（n = 2h(y2+y3)）・
   ((k−1)t+kh)((k−1)b+kh) = kh²(2k²−2k+1) が witness を過不足なく
   パラメータ化（kscan は漏れのない探索器）。
4. **R2ONLY-STRUCTURE（証明済み・全称）**: root-2 積分 ⟺ h | m・
   σ = m/h 偶数・m = hσ・b = hσ(t+h−σ)/(t(2h−σ)−σh)。
   σ-走査は独立探索器。
5. **M1/M2/X1/X2 場合分け（証明済み・全称）**: bad 素数の完全分類。
   X1（t,b 奇）・X2（t,b 偶・h 奇）は積分性/偶奇矛盾で不発生。
   M1 は p | h・p | tb・τ ≥ η・p^η | kx で非原始、M2 は
   kx ≡ 0 (mod 4) で非原始。

## 検証

- 場合分け完全被覆（h=2..200・(m,n) 系全解 257,720 件）:
  積分解 215,801 件、bad 75,682 件（root-1 bad 66,883 = M1 38,466 +
  M2 34,014・root-2-only 8,799）。X1 = 0・X2 = 0（理論予測どおり
  不発生）・原始 bad 0・uncovered 0。root-2-only bad は全て m < 2h²
  （T2 の A3<A2 witness argument がすべてを除外）。
- probe（h=2..120・witness/roster フィルタなし）: 積分解 80,706 件中
  m ∤ tb 26,358 件・**原始 bad 0 件**（THM-KPARAM-ALG の適用範囲の
  広さの実証・非 witness 解を含む）。
- σ-走査（h=2..50）: root-2 解 3,266・root-2-only 618 件、
  すべて非原始。
- witness 恒等式（K3432 kit・1831 件）: k-HEIGHT・k-パラメータ化・
  root-1 積分性 + A3 < A2・Case A、1831/1831 PASS（BigInt・
  K3433 wit-1831 と独立実装）。

## エピステミック状態

T1・T2・T3・C1・C2・R2ONLY-STRUCTURE は手証明（全称・初等）。
K-PARAM の解決の先着は K3433 K-DIV（x-gap ルート）。本項目は独立
第二証明（p-付値ルート）で、仮定が軽く（クラス実現不要）適用範囲が
広い。機械検証は独立確認（証明の必要条件ではない）。非原始 witness は
T3 の対象外。kscan の k 上限は運用制約。

## 慣例開示

11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は
repo checkout なしのため未実施。K3432 kit の mscan 出力は本キットに
複製せず kident-verify.js の第 1 引数で参照。env reset により
作業ディレクトリを一度喪失したが、決定的計算の再実行で全数値が
reset 前の実測と完全一致することを確認した上で出版した。
K3433 の先着確認後、後着改番規約により K3433 → K3434 に改番した。
