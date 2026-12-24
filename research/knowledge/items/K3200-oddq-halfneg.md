---
id: K3200
title: "HALF-NEG-REFUTED: K3197 が証明課題とした χ(c*/2) = −1 は全称主張として反駁（q=29 で χ(c*/2) = +1、q ≤ 250 で 18/50 失敗、軽量正確複製とフル幾何の両方で確認。q ≤ 23 の 7 連続成功は偶然）。ただし攻撃は無駄にならず、(1) K-STRUCT proved: c* = η^{k+1}（η = g2^{q+1} は GF(q)* の生成元・χ(η) = −1、k = (dlog_{g2}(τ²)−d)/(q+1)）、よって χ(c*/2) = (−1)^{k+1}χ(2) で HALF-NEG ⟺ (−1)^k = χ(2)、c* ∈ GF(q)*（K3195 の構造事実）の1行証明つき、(2) XI1-IDENT proved: ξ=1 の全対で g(P) = −χ(c*/2)·X(P)（PAIR-EQ + XIMATCH + CPP-SEC の C_q = −γχ(c*/2) の合成で χ(c*/2) の値に依らず成立）、(3) COMP-CF-UNIV: sec 列 S(a,P) = (−1)^{[crossed_a]}·(−χ(c*/2))^{ξ(P)}·g(P)（ξ=1 因子 proved、ξ=0 因子 ⟺ U-CF）——K3196 COMP-CF は χ(c*/2) = −1 のときかつそのときに限り成立し、q=29 では 56/210・q=31 では 210/240 の sec エントリが失敗するが失敗は ξ=1 対に完全限定（xi0 = 0）で修正版は 0 失敗、(4) TCFIX: 接線列も同一因子 (−χ(c*/2))^{ξ(P)} で修復（K3196 TAN-CF は q=29 で 4/15・q=31 で 14/16 失敗、いずれも ξ(P)=1 の接線対のみ、修正版 0 失敗、q=37（χ=−1）では元式が 0/19 でそのまま成立）、(5) U-CF は χ(c*/2) の符号に依存せず q=29,31,37 で 0 失敗（明示的 χ(c*/2) 因子が符号適応させる）で普遍候補として生存、(6) R1 COMP-RANK・B2 CPP-SEC・UC の検証範囲が q ≤ 37 に拡大（全 0 失敗）。単一因子 (−χ(c*/2))^{ξ(P)} が sec・接線の両列を修復する事実は残る証明（U-CF・接線機構）が同一の χ(c*/2)-チャート機構を共有することを強く示唆"
kind: proposition
status: proved (K-STRUCT: c* = η^{k+1} は純群論（tau_K² = η、τ² = g2^d·η^k）、χ(c*/2) = (−1)^{k+1}χ(2) と HALF-NEG ⟺ (−1)^k = χ(2) はその系、c* ∈ GF(q)* の1行証明つき。XI1-IDENT: ξ=1 対で g = −χ(c*/2)·X は PAIR-EQ（K3197 proved）+ XIMATCH（K3197 proved）+ C_q = −γχ(c*/2)（K3195 proved）+ d 奇数（K3177 proved）の合成で χ(c*/2) の値に依らず成立。検証は証明の一部ではない) + refuted (HALF-NEG χ(c*/2) = −1 の全称主張: q=29 で χ(c*/2) = +1 が決定的反例（フル幾何で確認、軽量複製と一致）。q ≤ 250 の 52 素数中 q ≥ 7 の 18/50 で失敗、q mod 8 全剰余類に失敗例、k は離散対数の準ランダム量で閉形式は期待できない。χ(c*/2) は素数ごとに K-STRUCT により O(q²) で計算可能な模型定数) + computed (COMP-CF-UNIV・TCFIX: q=29,31,37 で 0 失敗（CC/TC の失敗は ξ=1 に完全限定）、q ≤ 23 では χ(c*/2) = −1 より K3196 の元式に帰着。U-CF: q=29,31,37 で 0 失敗、computed 範囲は q=5..23,29,31,37 に拡大。R1/B2/UC/DODD/XICF/P1/M1 も q ≤ 37 で全 0 失敗。χ(c*/2) の q ≤ 250 表はキット outputs 参照)
topics: oddq, cprime, quadratic-character, chart, half-neg, xi-branch, comp-cf, tan-cf, u-cf, refutation, model-constant
aliases: [HALF-NEG-REFUTED, K-STRUCT, CSTAR-MEM, XI1-IDENT, COMP-CF-UNIV, TCFIX]
relations:
  - type: depends_on
    target: K3197
    note: "PAIR-EQ・XIMATCH・COMP-RANK（X(P)）と G-EQ 分解を出発点に使用。HALF-NEG は同項目が残課題1としたものだが本項目で反駁。ξ=1 分岐は XI1-IDENT として定数明示形に昇格し、残負担は U-CF のみに縮小"
  - type: depends_on
    target: K3195
    note: "CPP-SEC の定数 C_q = −γ_q·χ(c*/2)（proved）。XI1-IDENT の合成に使用。c* ∈ GF(q) の構造事実に1行証明を与えた"
  - type: depends_on
    target: K3177
    note: "d 奇数（proved）。PAIR-EQ の仮定として XI1-IDENT に使用"
  - type: related
    target: K3196
    note: "COMP-CF・TAN-CF の成立条件を確定: χ(c*/2) = −1 のときかつそのときに限りそのまま成立（q ≤ 23 はこの条件を満たしていた）。普遍形は COMP-CF-UNIV・TCFIX（本項目）"
  - type: related
    target: K3193
    note: "T3-CF sec 列の残る証明負担が『U-CF + RHO-TRANSFER』に、接線列が『TCFIX の証明』に確定。HALF-NEG は負担から除外（反駁済み・定数は計算する）"
  - type: related
    target: K3194
    note: "PAIR-UW（u[P]u[sP] = chN(−1)^{P+sP} = (−1)^{ξ(P)}）を q ≤ 37 で再検証（UC 0 失敗）"
artifacts:
  - path: research/experiments/oddq-halfneg-1605z-20261224/scripts/halfneg_light.py
    role: verifier
    note: "O(q⁴) 表不要の軽量正確複製（f・gen・τ = t^{q²}−t・g2・Klog をモデルと同一選択で再現）。q ≤ 23 で出版済み模型と (d, c*, χ(c*/2)) 完全一致、q=29,31,37 でフル幾何と一致"
  - path: research/experiments/oddq-halfneg-1605z-20261224/scripts/probe_halfneg_scan.py
    role: probe
    note: "q ≤ 250 走査（52 素数、7.7s）→ outputs/halfneg_scan.json"
  - path: research/experiments/oddq-halfneg-1605z-20261224/scripts/verify_halfneg.py
    role: verifier
    note: "フル幾何による決定的確認（q=29,31,37）。証明済みセット全通過、G1/CC/B1/TC は ξ=1 限定失敗、CCFIX/B1FIX/TCFIX/U0 は 0 失敗 → outputs/halfneg_full.json"
  - path: research/experiments/oddq-halfneg-1605z-20261224/scripts/probe_tcfail.py
    role: probe
    note: "TC 失敗行のパターン特定（ξ(P)=1 の接線対のみ・ratio = (−χ(c*/2))^{ξ(P)}）"
  - path: research/experiments/oddq-halfneg-1605z-20261224/notes/notes-1605z-halfneg.md
    role: proof
    note: "§1 K-STRUCT 証明、§2 軽量複製、§3 反駁、§4 XI1-IDENT 証明、§5 フル幾何確認表、§6 修正済み組立、§7 エピステミック区分、§8 残負担、§9 教訓"
  - path: research/experiments/oddq-halfneg-1605z-20261224/outputs/halfneg_scan.json
    role: data
    note: "q ≤ 250 の d・e・k・c*・χ(c*)・χ(2)・χ(c*/2)・HALF-NEG 表"
  - path: research/experiments/oddq-halfneg-1605z-20261224/outputs/halfneg_full.json
    role: data
    note: "q=29,31,37 の全検証カウンタ・ペア表（g vs X、ξ=1 対リスト）"
  - path: research/experiments/oddq-halfneg-1605z-20261224/README.md
    role: source
  - path: research/experiments/oddq-halfneg-1605z-20261224/MANIFEST-sha256
    role: manifest
  - path: research/experiments/oddq-halfneg-1605z-20261224/MANIFEST-dependencies.txt
    role: manifest
date: 2026-12-24
---

# HALF-NEG の反駁と ξ=1 分岐の閉包（K3200）

## 主結果

### §1 K-STRUCT（proved）

**c* = η^{k+1}**（η := g2^{q+1}、k := (e−d)/(q+1)、e := dlog_{g2}(τ²)、
d := e mod (q+1)）。証明: tau_K = g2^{(q+1)/2} ⟹ tau_K² = η、
m2 = τ²·η、τ² = g2^d·η^k ⟹ c* = m2·g2^{−d} = η^{k+1}。η は GF(q)* の
生成元（χ(η) = −1）なので

**χ(c*/2) = (−1)^{k+1}·χ(2)、HALF-NEG ⟺ (−1)^k = χ(2)**。

系: c* ∈ GF(q)*（c*^{q−1} = θ^d·θ^{−d} = 1）——K3195 の構造事実の
1行証明。また τ^{q−1} = w^e（w = g2^{(q−1)/2}）と書くと
HALF-NEG ⟺ τ^{q−1} = χ(2)·w^d（θ^d の2平方根の間の符号）。

### §2 HALF-NEG の反駁（refuted; 決定的反例）

**χ(c*/2) = −1 は q=29 で偽**（χ(c*/2) = +1、c* = 18、k = 22）。
フル幾何・軽量複製の両方で確認。q ≤ 250 で q ≥ 7 の 18/50 が失敗
（29, 31, 47, 59, 61, 67, 73, 79, 97, 113, 149, 157, 163, 167, 173,
191, 199, 229）。q ≤ 23 の 7 連続成功は偶然だった。χ(c*/2) は
素数ごとの計算可能な模型定数（O(q²)）であり普遍定数ではない。

### §3 XI1-IDENT（proved; 主結果）

**ξ=1 の全対で g(P) = −χ(c*/2)·X(P)。**
証明: ξ=1 で u[P] が約分で消え、g(P) = γ(−1)^P/(chN·C_q·(−1)^Q·
(−1)^{[Q>d]}) = −(−1)^{P+Q}/(chN·χ(c*/2)·(−1)^{[Q>d]})。PAIR-EQ より
(−1)^{P+Q} = −chN·(−1)^{[Q*≥h]+[Q≥h]}。XIMATCH（[Q≥h] = [Q>d]）で
g(P) = (−1)^{[Q*≥h]}·χ(c*/2) = −X(P)·χ(c*/2)。∎
（χ(c*/2) の値は不要——分岐恒等式は定数の値決定より強い。）

### §4 COMP-CF-UNIV と TCFIX（computed; ξ=1 因子は proved）

sec 列: **S(a,P) = (−1)^{[crossed_a]}·(−χ(c*/2))^{ξ(P)}·g(P)**
（ξ=1 因子 proved、ξ=0 因子 ⟺ U-CF）。
接線列: K3196 TAN-CF に同一因子 (−χ(c*/2))^{ξ(P)} を乗じた TCFIX。
フル幾何 q=29,31,37 で:

| | q=29 (χ=+1) | q=31 (χ=+1) | q=37 (χ=−1) |
|---|---|---|---|
| R1 COMP-RANK (proved) | 0/210 | 0/240 | 0/342 |
| G1 HALF-NEG 分岐 | 4/4 fail | 14/14 fail | 0/14 |
| CC COMP-CF (K3196) | 56/210 fail | 210/240 fail | 0/342 |
| CC 失敗の ξ=0 分 | 0 | 0 | 0 |
| CCFIX | 0/210 | 0/240 | 0/342 |
| U0 U-CF (ξ=0 対) | 0/11 | 0/2 | 0/5 |
| TC TAN-CF (K3196) | 4/15 fail | 14/16 fail | 0/19 |
| TCFIX | 0/15 | 0/16 | 0/19 |

CC/TC の失敗は ξ=1 に完全限定（TC の失敗行の接線対 P は ξ=1 対の
集合そのもの）。U-CF は χ(c*/2) の符号に依存せず生存。

## 意義

- K3197 残課題1「HALF-NEG の証明」は反駁により閉鎖（これ以上の
  証明投資は不要）。代わりに ξ=1 分岐が定数明示形で proved に。
- T3-CF sec 列の残負担が「U-CF + RHO-TRANSFER」に、接線列が
  「TCFIX の証明」に確定。単一因子が両列を修復する事実は
  U-CF と接線機構が同じ χ(c*/2)-チャート機構を共有することを
  示唆し、証明戦略を統一する。
- COMP-RANK・CPP-SEC・PAIR-UW の検証範囲が q ≤ 37 に拡大。
- 教訓: 小 q の連続成功は偶然たり得る。証明前に軽量複製で
  計算範囲を押し広げるべきだった（O(q⁴) 表なしで q ≤ 250 が 7.7s）。

## 検証

verify_halfneg.py（q=29,31,37、決定論的、出力はキット同梱 JSON と
byte-identical）。probe_halfneg_scan.py（q ≤ 250）。検証は証明の
一部ではない。
