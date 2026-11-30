---
id: K1444
title: "正規形hyperovalチャートにおける4点部分集合の決定方向数スペクトル: tangent u∈{3,6} [PROVEN・定理A]、conic-secant u∈{3,5,6}・u=4構造的不在 [PROVEN・定理B]、max_u(4)=q−2/q−4 の全称確定 [PROVEN・定理C]、external λ-ラベル簡約 [PROVEN・補題L]、external u=4不在 [EXHAUSTIVE q≤64 + CONJECTURE・観察D]"
kind: theorem
status: proven
topics: [geometry]
aliases:
- "[PROVEN・全称] H={P(t)=(t²,t,1)}∪{INF=(1,0,0),N=(0,1,0)}、チャート点集合 C=H∖ℓ∞。4点部分集合 S の決定方向数 u(S)=6−#held(S)（#held=成立 matching 方程式数。K4 の 3 完全マッチング、同一マッチングの 2 辺は頂点不共有）。u(S)=4 ⟺ #held=2。定理A (tangent chart): 3 つの matching 方程式は char 2 ですべて u-値総和=0 と同値 (K1443 補題T1) → #held∈{0,3} → u∈{3,6}。"
- "[PROVEN・全称] 定理B (conic-secant chart・K1443 方向公式 D1–D4): 4 ケース (i)4f: 積から A_a²=A_d²→Frobenius で矛盾、(ii)INF+3f: A_a²=1→A_a=1=INF で矛盾、(iii)N+3f: E1∧E2 の積が E3、(iv)INF+N+2f: E2∧E3→A_s³=1→E1 自動成立。すべて #held≠2 → u∈{3,5,6}・u=4 は構造的に不在。u=3 ⟺ 平行四辺形 (K1443 定理S)。"
- "[PROVEN・全称] 定理C: max_u(4)=q+1−min u(S)。tangent 全 h (q≥4) q−2、secant h 偶数 q−2、secant h 奇数 q≥8 で q−4 (K1443 の有限実測から全称昇格。u=5 存在: A値 {α,β,γ,δ=αβ/γ} 構成、γ の不良値 ≤3 < q−4 for q≥8)。external h 奇数 q−2 (K1442 型A/B 平行四辺形存在)。external h 偶数 q−4 は有限 (q≤64)。"
- "[PROVEN・全称] 補題L (external chart ℓ∞: X+Y+cZ=0, Tr(c)=1): 方向ラベル λ=y/z∈GF(q)∪{∞} が λ(P(s),P(t))=(st+c)/(s+t+1)、λ(P(s),N)=s²+c、λ(P(s),INF)=s、λ(INF,N)=∞ (s+t=1 は st+c=s²+s+c≠0 で正しく ∞)。external の matching 方程式をスカラー方程式に簡約 (全ペア PG 幾何照合 q≤256)。"
- "[EXHAUSTIVE + CONJECTURE] 観察D: external chart でも u=4 が一切現れない (決定的全列挙: 全 chart q≤16、先頭 3 c で q=32,64。u-ヒストグラム例: q=64 {5:34320, 6:686400})。全称証明は未提出 (退化 polar xz'+zx' (radical=⟨N⟩) での試みが失敗: char 2 で対角三角形の self-polar 性が一般に不成立、N 含有集合への退化 quadrangle 極限論法も型 B の実在で破綻 — PROOF.md に開示)。"
- "[FINITE] 機械パターン: secant h 奇数の u=5 witness が全 q∈{8,32,128,512,2048} で {P(2),P(3),P(4),P(5)}、external h 偶数の witness が先頭 chart で {P(0),P(1),P(2),P(3)} (q≤2048)。象徴的説明は未提出。external h 奇数 count3=(q+1)/3 を再照合。"
relations:
- type: refines
  target: K1443
  note: 平行四辺形分類 (u=3 の理論) を全 4 点集合のスペクトル (u∈{3,5,6}) に精密化。secant h 奇数 minDet=5 の有限実測 (完了ログ) を定理C で全称化し K1443 残務を閉鎖。
- type: related
  target: K1441
  note: max_u(4) bookkeeping セル (external q=64:60=q−4) の文脈を提供。external h 奇数の q−2 は PROVEN に、h 偶数の q−4 は CONJECTURE に位置づけ。
- type: related
  target: K1442
  note: external 平行四辺形分類・計数 (q+1)/3 と整合 (count3 再照合)。λ-ラベル簡約は external 系の matching 方程式をスカラー化する道具。
- type: related
  target: K1445
  note: 観察D (external u=4 不在) と定理C の external h 偶数セル (q−4) は K1445 の対角線定理・定理E で全称証明され閉鎖。
- type: related
  target: K1449
  note: 残務「secant/external の u-ヒストグラム {5,6} 内訳閉形式」の secant 側を K1449 が閉形式化・PROVEN で閉鎖。external 側は q≤128 全列挙データとして K1449 kit に記録 (閉形式は残務)。
- type: related
  target: K1450
  note: external 側の残務 (N5/N6 内訳閉形式) は K1450 で PROVEN・閉鎖 (secant 一様性ルート)。補題L の λ-ラベルは K1450 の σ 別証明面として使用。これで本項の集計セルは全チャート族で閉形式が揃い残務ゼロ。
artifacts:
- path: research/experiments/ag2q-uspectrum-4subsets-20261130/PROOF.md
  role: proof
  note: u=6−#held の補題・定理A/B (4ケース場合分け)・定理C (u=5 構成+counting)・補題L の導出・観察D の限界と証明失敗の開示・機械検証範囲
- path: research/experiments/ag2q-uspectrum-4subsets-20261130/probe_k1444.js
  role: probe
  note: 決定的 (SEED=73006 未使用)。P1 spectrum 全列挙 (tangent/secant q≤64・external 全c q≤16/3c q≤64)、P2 軌道均一性、P3 #held 構造、P4 witness q≤2048、P5 λ-簡約照合 q≤256、P6 count3 再照合。12 checks ALL true。
- path: research/experiments/ag2q-uspectrum-4subsets-20261130/verify_k1444.py
  role: verifier
  note: 完全独立実装 (桁ごと多項式環 GF・行簡約交点計算・別 brute q≤32/16・probe 出力 cell-by-cell 突合・witness 独立再検証)。ALL_OK、2 走 byte 同一 (sha256 4eb2bd53…)
- path: research/experiments/ag2q-uspectrum-4subsets-20261130/out/probe_k1444.json
  role: data
  note: 公式出力・2 走 byte 一致 (sha256 86aaada3…)
- path: research/experiments/ag2q-uspectrum-4subsets-20261130/MANIFEST.md
  role: manifest
  note: 全 8 ファイルの sha256 表
- path: research/experiments/ag2q-uspectrum-4subsets-20261130/fresh_run.sh
  role: reproduce
  note: FRESH-RUN OK (probe+verifier・約2分・全決定性)
scope: 定理 A/B/C/L は正規形 hyperoval のチャートに限る (LS・monomial への拡張は残務)。観察D (external u=4 不在) は q≤64 の完全列挙に限り全称主張ではない (K1445 で全称証明・閉鎖)。secant 側の u-ヒストグラム {5,6} 内訳閉形式は K1449 で PROVEN・閉鎖 (h 奇偶両方・ケース別内訳つき)。external 側の閉形式は K1450 で PROVEN・閉鎖 (secant 一様性ルート・残務ゼロ)。標準 11×11 空盤・19 roots・二石root・第三手・S2・全 closure class は全時点 UNKNOWN・verdict 不消費 (本成果は有限幾何 bookkeeping のみ)。
evidence: 宣言 ac5a8fe5 (HEAD pin f8dfbb89・事前登録表・事前実行の開示つき) → kit db5d0aad (8 file fetch-back byte-exact) → 完了log + 本 item。probe 2 走 byte 一致・独立 verifier ALL_OK (2 走 byte 同一)・fresh_run 再実行で同一ハッシュ・宣言の事前登録表と実測の偏差ゼロ。
---

# K1444: hyperovalチャート4点部分集合の決定方向数スペクトル

## 主張

1. **定理 A [PROVEN・全称]**: tangent chart で u(S) ∈ {3,6}。
   3 つの matching 方程式がすべて u-値総和 0 と同値 (char 2)。
2. **定理 B [PROVEN・全称]**: conic-secant chart で u(S) ∈ {3,5,6}、
   u=4 は構造的に不在。4 ケース (4f / INF+3f / N+3f / INF+N+2f)
   すべて「どの 2 つの matching 方程式も残りか矛盾を導く」。
3. **定理 C [PROVEN・全称]**: max_u(4) = tangent: q−2 (全 h, q≥4)、
   secant: q−2 (h 偶数) / **q−4 (h 奇数, q≥8)**。
   external h 奇数: q−2 (K1442 経由)。external h 偶数: q−4 [有限 q≤64]。
4. **補題 L [PROVEN・全称]**: external 方向ラベルのスカラー簡約
   λ(s,t)=(st+c)/(s+t+1)、λ(s,N)=s²+c、λ(s,INF)=s、λ(INF,N)=∞。
5. **観察 D [EXHAUSTIVE q≤64 + CONJECTURE]**: external chart でも
   u=4 不在。証明の試みは失敗 (PROOF.md 開示)、λ-簡約が次回の道具。

## 背景

K1443 の平行四辺形分類は「u=3 ちょうど」の理論だった。本項は全 4 点集合の
u の値域を確定し、u=4 が 3 チャート族のいずれでも現れないことを
tangent/secant では全称証明、external では有限列挙で示した。
結果として K1441 の max_u(4) bookkeeping の全セルが定理または
明示的 conjecture に位置づけられた。
