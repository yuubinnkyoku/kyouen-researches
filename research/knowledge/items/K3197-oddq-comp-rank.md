---
id: K3197
title: "COMP-RANK: K3196 が computed とした組立残余 COMP-CF の rank-1 構造の全称証明——T1c（K3183 proved: c₂(ρa,P) ≡ ec1(a,Q)+h mod ncls）と WRAP 補題 m(c₂) = 1−m(ec1)（2h = ncls の純粋算術）で行依存が2つの pair-only 候補 X₀(P) = −(−1)^{[(d−Q)%ncls≥h]}（ε₁=0）・X₁(P) = (−1)^{[Q≥h]}chN(−1)^{P+Q}（ε₁=1）に落ち、PAIR-EQ X₀ = X₁ を5分岐場合分け（対代表 P ∈ [0,(d−1)/2]∪[d+1,(d+2h−1)/2]、d 奇数 K3177 proved、χ_{K*}(τ²) = τ^{q²−1} = −1 による1行再証明つき）で純粋算術として証明し、**全 sec エントリで S(a,P) = (−1)^{[crossed_a]}·X(P)、X(P) = −(−1)^{[(d−s(P))%ncls≥h]}（対因子の新規明示形）** を導出。sec 領域では P ≠ τ_{ρa} が T1c 系1で自動保証（s_map は対代表上対合）。さらに XIMATCH（ξ=1 対で [Q≥h] = [Q>d]、2ケース算術証明）と G-EQ 分解（PAIR-EQ+XIMATCH により g(P) = X(P) ⟺ HALF-NEG χ(c*/2) = −1〔ξ=1 対、q=7..23 で観測、q=5 は ξ=1 集合空（d = ncls−1）で非適用かつ χ(c*/2) = +1〕+ U-CF u[P] = (−1)^{[Q*≥h]+P+Q+[Q>d]}chN·γ_q·χ(c*/2)〔ξ=0 対、q=5..23 で 0 失敗、ξ=1 対では意図的に非成立〕）により、COMP-CF 全体の証明負担を2つの独立な pair-level スカラー主張に恰好分解。T3-CF sec 列の残る証明負担は RHO-TRANSFER 書き下ろし + HALF-NEG + U-CF に縮小"
kind: proposition
status: proved (WRAP 補題・PAIR-EQ・COMP-RANK・XIMATCH・G-EQ 分解は全て算術+既証明要素（T1c K3183、d 奇数 K3177、ξ 閉形式 K3181/K3183）の合成で模型計算不要。PAIR-EQ の5分岐場合分けは全奇数 d・全対の総当たり（q ≤ 47）でも機械検証済み——d 偶でのみ失敗し d 奇が本質。検証は証明の一部ではない) + computed (HALF-NEG χ(c*/2) = −1 を q=7..23 で観測——c* = m₂·g2^{−d} = η^{k+1}（η = g2^{q+1}、k = (dlog_{g2}(τ²)−d)/(q+1)）なので χ(c*/2) = χ(η)^{k+1}χ(2) であり k の構造決定が証明鍵。U-CF を ξ=0 対で q=5..23 全 0 失敗——u[P] は接線行 rP のチャート積 δ(rP,P)δ(rP,d−P) で、証明には接線行チャート構造（TAN-CF と同系の機構）が必要。HALF-NEG は K3200 で全称主張として反駁——χ(c*/2) = (−1)^{k+1}χ(2)（K3200 K-STRUCT proved）で k の偶奇が素数ごとに変わる。ξ=1 分岐は XI1-IDENT として proved 閉包し、sec 列の残る pair-level 負担は U-CF のみ)
topics: oddq, cprime, quadratic-character, chart, rank-one, comp-cf, pair-arithmetic, uw, cpp
aliases: [COMP-RANK, WRAP, PAIR-EQ, XIMATCH, G-EQ-DECOMP, HALF-NEG, U-CF]
relations:
  - type: depends_on
    target: K3196
    note: "COMP-CF の定式化と数値特定（行因子 (−1)^{[crossed_a]}、対因子 g(P)）。本項目はその rank-1 構造を proved に昇格し、g(P) 同定を HALF-NEG + U-CF に分解"
  - type: depends_on
    target: K3183
    note: "T1c 転移定理（c₂ ≡ ec1+h、proved）と系1（sec 型閉包: (a,sP) sec 型 ⟹ (ρa,P) sec 型）。WRAP 補題と sec 領域の P ≠ τ_{ρa} 保証に使用"
  - type: depends_on
    target: K3177
    note: "d 奇数（NEG バンドル proved）。PAIR-EQ の場合分けの本質的仮定。本キット §1 に χ_{K*}(τ²) = −1 による独立1行再証明"
  - type: depends_on
    target: K3181
    note: "ξ(P) 閉形式 [(P+h) mod ncls < (d−P−h) mod ncls]（proved）と EPS-XOR。XIMATCH・G-EQ 分解に使用"
  - type: related
    target: K3195
    note: "CPP-SEC（proved）と C_q = −γ_q·χ(c*/2) 定数。HALF-NEG は χ(c*/2) の値主張で、CPP-SEC の定数の符号を確定する"
  - type: related
    target: K3193
    note: "T3-CF の証明負担が本項目により『RHO-TRANSFER 書き下ろし + HALF-NEG + U-CF + TAN-CF』に縮小"
  - type: related
    target: K3179
    note: "UW ルート: sec 列の組立が rank-1 として proved、残るは2つの pair-level スカラー"
  - type: related
    target: K3200
    note: "HALF-NEG は K3200 で反駁（q=29 で χ(c*/2)=+1、q≤250 で52素数中18失敗）。ξ=1 分岐は XI1-IDENT（g(P) = −χ(c*/2)·X(P)、proved）として閉包し、sec 列の残る pair-level 負担は U-CF のみ"
artifacts:
  - path: research/experiments/oddq-comp-rank-1550z-20261224/scripts/verify_comprank.py
    role: verifier
    note: "統合検証器（DODD・SINV・XICF・W1・P1・R1・SEC・M1・G1・U0・UC）。全て extract から再計算"
  - path: research/experiments/oddq-comp-rank-1550z-20261224/scripts/probe_compc_proof.py
    role: probe
    note: "T1c 経由の導出プローブ（D1 導出・D2 PAIR-EQ・D3 G-EQ・D4 群サイズ）"
  - path: research/experiments/oddq-comp-rank-1550z-20261224/scripts/probe_pairq_arith.py
    role: probe
    note: "PAIR-EQ の全奇数 d 総当たり（q ≤ 47）。d 偶でのみ失敗"
  - path: research/experiments/oddq-comp-rank-1550z-20261224/scripts/probe_geq_split.py
    role: probe
    note: "G-EQ の ξ 分岐分解（ξ=1 算術・ξ=0 U-CF）"
  - path: research/experiments/oddq-comp-rank-1550z-20261224/scripts/probe_ucf.py
    role: probe
    note: "U-CF の全対テスト（ξ=1 対でのみ失敗——ξ=0 に限定する設計根拠）"
  - path: research/experiments/oddq-comp-rank-1550z-20261224/scripts/probe_x1_const.py
    role: probe
    note: "ξ=1 集合上の定数性の全奇数 d 総当たり（q ≤ 47、全て −1）"
  - path: research/experiments/oddq-comp-rank-1550z-20261224/outputs/comprank_q5_23.json
    role: data
    note: "7素数の検証カウンタ一式（全 0 失敗）"
  - path: research/experiments/oddq-comp-rank-1550z-20261224/notes/notes-1550z-comp-rank.md
    role: proof
    note: "§1 d奇数再証明、§2 WRAP、§3 PAIR-EQ 5分岐証明、§4 COMP-RANK、§5 XIMATCH、§6 G-EQ 分解、§7 エピステミック区分、§8 残負担、§9 教訓"
  - path: research/experiments/oddq-comp-rank-1550z-20261224/README.md
    role: source
  - path: research/experiments/oddq-comp-rank-1550z-20261224/MANIFEST-sha256
    role: manifest
  - path: research/experiments/oddq-comp-rank-1550z-20261224/MANIFEST-dependencies.txt
    role: manifest
date: 2026-12-24
---

# COMP-RANK（組立残余 rank-1 の全称証明と G-EQ の分解）

## 主結果

### §4 COMP-RANK（proved; 主結果）

K3196 が computed とした組立残余
S(a,P) := (−1)^{m(c₂)+[crossed_a]}·(−chN·(−1)^{P+Q})^{ε₁(a,Q)}
について、**全ての奇素数 q の norm model の全 sec エントリで**

**S(a,P) = (−1)^{[crossed_a]}·X(P),  X(P) := −(−1)^{[(d−s(P))%ncls ≥ h]}**

（行因子は crossed/parallel 指示子そのもの、対因子は対のみの明示形）。
証明は3つの部品の合成:

1. **T1c（K3183 proved）**: c₂(ρa,P) ≡ ec1(a,Q) + h (mod ncls)。
   sec 領域（Q ≠ τ_a）では系1により P ≠ τ_{ρa} が自動保証。
2. **WRAP 補題（proved; 算術）**: 2h = ncls より m(c₂) = 1 − m(ec1)。
   ε₁(a,Q) = 0 ⟺ ec1 = (d−Q)%ncls、= 1 ⟺ ec1 = Q なので
   X(a,P) := S·(−1)^{[crossed_a]} は2つの pair-only 候補
   X₀(P) = −(−1)^{[Q*≥h]}（ε₁=0）、X₁(P) = (−1)^{[Q≥h]}chN(−1)^{P+Q}（ε₁=1）
   のいずれか。
3. **PAIR-EQ（proved; 算術 + d 奇数）**: X₀(P) = X₁(P)。5分岐
   場合分け（対代表の陽パラメータ化 + Q = pair_of[(P+h)%ncls] の
   計算）。全奇数 d・全対の総当たり（q ≤ 47）でも 0 失敗
   （d 偶でのみ失敗——d 奇数 K3177 proved が本質）。

検証 R1: q=5..23、384 sec エントリ、0 失敗。

### §5 XIMATCH（proved; 算術）

ξ(P) = [Q ≡ P+h (mod ncls)]（K3181 proved 閉形式）のとき、
ξ=1 対では **[Q ≥ h] = [Q > d]**（2ケースの算術証明）。
全奇数 d 総当たり（q ≤ 47）: ξ=1 集合が空でない限り
(−1)^{1+[Q≥h]+[Q>d]} ≡ −1。

### §6 G-EQ 分解（proved 帰着; 残る2つのスカラー）

K3196 の g(P) = X(P) 同定は、PAIR-EQ + XIMATCH により

- **ξ=1 対 ⟺ HALF-NEG: χ(c*/2) = −1**
- **ξ=0 対 ⟺ U-CF: u[P] = (−1)^{[Q*≥h]+P+Q+[Q>d]}·chN·γ_q·χ(c*/2)**

の非交和に帰着。HALF-NEG は q=7..23 で観測（q=5 は ξ=1 集合空
[d = ncls−1] かつ χ(c*/2) = +1 で無矛盾）。U-CF は q=5..23 の
ξ=0 対で全 0 失敗（ξ=1 対では意図的に非成立——ξ=1 分岐に u[P] は
現れない）。

※1605z 追記: HALF-NEG は K3200 で反駁（q=29 で χ(c*/2) = +1。
q≤250 走査で52素数中18失敗。K-STRUCT proved: c* = η^{k+1}
（η = g2^{q+1}、k = (dlog_{g2}(τ²)−d)/(q+1)）により
χ(c*/2) = (−1)^{k+1}χ(2) で、k の偶奇が素数ごとに変わる。
q≤23 の7連続成功は偶然）。これを受け ξ=1 分岐は XI1-IDENT
「g(P) = −χ(c*/2)·X(P)（全 ξ=1 対）」として proved 閉包
（PAIR-EQ + XIMATCH + C_q (CPP-SEC) + d 奇数の合成で、χ(c*/2) の
値に依らず成立）。sec 列の残る pair-level 証明負担は U-CF のみ。

## 意義

- K3196 COMP-CF の rank-1 主張（行列の構造）が proved に昇格し、
  対因子の新規明示形 X(P) を得た。
- T3-CF sec 列の証明負担が「RHO-TRANSFER 書き下ろし + HALF-NEG +
  U-CF」に縮小（EPS-XOR は K3181 で既 proved）。
- HALF-NEG は CPP-SEC の定数 C_q = −γ_q·χ(c*/2) の符号確定にも効く。

## 検証

verify_comprank.py: DODD・SINV・XICF・W1・P1・R1・SEC・M1・G1・U0・UC、
q=5..23 全 0 失敗、決定論的（出力はキット同梱 JSON と byte-identical）。
検証は証明の一部ではない。

## 教訓（notes §9）

1. 出版済み assembly キットの verify_assembly.py が sys.argv[1:7]
   を使っており README の再現コマンドで q=23 が黙って落ちる erratum
   を本コミットで修正（outputs は全7素数分で内容は正しい）。
2. 行列 rank-1 主張は「転移定理で行依存を場合分け候補に落とす」+
   「候補間一致を算術の場合分けで閉じる」の2段階で証明できた。
3. 場合分け証明は全パラメータ総当たり（全奇数 d）と突合すると
   実装ミスが即座に露見する。
