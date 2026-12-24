# 高速レーン 1445z (2026-12-24): CPP-CORE — CORE 定理の完全証明と sec-sector CPP 閉形式

K3193（1500z T3-CF/PAIR-UW）・K3194（1600z SIG-PROOF/XI-INV）に続き、
両者が特定した UW ルート唯一の残存 open「CPP（対チャート積 rank-1）」
の代数的本体に直接攻撃したセッションの記録。

## ステップ 1: rank-1 フィッティングと構造発見

V_a(Q) 単独は rank-1 でない（1100z・K3193 の観察どおり）。fit 系
スクリプトで V_a(Q)·(−1)^{ε₁(a,Q)}（correctedPP）を仮説行列として
fit したところ、q=5..23 全てで rank-1 分解
correctedPP = (行因子)·(対因子) が 0 例外で成立し、行因子が
(−1)^{cls(Y₁^a)}、対因子が (−1)^{Q+[Q>d]} 型であることを特定。

## ステップ 2: m₂ の構造

correctedPP の本体は χ(z_a(Q))（z_a := det·det·N·(t_a+t(Q))）。
z_a を類レベルに分解するために m₂ の構造が必要で、当初
m₂ = b·ω^{−d} と予想したが dlog で否定。d の定義
（d := dlog_{g2}(τ²) mod (q+1)、census structure() 内）を確認すると
正解は **m₂ = c*·g2^d**（c* ∈ GF(q)*）で、1行で proved。
「定義の確認が最速の証明」という教訓（notes §9.1）。

## ステップ 3: CORE 定理の証明

z_a(Q) = κ⁴·η^{[Q>d]}·T(c₀,Q)·Z̃(c₀,Q) と分解し
（κ⁴ は平方、[Q>d] は類 index wraparound 由来）、
Z̃ ∈ GF(q)（共役チェック）、そして T·Z̃ の η 計算で
(1−θ^{Q−c}) と (1−θ^{d−c−Q}) が各2回現れることで符号曖昧性が
構造的に消え、**χ(T·Z̃) = −χ(c*/2)**（大域定数）が proved。
中間の符号関数（ε-符号）を経由する別ルートは指数の wraparound で
半分失敗したが、最終証明は経由しないので頑健（notes §9.2）。

## ステップ 4: CPP-SEC 合成

SEC-CHAR (K3176) + disc law (K3174/K3183) + N-ANCHOR (K3190/K3191)
+ CORE の合成で correctedPP の rank-1 閉形式
V_a(Q)(−1)^{ε₁(a,Q)} = C_q(−1)^{cls(Y₁^a)}(−1)^Q(−1)^{[Q>d]}
が proved。E2E で 384 エントリ単一値・0 例外。

## ステップ 5: 検証

verify_all.py（anchor_full.py = 1100z 検証器の拡張版の extract から
全再計算、C1-C8 も再実行）で CORE1/CORE2/CORE3/E2E/KAPPA を
q=5..23 検証、全 0 失敗、決定論的（出力はキット同梱 JSON と
byte-identical）。デバッグ教訓: chi() は符号付き ±1 を返すので
mod-q 表記 (q−1) との直接比較は偽失敗になる、extract 内 fsub は
座標別 mod-q 減算で外部の整数減算と違い borrow で壊れる、
ε(u) の指数は mod (q+1) 簡約で符号反転し得る（notes §9）。

## 出版

- キット: research/experiments/oddq-cpp-core-1445z-20261224/
  （verify_all.py + anchor_full.py（1100z 検証器拡張）+
  発見チェーンのスクリプト一式 + vendored deps 4件（0400z/1100z
  キットと byte-exact）+ outputs + notes + MANIFEST×2）
- K3195（新規）: CPP-CORE / CORE / CPP-SEC
- K3193（更新）: 残課題2への注記（sec-sector は K3195 で proved、
  残余は u-因子 ε₁ 依存 + 接線列）と K3195 relation
- claim: research/claims/2026-12-24-1445z-oddq-cpp-core.md

## 残課題（次回）

1. **u-因子の ε₁(a,sP) 依存処理**: 残る因子
   (chN·(−1)^{P+sP})^{ε₁(a,sP)} の rank-1 化。disc law による
   ε₁(a,sP) = [γ_q(−1)^{sP}χ(t_a+t(sP)) = −1] を CORE 類似の
   文字評価で処理する見込み（t_a+t(sP) の t_a 依存が行因子に
   落ちるかが鍵）。
2. **接線列 isB=1**（P = τ_{ρa}）。
3. RHO-TRANSFER 本体の書き下ろし（K3193 残課題3）。
4. q=29..47 拡大（CORE・CPP-SEC 追試）。
