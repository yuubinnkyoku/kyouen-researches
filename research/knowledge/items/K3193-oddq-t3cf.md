---
id: K3193
title: "T3-CF / PAIR-UW: T3(a,P) = E[a][sP]·E[ρa][P] の明示的 rank-1 閉形式 T3 = χ(κ₁(a))·(−1)^{cls(Y_{σ(2)}^a)+1}·γ_q^{ξ(P)}·(−1)^P·u[P]（行因子=スワップ錨のクラスパリティ、対因子=γ_q^{ξ}·(−1)^P·u[P]。1100z §8-4「チャート rank-1 恒等式」の完全に明示的な形。C5/T3-RANK1 を「rank-1 が存在する」から「因子はこれ」へ強化）・PAIR-UW u[P]·u[sP] = chN·(−1)^{P+sP}（UW ルートの残内容が T3-CF + PAIR-UW の2本に確定: T3(a,P)T3(a,sP) = chN が初等帰結）・BRIDGE（per-class スワップチャート橋、随伴恒等式+ext flip から初等）・SIG（PAIR-UW を C2b proved + 有限符号場合分けに帰着）・ANCHOR-SUM cls(Y₁)+cls(Y₂) ≡ d（K3181 接線類=錨類の系、proved）・XI-INV ξ(sP) = ξ(P)・CPP（§8-4 の正確な定式化）。検証は独立検証器で q=5..23 全 0 失敗（C9 435 + C10/C11/C14 各51 + C12 51行 + C13 102类）"
kind: proposition
status: computed (T3-CF 435/435・PAIR-UW 51/51・SIG 51/51・XI-INV 51/51、q=5..23、独立検証器が census/模型から全再計算。γ_q^{ξ(P)} 因子が対依存として実効するのは γ=−1 かつ ξ 混合の q=17,19 のみ——q=11 は ξ≡1 で一様=ゲージ、γ=+1 素数は不変。全称主張はしない。1600z 追記: SIG は K3194 で完全場合分け proved、XI-INV は K3194 で proved、PAIR-UW は K3194 により proved-in-framework に昇格——本項目の computed 部分で残るのは T3-CF 本体のみ。1445z 追記: T3-CF の sec-sector（CPP-SEC）は K3195 で proved 化、T3-CF 本体の残りは u-因子の ε₁(a,sP) 依存処理と接線列 isB=1 のみ) + derived (BRIDGE: 随伴恒等式 det(μx,y) = det(x,μ^q y)・ext flip・スワップ定義から初等、102/102 で値検証。PAIR-UW の導出: BRIDGE + 対類の h シフト（対 sP の類は h シフトで対 P の類）+ case B（cls(Y₁^{ρa}) は ra の接線類ゆえ対 sP の類、K3181 接線類=錨類から定理として成立）+ C2b【proved: K3189】で κ 因子が χ(κ₁κ₂) = −1 に確定し、残るのは有限符号恒等式 SIG の場合分けのみ【1600z: SIG は K3194 で proved、よって PAIR-UW は proved-in-framework】) + proved (ANCHOR-SUM: K3181 UNIF-HALFBIT の「接線類の組 = {cls(Y₁), cls(Y₂)}」【C≠0 は VIETA 鎖、C=0 は K3185/K3186】+ 接線2類が対 τ_a を構成、から従う系。d は奇、τ_a = min(cls(Y₁), d−cls(Y₁))、case B の根拠) + proved-as-implication (T3-CF + PAIR-UW + XI-INV ⟹ C5 + C8: T3(a,P)T3(a,sP) = γ^{ξ(P)+ξ(sP)}·(−1)^{P+sP}u[P]u[sP] = chN。UW (K3179) ルートの残内容は T3-CF + PAIR-UW の2本に確定【1600z: PAIR-UW・XI-INV が K3194 で proved になったので残る open は T3-CF (CPP) の1本のみ】)
topics: oddq, cprime, quadratic-character, anchor, chart, rank-one, uw, pair
aliases: [T3-CF, PAIR-UW, BRIDGE, SIG, XI-INV, ANCHOR-SUM, CPP]
relations:
  - type: depends_on
    target: K3181
    note: "T3・E・u・ξ・γ_q・ê/ext の定義と RHO-TRANSFER 導出式（T3-CF ⟺ CPP への帰着で使用）、C5/C8 の検証データが土台。1100z §8-4 残課題「チャート rank-1 恒等式」は本項目の CPP として完全に明示化された（V_a 単独では非 rank-1、スイッチ必須という 1100z 観察と整合）"
  - type: depends_on
    target: K3189
    note: "PAIR-UW 導出の κ 因子 χ(κ₁κ₂) = −1 は C2b（全ペアタイプ proved）。case B が常に成立するため κ 因子は C2b そのものになる"
  - type: related
    target: K3179
    note: "UW へのルート: T3-CF が C5 (T3-RANK1) を与え、T3-CF + PAIR-UW + XI-INV が C8 (T3-UW) を与える。UW (K3179) の残る証明負担は T3-CF と PAIR-UW の2本（＋転送の書き下ろし）に確定"
  - type: related
    target: K3187
    note: "行因子の σ(2) と BRIDGE の κ_i^a・σ は ANCHOR-SWAP の定義・存在（PHI-EQV + C2-EXIST）。ANCHOR-SUM は cls(Y_i^{ρa}) = cls(Y_{σ(i)}^a)+h と併せて ρ 不変のクラス構造を完結させる"
  - type: related
    target: K3183
    note: "対因子の ξ(P) は T1c から proved の閉形式（K3181 §6.1）。XI-INV ξ(sP) = ξ(P) は閉形式からの有限場合分けで導出可能（書き下ろし軽微な残課題）"
  - type: related
    target: K3185
    note: "ANCHOR-SUM の C=0 側（接線類 c₀ = cls(Nu) = cls(Y₁)）と case B の根拠となる「接線類 = 錨類」事実の proved 化"
  - type: related
    target: K3186
    note: "ANCHOR-SUM の C=0 第2接線類 c₁ = cls(Y₂) 側。両接線類が錨類と一致することで全行の {cls(Y₁), cls(Y₂)} = {τ_a, d−τ_a} が確定"
  - type: related
    target: K3188
    note: "σ = crossed/parallel の特徴づけ PAR-CHAR（σ = id ⟺ ペア内ちょうど1つの C0+ 行）。T3-CF 行因子の σ(2) 分岐は q=17/23 の parallel 行でのみ現れ、これが行因子特定の鍵だった"
  - type: related
    target: K3191
    note: "行因子 (−1)^{cls(Y_{σ(2)})+1} = −χ(N(Y_{σ(2)}^a))（N-ANCHOR-GEN: χ(N(y)) = (−1)^{cls(y)}、全 y ∈ K*）。T3-CF の行因子はノルム文字の言語で読める"
  - type: related
    target: K3192
    note: "K3192 が特定した「唯一の残存未証明要素 = 単一行チャート rank-1 恒等式（§8-4）」の明示的形式が T3-CF。R(a,P) = f(a)g(P) の候補特定という K3192 の次の一手に直接回答（f = χ(κ₁)(−1)^{cls(Y_{σ(2)})+1}、g = γ^{ξ}(−1)^P u[P]）"
  - type: related
    target: K3194
    note: "本項目の残課題1「SIG の場合分けの書き下ろし」が K3194 で完了（SIG proved・XI-INV proved・SAME-HALF 閉形式）。PAIR-UW は proved-in-framework に昇格し、UW ルートの残る open 要素は T3-CF (CPP) の1本のみに確定"
  - type: related
    target: K3195
    note: "本項目の残課題2「CPP の証明」の sec-sector が K3195 で proved（CORE 定理 χ(T·Z̃) = −χ(c*/2) + CPP-SEC: V_a(Q)·(−1)^{ε₁(a,Q)} = C_q·(−1)^{cls(Y₁^a)}·(−1)^Q·(−1)^{[Q>d]}、SEC-CHAR + disc law + N-ANCHOR との合成）。T3-CF 組立の残余は u-因子の ε₁(a,sP) 依存処理と接線列 isB=1 のみ"
artifacts:
  - path: research/experiments/oddq-t3cf-1500z-20261224/scripts/verify_t3cf.py
    role: verifier
    note: "独立検証器（1100z 検証器 + per-entry ダンプ + C9 T3-CF/C10 PAIR-UW/C11 XI-INV/C12 ANCHOR-SUM/C13 BRIDGE/C14 SIG）。census/模型から全再計算、1100z outputs 不使用。C1-C8 も extract 内で再実行"
  - path: research/experiments/oddq-t3cf-1500z-20261224/outputs/t3cf_q5_23.json
    role: data
    note: "7素数の per-entry ダンプ（E, T3, vhat, entry ingredients, rowdata, u/ξ/s_map/κ/σ）+ チェックカウンタ（全 0）"
  - path: research/experiments/oddq-t3cf-1500z-20261224/notes/notes-1500z-t3cf.md
    role: proof
    note: "証明ノート: §1 発見経路（γ^{ξ} 補正の同定）、§2 T3-CF、§3 PAIR-UW と UW 帰結 + §3.1 導出（BRIDGE + h シフト + case B + C2b + SIG）、§4 ANCHOR-SUM（系証明）、§5 XI-INV、§6 CPP への分解、§7 エピステミック区分表、§8 残課題"
  - path: research/experiments/oddq-t3cf-1500z-20261224/README.md
    role: source
  - path: research/experiments/oddq-t3cf-1500z-20261224/MANIFEST-sha256
    role: manifest
  - path: research/experiments/oddq-t3cf-1500z-20261224/MANIFEST-dependencies.txt
    role: manifest
date: 2026-12-24
---

# T3-CF / PAIR-UW（T3 の明示的 rank-1 閉形式と対レベル UW 恒等式）

## T3-CF（computed, 435/435, q=5..23）

**T3(a,P) = E[a][sP]·E[ρa][P] = χ(κ₁(a)) · (−1)^{cls(Y_{σ(2)}^a)+1}
· γ_q^{ξ(P)} · (−1)^P · u[P]**

σ(2) = 1（crossed）/ 2（parallel）。行因子・対因子とも名前付き既知対象
のみ（χ(κ₁)、錨クラスパリティ = χ(N(Y_{σ(2)}))、σ、γ_q、ξ(P)、u[P]）。
C5 (T3-RANK1) の強化。γ_q^{ξ(P)} 因子は q=17/19 でのみ対依存として
実効検証される（q=11 は一様=ゲージ、γ=+1 素数は不変）。

## PAIR-UW（1600z 時点で proved-in-framework、K3194）

**u[P]·u[sP] = chN·(−1)^{P+sP}**（数値 51/51 + K3194 により
BRIDGE + case B + C2b + SIG の合成で proved-in-framework）。

T3-CF + PAIR-UW + XI-INV（ξ(sP) = ξ(P)、K3194 で proved）から
T3(a,P)·T3(a,sP) = γ^{2ξ(P)}·chN = chN（C8/T3-UW の全内容）。
UW (K3179) ルートの残内容は T3-CF + PAIR-UW の2本に確定していたが、
**K3194 により PAIR-UW・XI-INV が proved になり、残る open は
T3-CF (CPP) の1本のみ**。

### 導出スケッチ（既証明要素 + SIG の場合分けのみ未完）

a = rP、ra = ρ(a) = r_{sP}。u[P] = v̂_a(P)v̂_a(d−P)、
u[sP] = v̂_{ra}(sP)v̂_{ra}(d−sP)。

**BRIDGE**（初等、102/102）: v̂_{ra}(c) = χ(κ_{i(c)}^a)(−1)^{m(c)+flip(c)}
·chN·v̂_a((c+h) mod ncls)（随伴恒等式 + ext flip）。
対 sP の両類の h シフトは対 P の両類なので、v̂_a 側が u[P] に集約:
u[sP] = χ(κ_{i(sP)}κ_{i(d−sP)})(−1)^{Σm+Σflip}·u[P]。
**case B は常に成立**（cls(Y₁^{ra}) は ra の接線類 = 錨類で、ra の接線対
は sP）ゆえ κ 因子 = χ(κ₁κ₂) = −1（**C2b, K3189 proved**）。
残る符号恒等式が **SIG**（C14, 51/51）:
m(sP)+m(d−sP)+flip(sP)+flip(d−sP) ≡ 1 + [q≡3 mod 4] + P + sP (mod 2)。
**K3194 で proved**: 予想に反し ξ(P)・β・crossed/parallel の場合分けは
不要で、flip 和は無条件キャンセル（L1）、wrap 和は対蹠円上の
4場合分け（L2+L3）、パリティ還元（L4+L5）で両辺 [Q=q2] に一致。

## ANCHOR-SUM（proved; K3181 の系 + 数値 51/51）

**cls(Y₁^a) + cls(Y₂^a) ≡ d (mod ncls)**、
{cls(Y₁), cls(Y₂)} = {τ_a, d−τ_a}、d は奇。
K3181「接線類の組 = {cls(Y₁), cls(Y₂)}」（C≠0: VIETA 鎖、C=0: K3185/
K3186）+ 接線2類が対 τ_a を構成、から従う。case B の根拠。

## CPP（T3-CF ⟺ の正確な形; §8-4 の定式化）

RHO-TRANSFER + E[a][Q] = v̂_a(sc_Q)u[Q]^{ε₁} により T3-CF は

chN·(−1)^{m+isB+flip}·V_a(sP)·u[sP]^{ε₁}·u[P]^{ε₂}
= (−1)^{cls(Y_{σ(2)})+1}·γ^{ξ(P)}·(−1)^P·u[P]

に等価（V_a(Q) := v̂_a(Q)v̂_a(d−Q) = 行 a の対チャート積）。
V_a 単独では rank-1 でない（1100z 観察どおりスイッチが必須）。
CPP が per-(a,P) の有限証明対象。

## 検証

verify_t3cf.py（独立検証器、模型から全再計算）: q=5..23 で
C9 435・C10 51・C11 51・C12 51行・C13 102类・C14 51、全 0 失敗。
1100z C1-C8 も extract 内で再実行され全 0 失敗。検証は証明の一部ではない。

## 残課題

1. ~~SIG の場合分けの書き下ろし~~ **完了（K3194、1600z）**。
   PAIR-UW proved-in-framework・XI-INV proved・SAME-HALF 閉形式。
2. **CPP の証明** — sec-sector は **完了（K3195、1445z）**:
   V_a(Q)·(−1)^{ε₁(a,Q)} = C_q·(−1)^{cls(Y₁^a)}·(−1)^Q·(−1)^{[Q>d]}
   （CORE 定理 χ(T·Z̃) = −χ(c*/2) を SEC-CHAR + disc law + N-ANCHOR
   と合成して proved、C_q := −γ_q·χ(c*/2)）。T3-CF 組立の残余は
   u-因子の ε₁(a,sP) 依存処理（disc law による CORE 類似の文字評価が
   有望）と接線列 isB=1 のみ。
3. RHO-TRANSFER 本体の書き下ろし（BRIDGE はその第1ステップ）。
4. q=29..47 拡大（γ=−1 素数での T3-CF 追試が特に価値高い）。
