---
id: K3448
title: "K-DIV-H（全称・初等: 原始 kscan 解はすべて h | k−1 すなわち k = jh+1。線形恒等式 (k−1)A1 + kh(t+b) = (2k²−1)h² と原始性 gcd(A1,2h)=1 から 3 行で従う）+ J-FAM-REDUCE（kscan 方程式は (jt+jh+1)(jb+jh+1) = (jh+1)((jh+1)²+(jh)²) に簡約・K3447 FAMA-STRUCT の j=1 特殊化を含む全 j-族の完全組織化）+ K-LOW-UNIVERSAL（k ≤ 11 は 27 対 (h,k) の完全列挙で全滅 ⟹ 全 witness で k ≥ 12 が全称定理化・最小 k=12 は Family A 最小被覆帯 h=11 に構造的に特定）"
kind: proposition
status: proved
topics:
- rational-center
- circle-lattice-points
- class-invariant
- number-theory
- divisor-function
- parity
- search-procedure
- j-family-parametrization
aliases:
- MASTER-LIN (proved, universal): the kscan equation of K3433 K-DIV, ((k−1)t+kh)((k−1)b+kh) = k·h²·(2k²−2k+1) (valid for every primitive (−h,h,0) standard-configuration triple, ANY class size), expands and rearranges into the master LINEAR identity (k−1)·A1 + kh·(t+b) = (2k²−1)·h², with A1 = tb+h². Machine-verified BigInt-exact on all 1831 published witnesses: 0 violations.
- K-DIV-H (proved, universal; the main theorem): every primitive kscan solution — in particular every witness — satisfies h | k−1, i.e. k = j·h+1 with j ≥ 1 integer. Proof: reduce MASTER-LIN mod h to get h/gcd(h,k−1) | A1 (write g = gcd(h,k−1), h = g·h′, k−1 = g·k′ with gcd(h′,k′)=1; h | (k−1)A1 forces h′ | A1); h′ also divides h, so the primitivity filter gcd(A1,2h)=1 (the published witness condition kx = A1 mod 2h, gcd(kx,2h)=1, used throughout K3432–K3440 and satisfied by all 1831 witnesses) forces h′ = 1, i.e. h | k−1. Machine-verified on all 1831 witnesses: 0 violations. j-distribution: j=1 (Family A) 51, j=2 19, j=3 34, j=4 41, …, j>16 1539 (max j ≈ 2.16e12).
- J-FAM-REDUCE (proved, universal): substituting k = jh+1 (K-DIV-H) into the kscan equation factors the left side as h·(jt+jh+1) · h·(jb+jh+1) and cancels h², yielding (jt+jh+1)(jb+jh+1) = (jh+1)·((jh+1)²+(jh)²). The j=1 case is exactly FAMA-STRUCT of K3447. Consequently the (t,b) of every witness are a divisor split of N(h,j) = (jh+1)((jh+1)²+(jh)²), which organizes ALL witnesses into (h,j) families — closing the structural question "h ごとの k の構造特徴付け・Family A 以外の族" left open in K3432/K3434 (Family A is just the j=1 family). Machine-verified on all 1831 witnesses: 0 violations.
- K-LOW-UNIVERSAL (universal, given the published prerequisites): by K-DIV-H any k ≤ 11 witness must have h | k−1, reducing to the 27 pairs (h,k) with h | k−1, h ≥ 1, k ≤ 11. For each pair, ALL integer solutions of the kscan equation were enumerated completely via divisor splits P·Q = k·h²·C_k (P ≡ Q ≡ kh mod k−1, window t > h, b > t) and run through the full published ladder including the class-size-3 check verifyTB (ksolve.js v2). Result: all 27 pairs dead. 24 pairs have zero window solutions at all; (h,k)=(3,7) has exactly one candidate (t,b)=(5,14) dying at parity; (6,7) has exactly one candidate (10,28) dying at A1=316 even (the FAMA-NEC h-even mechanism at the non-band h=6); (2,9) has exactly one candidate (5,9) passing ALL geometry and dying at class size 4 (the known (2,5,9) of K3447 KLOW-EMPIRICAL). Hence NO k ≤ 11 witness exists at any h ≥ 1: every witness has k ≥ 12 — the observed roster minimum k=12 is promoted from observation to universal theorem. Furthermore k=12 forces h | 11 with h=1 dead, so h=11, j=1: the minimal-k witness is exactly a Family A witness at the minimal Family A band h=11, which explains the observed minimum structurally.
relations:
- type: depends_on
  target: K3447
  note: kscan 方程式・K-2ADIC・FAMA-STRUCT（j=1 場合）・(2,5,9) の特定が前提。本項は K3447 の未解決 1（k ∈ {4,5,8,9} の全称撃滅と k ≥ 12 の全称化）を解決し、KLOW-EMPIRICAL（h ≤ 2000・有限）を全称に昇格。K3447 の scope 行と未解決リストは本項で更新
- type: depends_on
  target: K3433
  note: K-DIV の kscan 方程式（全原始三点点組・クラスサイズ不問）が MASTER-LIN の源
- type: depends_on
  target: K3432
  note: 原始性フィルタ gcd(kx,2h)=1 の定義と mscan 完全列挙データ（1831 witness）が K-DIV-H の仮定と検証基盤
- type: related
  target: K3434
  note: K3434 の未解決「k の構造特徴付け・Family A 以外の族」に対し J-FAM-REDUCE が完全な j-族の組織化を供給（k 側は k = jh+1、t,b 側は N(h,j) の除数分裂）
- type: related
  target: K3440
  note: σ=m/h scan（K3440–K3442）とは独立の組織化軸。σ = m/h = tb/(kh) と本項の k = jh+1 は双対的な参数化
artifacts:
- path: research/experiments/kfam-1113z-20261226/README.md
  note: 定理 8（MASTER-LIN・K-DIV-H・J-FAM-REDUCE）と定理 9（k ≥ 12 全称化）の完全証明・27 対表・再現手順
- path: research/experiments/kfam-1113z-20261226/scripts/klinear.js
  note: 1831 witness 全件への MASTER-LIN・h|k−1・j-族方程式の BigInt 検証
- path: research/experiments/kfam-1113z-20261226/scripts/ksmall.js
  note: 27 対の完全列挙（kscan 除数分裂 + 全フィルタ + verifyTB）
- path: research/experiments/kfam-1113z-20261226/scripts/ksmall-lib.js
  note: whyks.js（= 出版 ksolve.js v2 + whyTB）の行 1-420 を無変更抽出したライブラリ
- path: research/experiments/kfam-1113z-20261226/outputs/klinear-1831.json
  note: 1831 witness・3 恒等式とも 0 違反・j 分布
- path: research/experiments/kfam-1113z-20261226/outputs/ksmall-27pairs.json
  note: 27 対すべて撃滅・段階別集計
- path: research/experiments/kfam-1113z-20261226/outputs/ksmall-detail.json
  note: (3,7)(6,7)(2,9) の全候補明細（(5,14)(10,28)(5,9)）
scope: MASTER-LIN・K-DIV-H・J-FAM-REDUCE は全称（初等証明・前提は K3418/K3422/K3423/K3432/K3433/K3447 の出版済み全称定理と原始性フィルタ gcd(A1,2h)=1。原始性は witness 定義に常に含まれるため K-DIV-H は全 witness に適用可）。K-LOW-UNIVERSAL は K-DIV-H（全称）と 27 対の有限完全列挙の合成で、各対で kscan 方程式の全整数解を除数分裂として尽くすため対ごとに完全（verifyTB は出版済み ksolve.js v2 と同一ロジック）。j-族ごとの h > 200 被覆・各 (h,j) の witness 密度・(h,j) 平面の被覆構造は OPEN。11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）
evidence: 手証明（MASTER-LIN 展開・K-DIV-H の 3 行・J-FAM-REDUCE 代入）+ 1831 witness 全件で MASTER-LIN・h|k−1・j-族方程式が BigInt 0 違反 + 27 対完全列挙全滅（窓つき候補は (5,14)(10,28)(5,9) の 3 個のみ・最深は (5,9) の classSize 4 で K3447 KLOW-EMPIRICAL の (2,5,9) と一致）+ K-2ADIC との整合（h 偶 ⟹ k = jh+1 奇は自動・h 奇 ⟹ jh ≡ −1 mod 4 が j への制約）+ 決定性（乱数・時刻不使用）
---

## MASTER-LIN の導出（全称・初等）

K3433 K-DIV の kscan 方程式（全原始 (−h,h,0) 標準配置・クラスサイズ不問）:

```
((k−1)t + kh)((k−1)b + kh) = k·h²·(2k²−2k+1)
```

展開して (k−1)²·tb + kh(k−1)(t+b) = kh²(k−1)(2k−1) ⟹ (k−1) で割り
(k−1)·tb + kh(t+b) = kh²(2k−1)。両辺に (k−1)h² を加えると

**MASTER-LIN: (k−1)·A1 + kh·(t+b) = (2k²−1)·h²**（A1 = tb+h²）。

## K-DIV-H の証明（3 行）

MASTER-LIN を mod h で見ると (k−1)A1 ≡ 0 (mod h)。g = gcd(h,k−1) とおき
h = g·h′・k−1 = g·k′（gcd(h′,k′)=1）とすると h′ | A1。h′ | h でもあるので、
原始性 gcd(A1, 2h) = 1 は h′ = 1 を強制する。すなわち **h | k−1・k = jh+1**。

原始性フィルタ（kx = A1 mod 2h・gcd(kx,2h)=1）は K3432 mscan・K3438 R2-PRIM
から続く witness 定義の一部で、全 1831 witness が満たす。

## J-FAM-REDUCE（全称）

k = jh+1 を代入すると (k−1)t+kh = jht+(jh+1)h = h(jt+jh+1) なので
kscan 方程式の両辺から h² が約分されて

**(jt+jh+1)(jb+jh+1) = (jh+1)((jh+1)²+(jh)²) =: N(h,j)**

j=1 で K3447 FAMA-STRUCT に一致。全 witness の (t,b) は N(h,j) の除数分裂
として完全特徴付けされる（K3432/K3434 の「Family A 以外の族」問題の解決）。

## k ≥ 12 の全称化（定理 9）

k ≤ 11 ⟹ h | k−1 ⟹ 27 対 (h,k)。各対で kscan 方程式の全解を
P·Q = k·h²·C_k・P ≡ Q ≡ kh (mod k−1)・窓 t > h・b > t の除数分裂として
完全列挙（ksmall.js）し全フィルタ + verifyTB に通した結果:

| 段階 | 対 | 備考 |
|---|---|---|
| 候補 0 | 24 対 | kscan+窓で既に整数解なし |
| parity | (3,7): (5,14) | 唯一候補がパリティ違反 |
| A1odd | (6,7): (10,28) | A1=316 偶・FAMA-NEC の h 偶機構（h=6 は Family A 非被覆帯） |
| classSize | (2,9): (5,9) | 完全幾何通過・クラスサイズ 4（K3447 の (2,5,9) と同一） |

よって **k ≤ 11 の witness は h ≥ 1 のどこにも存在せず、全 witness で
k ≥ 12**（roster kmin = 12 の全称化）。さらに k = 12 ⟹ h | 11・h=1 死亡
より h=11・j=1: 最小 k witness は Family A 最小被覆帯 h=11 の witness と
構造的に特定される（FAMA-COVERAGE の被覆帯が 11 から始まることと一致）。

## 検証

- MASTER-LIN・h | k−1・j-族方程式: 1831 witness 全件 BigInt 0 違反
  （`klinear-1831.json`）。
- 27 対完全列挙: 全滅・allKilled（`ksmall-27pairs.json`・`ksmall-detail.json`）。
- K-2ADIC との整合: h 偶 ⟹ k = jh+1 は自動的に奇（mod 4 双対の偶側と
  整合）。h 奇 ⟹ jh ≡ −1 (mod 4) が j への合同制約。
- 決定性: 全スクリプト乱数不使用・再実行で同一出力。

## 未解決（次課題）

1. j-族ごとの (h,j) 平面の被覆構造: どの (h,j) が witness を持つか
   （N(h,j) の near-square 因子構造とクラスサイズ条件の一般理論）。
2. Family A 以外の j ≥ 2 の族の帯構造 — j ≤ 8・h ≤ 200 の初期地図は K3449 J-COVERAGE（213 帯・391 witness・名簿完全一致 196）。一般被覆理論は OPEN。
3. （K3451 で解決）h ∈ {121..200} の witness 完全性は mscan 延長で確定（2822 witness・欠落帯 0・完全名簿は h ∈ {4..200} の 4653 witness に拡大）。
4. クラスサイズ > 3 になる (h,j) 分裂の特徴付け（(2,5,9) 型の一般化）。
