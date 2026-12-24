---
id: K3194
title: "SIG-PROOF / XI-INV: K3193 が残した有限符号恒等式 SIG の完全場合分け証明——flip 和は無条件にキャンセル（L1 FLIP-CANCEL: i・j の全単射性と c↦3−c の対合性から、σ_a の偶奇に依らず flip(Q) = flip(d−Q)、crossed/parallel は Σ に現れない）、wrap 和は類円周上の純組合せ論（L2 WRAP-SUM + L3 ANTIPODE-LEMMA: 対レップ順 P < y による4場合分け、case 3 は不可能・case 4 は mod 2 で吸収）、パリティ還元（L4+L5）で SIG の両辺は [Q=q2] に一致。同じ場合分けから XI-INV ξ(sP) = ξ(P) と ξ の新しい幾何学的閉形式 SAME-HALF（ξ(P) = [対 P の2類が類円周の同じ半分に属する]、K3181 閉形式と同値）が従い、対蹠移動の半分交換性から XI-INV は即座。これにより PAIR-UW は proved-in-framework（BRIDGE 初等 + case B proved + C2b proved + SIG proved）、XI-INV は proved に昇格し、UW (K3179) ルートの残る未証明内容は T3-CF (CPP) の1本のみに確定"
kind: proposition
status: proved (SIG・L1-L5・SAME-HALF・XI-INV は全て初等: L1 は場合分けなしの対合論法、L2-L5 は類円周 Z_ncls = 2h 上の初等整数論、使用する框架内事実は case B（K3181 接線類=錨類 proved + ρ の定義）・ANCHOR-SUM（K3181 の系、proved）・C2b（K3189 proved）・ξ 閉形式（K3181 §6.1、T1c から proved）・σ_a が {1,2} の置換（ANCHOR-SWAP、K3187 proved）のみ。予想に反し ξ(P)・β・crossed/parallel の場合分けは不要だった) + proved-in-framework (PAIR-UW: BRIDGE【derived/elementary、102/102】+ case B + C2b + SIG の合成、C2-EXIST フレーム前提込み。BRIDGE 本体の書き下ろしは RHO-TRANSFER の一部として残るが、その構成要素は全て proved 框内事実) + proved-as-implication (T3-CF + PAIR-UW + XI-INV ⟹ C5 + C8 において PAIR-UW・XI-INV が proved になったので、UW ルートの残る open 要素は T3-CF (CPP) 単独)
topics: oddq, cprime, quadratic-character, pair, antipodal, sign-identity, uw
aliases: [SIG-PROOF, XI-INV, SAME-HALF, FLIP-CANCEL, ANTIPODE-LEMMA]
relations:
  - type: depends_on
    target: K3193
    note: "SIG の主張（C14）・BRIDGE・case B の定式化・PAIR-UW 導出の枠組みは K3193。本項目は K3193 の残課題1「SIG の場合分けの書き下ろし」の完全回答で、残課題2（CPP）を UW ルート唯一の open 要素に残す"
  - type: depends_on
    target: K3181
    note: "case B と j の全単射性の根拠「接線類の組 = 錨類の組」（UNIF-HALFBIT proved）と ξ の閉形式（§6.1、T1c から proved）。SAME-HALF はこの閉形式と同値の新しい読み"
  - type: depends_on
    target: K3189
    note: "SIG の κ 因子 χ(κ₁κ₂) = −1（C2b、全ペアタイプ proved）"
  - type: related
    target: K3179
    note: "UW へのルート: PAIR-UW proved-in-framework + XI-INV proved により、UW ルートの残る未証明内容は T3-CF (CPP) の1本のみ（＋転移の書き下ろし）"
  - type: related
    target: K3187
    note: "L1 FLIP-CANCEL で σ_a が {1,2} の置換（恒等か互換）であることを使用（ANCHOR-SWAP proved）。σ_a の偶奇は flip の定義式を反転させるが両類で同時に反転するため和には効かない"
  - type: related
    target: K3183
    note: "ξ 閉形式の proved 源（T1c）。XI-INV と SAME-HALF は T1c の系の系にあたる"
  - type: related
    target: K3192
    note: "K3192 が確定した UW critical path がさらに短縮: RHO-TRANSFER の符号部分（SIG 含む）が全て proved 構成材で閉じ、残るは T3-CF (CPP) 単独"
artifacts:
  - path: research/experiments/oddq-sigproof-1600z-20261224/scripts/verify_sigproof.py
    role: verifier
    note: "補題ごとの独立検証器（L1-L4・SIG 分解形式・SIG 原形式 C14・X1-X5・構造不変式・場合センサス）。extract は vendored 1500z 検証器（C1-C8 も再実行）"
  - path: research/experiments/oddq-sigproof-1600z-20261224/outputs/sigproof_q5_23.json
    role: data
    note: "7素数 51対の per-pair 補題データ（q1/q2/y/case/flip/m/ξ・各補題の真偽）+ チェックカウンタ（全 0）"
  - path: research/experiments/oddq-sigproof-1600z-20261224/notes/notes-1600z-sigproof.md
    role: proof
    note: "証明ノート: §1 SIG の分解と L1-L5 の証明、§2 XI-INV と SAME-HALF、§3 帰結（PAIR-UW proved-in-framework・UW ルート残り T3-CF のみ）、§4 エピステミック区分表、§5 次の一手"
  - path: research/experiments/oddq-sigproof-1600z-20261224/README.md
    role: source
  - path: research/experiments/oddq-sigproof-1600z-20261224/MANIFEST-sha256
    role: manifest
  - path: research/experiments/oddq-sigproof-1600z-20261224/MANIFEST-dependencies.txt
    role: manifest
date: 2026-12-24
---

# SIG-PROOF / XI-INV（SIG の完全場合分け証明と ξ の幾何学的特徴付け）

## 主結果

K3193 が残した有限符号恒等式 SIG

  χ(κ₁κ₂)·(−1)^{m(Q)+m(d−Q)+flip(Q)+flip(d−Q)} = chN·(−1)^{P+Q}
  （Q = sP、χ(κ₁κ₂) = −1 は C2b proved）

が、次の5つの初等補題の合成として **proved** になった:

- **L1 FLIP-CANCEL**: flip(Q) = flip(d−Q)（和は偶数）。
  i は {Q, d−Q} → {1,2} の全単射（case B: K3181 接線類=錨類 +
  ρ の定義）、j は h-像 {P, d−P} → {1,2} の全単射（ANCHOR-SUM）、
  σ_a は {1,2} の置換。c ↦ 3−c の対合性で σ_a の偶奇に関係なく
  両 flip は一致する。**crossed/parallel の区別は Σ に現れない。**
- **L2 WRAP-SUM**: m(q1)+m(q2) ≡ [P≥h]+[y≥h] (mod 2)。
  q1 = (P+h) mod 2h（P の対蹠類）、q2 = (y+h) mod 2h（y の対蹠類）、
  y = (d−P) mod 2h、m(c) = [c ≥ h]。
- **L3 ANTIPODE-LEMMA (mod 2)**: [P≥h]+[y≥h] ≡ [Q=q2] (mod 2)。
  対レップ順 P < y による4場合分け: case 1（両下半分）と
  case 4（両上半分）は Q = q1、case 2（分割）は Q = q2、
  case 3 は P < y で不可能。case 4 では exact equality が
  2 ≠ 0 で破れるが mod 2 で成立（数値検証で exact 破れ 12 =
  case 4 出現数 12 と正確に一致）。
- **L4 PARITY**: P+Q ≡ h+[Q=q2] (mod 2)（q1 ≡ P+h、
  q2 ≡ d+P+h (mod 2)、d 奇）。
- **L5 HALF-PARITY**: 1+[q≡3 mod 4] ≡ h (mod 2)、h = (q+1)/2。

SIG の両辺はともに [Q=q2] (mod 2) に帰着する。予想されていた
ξ(P)・β・crossed/parallel の場合分けは不要だった。

## SAME-HALF（ξ の新しい閉形式）と XI-INV

- **SAME-HALF**: ξ(P) = [対 P の2類 {P, y} が類円周 Z_2h の
  同じ半分（両方 < h または両方 ≥ h）に属する]。K3181 閉形式
  ξ(P) = [q1 < q2] と L3 の場合分けで同値。
- **XI-INV**: 対蹠移動 c ↦ c+h は半分を入れ替えるので
  「同じ半分」は対不変。s-写像 = 対への対蹠移動ゆえ
  ξ(sP) = ξ(P)。∎

## 帰結

- **PAIR-UW: proved-in-framework**（C2-EXIST フレーム）:
  BRIDGE（初等、102/102）+ case B（proved）+ C2b（proved）+
  SIG（proved）。
- **XI-INV: proved**。
- UW 帰結 T3-CF + PAIR-UW + XI-INV ⟹ C5 + C8 のうち2本が
  proved になり、**UW (K3179) ルートの残る未証明内容は
  T3-CF (CPP) の1本のみ**に確定（転移本体の書き下ろしを除く）。

## 検証

verify_sigproof.py（q=5..23、51 対）: L1-L4・SIG 分解形式・SIG 原形式
（C14 積形式）・X1（K3181 閉形式の照合）・X2（XI-INV）・X3
（ξ(P) = [Q=q1]）・X4（像の順序）・X5（SAME-HALF）・構造不変式
（P < y、{Q,d−Q} = {q1,q2}、h-移動が対を対に写す）すべて 0 失敗。
場合センサス: case 1/2/3/4 = 12/27/0/12（case 3 は不出现＝証明どおり）。
検証は証明の一部ではない。

## 残課題

1. **CPP（= T3-CF）の証明**: UW ルート唯一の残存 open 要素。
   対チャート積 V_a(Q) = v̂_a(Q)v̂_a(d−Q) の構造、DISC-LAW との
   関係が有望。
2. RHO-TRANSFER 本体の書き下ろし（BRIDGE が第1ステップ、符号部分は
   全て proved 構成材で閉じた）。
3. q=29..47 拡大（T3-CF 追試。q=29, 31 は γ=−1）。
