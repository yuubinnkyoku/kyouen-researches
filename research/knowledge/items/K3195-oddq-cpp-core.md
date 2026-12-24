---
id: K3195
title: "CPP-CORE: K3193/K3194 が UW (K3179) ルート唯一の残存 open と特定した CPP（対チャート積 rank-1 恒等式）の代数的本体 CORE 定理の完全証明——構造事実 m₂ = c*·g2^d（c* := m₂·g2^{−d} ∈ GF(q)*、d の定義 d := dlog_{g2}(τ²) mod (q+1) から即自）から、Z̃(c,Q) = g_c⁴θ^{3c}(1−θ^{Q−c})(1−θ^{d−c−Q})g_d/D² ∈ GF(q)、そして CORE: 全類 c・対代表 Q（Q ≢ c, d−c mod (q+1)）で χ(T(c,Q)·Z̃(c,Q)) = −χ(c*/2)（c・Q に依らない大域定数、T(c,Q) := t(Q)−t(c) = tr(m₂(θ^c−θ^Q))/2）。証明の鍵は T = (1−θ^{Q−c})·W（W = (c*/2)g2^dθ^c(1−θ^{d−c−Q})）への分解で、(1−θ^{Q−c}) と (1−θ^{d−c−Q}) が T 分解と Z̃ に各1回ずつ計2回現れ、η 計算（η(x) := x^{(q−1)/2}）で2乗されて平方根符号曖昧性が構造的に消えること。行レベル閉形式 χ(z_a(Q)) = −χ(c*/2)·(−1)^{[Q>d]}（z_a(Q) := det(Y₁,g_Q)det(Y₁,g_{d−Q})N(Y₁)(t_a+t(Q))、[Q>d] 因子は類 index wraparound 由来）を経て、sec-sector の CPP 閉形式 CPP-SEC: V_a(Q)·(−1)^{ε₁(a,Q)} = C_q·(−1)^{cls(Y₁^a)}·(−1)^Q·(−1)^{[Q>d]}（C_q := −γ_q·χ(c*/2)）を SEC-CHAR (K3176) + disc law (K3174/K3183) + N-ANCHOR (K3190/K3191) + CORE の合成として proved 化。T3-CF (CPP) の sec-sector が閉じ、UW ルートの残余は u-因子の ε₁(a,sP) 依存処理と接線列 (isB=1) のみ"
kind: proposition
status: proved (CORE・m₂ = c*·g2^d・Z̃ ∈ GF(q)・行閉形式・CPP-SEC は全て初等: 使用するのは GF(q²) の初等事実（θ^{q+1} = 1、g2^q = g2θ、D^q = −D、η の指数計算、(1−θ^u)^{q−1} = −θ^{−u}）と dlog による d の定義のみで、模型計算は不要。CPP-SEC は CORE + 既 proved 要素（SEC-CHAR K3176、disc law K3174/K3183、N-ANCHOR K3190/K3191、v̂-規約）の合成で、新規の未証明要素は CORE のみ) + computed (検証: CORE1 有理性・CORE2 c 非依存・CORE3 行閉形式・E2E correctedPP・κ≡1 を q=5,7,11,13,17,19,23 で独立検証器が全再計算、全 0 失敗、core3/e2e は 384 エントリで各 q 単一値。検証は証明の一部ではない) + open (T3-CF 組立の残余: u-因子の ε₁(a,sP) 依存——disc law による ε₁(a,sP) = [γ_q(−1)^{sP}χ(t_a+t(sP)) = −1] の CORE 類似文字評価が必要——と接線列 isB=1。両者とも有限で軽い)
topics: oddq, cprime, quadratic-character, chart, rank-one, core-theorem, uw, cpp
aliases: [CPP-CORE, CORE, CPP-SEC, ZT-RATIONAL, M2-STRUCTURE]
relations:
  - type: depends_on
    target: K3193
    note: "CPP の定式化（V_a 単独では非 rank-1、スイッチ必須）と T3-CF 式の提供。本項目は K3193 残課題2「CPP の証明」の sec-sector 回答: correctedPP = V_a·(−1)^{ε₁} の rank-1 を proved、残余は u-因子 ε₁ 依存と接線列"
  - type: depends_on
    target: K3176
    note: "SEC-CHAR delta(a,c) = chN·χ(det(Y₁,g_c))（E-類、非接線類）。CPP-SEC 合成の第1要素（PP = χ(det·det) = V_a）"
  - type: depends_on
    target: K3183
    note: "disc law (−1)^{ε₁(a,Q)} = γ_q·(−1)^Q·χ(t_a+t(Q))（K3174 とともに proved）。CPP-SEC 合成の第2要素"
  - type: depends_on
    target: K3190
    note: "N-ANCHOR χ(N(y)) = (−1)^{cls(y)}。correctedPP の行因子 (−1)^{cls(Y₁^a)} への変換（K3191 で一般化）"
  - type: depends_on
    target: K3191
    note: "N-ANCHOR-GEN。行因子のノルム文字による読み替え"
  - type: related
    target: K3194
    note: "κ≡1 = SAME-HALF 明示形 ξ(Q) = 1⊕[Q<h]⊕[(d−Q)%ncls<h] は K3194 proved と同一物（本キット規約で再検証 0 例外）。K3194 が確定した「UW ルート残り T3-CF (CPP) のみ」のうち sec-sector を本項目が閉じた"
  - type: related
    target: K3179
    note: "UW へのルート: CPP の sec-sector が proved になり、残る未証明内容は u-因子の ε₁(a,sP) 依存処理と接線列（＋RHO-TRANSFER 書き下ろし）"
  - type: related
    target: K3181
    note: "t(c)・類・対写像の定義系と 1100z §8-4 チャート rank-1 恒等式の原形。ANCHOR-SUM（K3193 proved）により行因子は錨取り替えで不変"
  - type: related
    target: K3192
    note: "K3192 が特定した UW critical path の最終ピース CPP の本体が CORE として閉じた（sec-sector）"
  - type: related
    target: K3196
    note: "本項目の残課題1（u-因子の ε₁(a,sP) 依存）は K3196 で COMP-CF として computed 閉包（行因子 (−1)^{[crossed_a]}）、残課題2（接線列）は TAN-CF で computed 閉包。ZT-CHAR（χ(Z̃) の閉形式、proved）が DISC-CHAR を経て ε₁-matrix を明示化。COMP-CF/TAN-CF の証明が残る"
artifacts:
  - path: research/experiments/oddq-cpp-core-1445z-20261224/scripts/verify_all.py
    role: verifier
    note: "統合検証器（CORE1 有理性・CORE2 c 非依存全類走査・CORE3 行閉形式・E2E correctedPP・KAPPA）。anchor_full.py の extract から全再計算、1100z outputs 不使用"
  - path: research/experiments/oddq-cpp-core-1445z-20261224/scripts/anchor_full.py
    role: verifier
    note: "1100z verify_anchor_transfer.py を Zt/eps/epsp/cstar_gfq/detY1/detY2/NY1/NY2/ta export で拡張したもの。C1-C8 を extract 内で再実行"
  - path: research/experiments/oddq-cpp-core-1445z-20261224/outputs/core_q5_23.json
    role: data
    note: "7素数の検証カウンタ一式（全 0 失敗、core3/e2e は各 q 単一値）"
  - path: research/experiments/oddq-cpp-core-1445z-20261224/notes/notes-1445z-cpp-core.md
    role: proof
    note: "完全証明ノート: §1 m₂=c*·g2^d、§2 z-分解、§3 Z̃∈GF(q)、§4 CORE 証明、§5 CPP-SEC 合成、§6 K3194 接続、§7 T3-CF 残課題、§8 エピステミック区分表、§9 教訓"
  - path: research/experiments/oddq-cpp-core-1445z-20261224/README.md
    role: source
  - path: research/experiments/oddq-cpp-core-1445z-20261224/MANIFEST-sha256
    role: manifest
  - path: research/experiments/oddq-cpp-core-1445z-20261224/MANIFEST-dependencies.txt
    role: manifest
date: 2026-12-24
---

# CPP-CORE（CORE 定理の完全証明と sec-sector CPP 閉形式）

## 主結果

K3193/K3194 が UW (K3179) ルート唯一の残存 open と特定した CPP
（対チャート積 V_a(Q) = v̂_a(Q)v̂_a(d−Q) の rank-1 構造、1100z §8-4）
について、その代数的本体を **proved** にした。

### §1 構造事実 m₂ = c*·g2^d（proved, 1行）

census structure の d の定義は d := dlog_{g2}(τ²) mod (q+1)
（oddq_census_q19.py structure()）。ゆえ τ² = g2^d·η^j
（η := g2^{q+1} ∈ GF(q)*）と書け、τ_K² = g2^{q+1} ∈ GF(q)* から

**m₂ = c*·g2^d,  c* := m₂·g2^{−d} ∈ GF(q)***.

当初の予想 m₂ = b·ω^{−d} は dlog で否定され、定義の確認が最速の
証明だった。

### §2-§3 z-分解と Z̃ ∈ GF(q)（proved）

sec 対 Q に対し z_a(Q) := det(Y₁,g_Q)det(Y₁,g_{d−Q})N(Y₁)(t_a+t(Q))
= κ⁴·η^{[Q>d]}·T(c₀,Q)·Z̃(c₀,Q)（κ⁴ は平方、[Q>d] 因子は類 index
wraparound: g_{(d−Q)%ncls} = g2^{d−Q}·η^{[Q>d]} 由来）。
Z̃(c,Q) := g_c⁴θ^{3c}(1−θ^{Q−c})(1−θ^{d−c−Q})g_d/D² は
Z̃^q = Z̃（指数が 3c に telescope）で GF(q) 値。

### §4 CORE 定理（proved; 主結果）

**全ての奇素数 q の norm model に対し、全類 c と対代表 Q
（Q ≢ c, d−c mod (q+1)）で χ(T(c,Q)·Z̃(c,Q)) = −χ(c*/2)**
（右辺は c, Q に依らない大域定数）。

証明: T = (1−θ^{Q−c})·W、W = (c*/2)g2^dθ^c(1−θ^{d−c−Q}) と分解
（X_c = c*g2^dθ^c、X̄_Q = c*g2^dθ^{d−Q} から）。T·Z̃ では
(1−θ^{Q−c}) と (1−θ^{d−c−Q}) が各2回現れるため、η 計算では
2乗され、平方根の符号曖昧性（η(1−θ^u) = ±… の ±）が構造的に
消える。指数計算は η(T·Z̃) = −χ(c*/2)·θ^{2h} = −χ(c*/2) に
collapse する（η(D^{−2}) = −1、g2^{d(q−1)} = θ^d、θ^{2h} = 1）。

**系（行レベル閉形式、proved）**: χ(z_a(Q)) = −χ(c*/2)·(−1)^{[Q>d]}。
数値: q=5..23、384 エントリで各 q 単一値、予測一致、0 例外。

### §5 CPP-SEC（sec-sector 対チャート rank-1, proved）

SEC-CHAR（K3176）+ v̂-規約から PP(a,Q) = χ(det(Y₁,g_Q)det(Y₁,g_{d−Q}))
= V_a(Q)、disc law（K3174/K3183）で (−1)^{ε₁(a,Q)} = γ_q(−1)^Qχ(t_a+t(Q))、
N-ANCHOR（K3190/K3191）で (−1)^{cls(Y₁^a)} = χ(N(Y₁^a))。合成して

**V_a(Q)·(−1)^{ε₁(a,Q)} = C_q·(−1)^{cls(Y₁^a)}·(−1)^Q·(−1)^{[Q>d]},
C_q := −γ_q·χ(c*/2)**

行因子 (−1)^{cls(Y₁^a)}（ANCHOR-SUM で錨取り替え不変）・対因子
(−1)^{Q+[Q>d]} への rank-1 分解。E2E 数値: 384 エントリ単一値、
0 例外。

### §6 K3194 との接続

κ≡1 は ξ(Q) = 1⊕[Q<h]⊕[(d−Q)%ncls<h] と同値で、K3194 の
SAME-HALF 閉形式そのもの（本キット規約で再検証 0 例外）。
CPP-SEC そのものには U-SWAP は不要（correctedPP までで完結）。

## 検証

verify_all.py（独立検証器、anchor_full.py の extract から全再計算、
1100z C1-C8 も再実行）: q=5..23 で CORE1 非有理 0、CORE2 全類
走査 0 失敗対、CORE3・E2E 384 エントリ単一値、KAPPA 0 失敗。
検証は証明の一部ではない。

## 残課題（T3-CF 組立の残余、両方とも有限で軽い）

※ 残課題1・2は K3196 (CPP-ASSEMBLY) で computed 閉包済み
（COMP-CF・TAN-CF。T3-CF の残る証明負担は RHO-TRANSFER
書き下ろし + EPS-XOR + COMP-CF + TAN-CF の証明に分解）。

1. **u-因子の ε₁(a,sP) 依存処理**: CPP-SEC を R := sP で代入すると
   残るのは (chN·(−1)^{P+sP})^{ε₁(a,sP)} のみ。対のみに依存する底の
   (a,P)-依存指数で、rank-1 のためには ε₁-行列の追加構造
   （disc law による ε₁(a,sP) = [γ_q(−1)^{sP}χ(t_a+t(sP)) = −1] の
   CORE 類似文字評価）が必要。
2. **接線列 isB=1**（P = τ_{ρa}）。
3. RHO-TRANSFER 本体の書き下ろし（K3193 残課題3）。
4. q=29..47 拡大（CORE・CPP-SEC 追試）。
