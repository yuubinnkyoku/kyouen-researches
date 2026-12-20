---
id: K2736
title: "定理 RUNG-WITNESS (rung witness・6-subset drop 不変性と象限符号則) [PROVED]: 任意の k≥1・整数 A,B>0・θ=arg(A+Bi) に対し、6 点集合 S_r = {両極} ∪ rung_r の 6 個の 5 点部分集合はすべて box5 = 2·M_r = 2·N^k(|cos 2rθ|+|sin 2rθ|) ≥ 2·N^k を持ち (M_r = |x_r|+|H_r|、rc[r] = N^k·e^{−2irθ})、その値は 2rθ mod 2π の象限により +2g_{2r} (Q1) / +2f_{2r} (Q2) / −2g_{2r} (Q3) / −2f_{2r} (Q4) と同定される。証明: (i) rung 4 点の (u,v) は {(Q,P),(P,Q),(−P,−Q),(−Q,−P)} (P = x_r+H_r, Q = x_r−H_r) で各点が P・Q スロットを 1 つずつ持ち、任意の 1 点 drop 後も少なくとも一方の座標が ±M をともに残し span = 2M (極 drop は両座標とも ±M を持ち span = 2M)、(ii) g_{2r} = N^k(cos+sin)・f_{2r} = N^k(sin−cos) の象限展開。系 1 (k≥3): ep− (θ∈(π/(4k−3),π/(4k−4))) では r≤k−1 → +2g_{2r}・r=k → +2f_{2k}、ep+ (θ∈(π/(4k−4),π/(4k−5))) では r≤k−2 → +2g_{2r}・r=k−1,k → +2f — K2735 単原子達成則の達成側が 6k 個の構成的 witness で全称証明される (n=k の正確性・below 分類は別途有限列挙)。系 2: 窓境界 t = cot(π/(4k−4)) は 2(k−1)θ = π/2 の r=k−1 象限境界そのもので、**K2735 の k=20 ep+ 観測遷移 t* ∈ (24.177768, 24.177772) の正体は窓境界 cot(π/76) = 24.177770864938772** (prescan38-remote.json ep+ tRange 上端と厳密一致)。「ep+ の G 層」は窓ラベルの誤り (387/16 は ep− 側 spot・+2g38 は ep− 標準パターン)。機械検証: witness.js 197 spot (k=3..23 両窓・窓外 + 出版 prescan pinned spot + k=23 予測レーン) × 全 rung × 6 drop = 15,774 検査 allOK true・象限予測と BigInt 同定全一致 (+g 1858/+f 422/−g 206/−f 143)・2 回実行 byte 一致"
kind: proposition
status: proved
aliases:
- rung-witness-theorem
- 6-set-drop-invariance
topics:
- single-atom-law
- rung-witness
- quadrant-sign-rule
- window-boundary
- constructive-witness
- k-ladder
- rational-spot
- q0-family
relations:
- type: depends_on
  target: K2701
  note: GEN-K-ATOMID の座標-原子同一性 (rc[r] = N^{k−r}z̄^{2r}、u/v multiset = 符号付き原子) が土台。本項はその 6 点集合への応用で、rung 4 点の (u,v) ペア構造 (各点が P/Q スロットを 1 つずつ持つ) を新規に利用
- type: extends
  target: K2735
  note: K2735 単原子達成則 (k=6..23 有限 probe) の達成側を全称かつ構成的に証明 (各形式に 6 witness)。また K2735 の未解決「k=20 ep+ 窓内遷移の正体 (t* の理論値・どの subset が +2g38 を達成するか)」を解決: t* = cot(π/76) = 窓境界そのもの・witness は S_19 の 6 subset すべて。「窓内遷移」「ep+ の G 層」は窓ラベルの誤りであった (387/16 は ep− 側)。n = k の正確性・below 分類は引き続き有限列挙のまま
- type: related
  target: K2732
  note: 系 2 の境界値 g_{2k−2} = f_{2k−2} = N^k ('1') は K2732 の θ₀ 端点 degeneracy (R 族: θ₀ で g{X−2} = '1') と同一事実。K2732 は core 62 の構成的導出 (条件付き 7 形式)・本項は単原子 k 形式の構成的 witness で対象が補完的
- type: depends_on
  target: K2685
  note: 窓領域の定義 (ep− = (π/(4k−3), π/(4k−4))・ep+ = (π/(4k−4), π/(4k−5))) は定理 QG の構成に従う
artifacts:
- path: research/experiments/rung-witness-1355z-20261220/PROOF.md
  role: proof
  note: 定理 1 (6-subset drop 不変性)・定理 2 (象限符号則)・系 1 (窓パターン)・系 2 (窓境界 = k=20 t* 解決) の全称証明本文
- path: research/experiments/rung-witness-1355z-20261220/witness.js
  role: verification-script
  note: 単 spot 検査 (--k/--A/--B) と 197 spot battery (--verify)。box5 = 2·M_r の 6 drop 検査・象限予測 (浮動小数点・境界近傍 guard) と BigInt 原子同定の突合
- path: research/experiments/rung-witness-1355z-20261220/model.js
  role: support-script
  note: model_points/box5/cipow/rung_coords (s12-prescan kit と verbatim・sha256 56eaf81d…)
- path: research/experiments/rung-witness-1355z-20261220/outputs/witness-1355z.json
  role: verification-output
  note: allOK true・197 spot・15,774 drop 検査・象限別 +g 1858/+f 422/−g 206/−f 143・2 回実行 byte 一致 (sha256 9dc84c37…)
- path: research/experiments/rung-witness-1355z-20261220/README.md
  role: experiment-readme
- path: research/experiments/rung-witness-1355z-20261220/MANIFEST-sha256.txt
  role: manifest
- path: research/log/2026-12-20-rung-witness-1355z.md
  role: session-log
---

# 定理 RUNG-WITNESS (rung witness・6-subset drop 不変性と象限符号則) [PROVED]

## 主張

A, B ∈ ℤ、A, B > 0、N = A²+B²、z = A+Bi = √N·e^{iθ}、k ≥ 1。
6 点集合 S_r = {P_N, P_S} ∪ rung_r (r = 1..k) の 6 個の 5 点部分集合
(各点を 1 個ずつ除いたもの) は**すべて同一の box5 値**

  box5 = 2·M_r = 2·N^k·(|cos 2rθ| + |sin 2rθ|) ≥ 2·N^k

を持つ (M_r = |x_r| + |H_r|、rc[r] = (H_r, x_r) = N^k·e^{−2irθ})。
この値は 2rθ mod 2π の象限により符号付き原子に同定される:

| 象限 | M_r | box5 |
|---|---|---|
| Q1 (cos,sin ≥ 0) | +g_{2r} | +2g_{2r} |
| Q2 (cos ≤ 0, sin ≥ 0) | +f_{2r} | +2f_{2r} |
| Q3 (cos,sin ≤ 0) | −g_{2r} | −2g_{2r} |
| Q4 (cos ≥ 0, sin ≤ 0) | −f_{2r} | −2f_{2r} |

g_{2r} = N^k(cos 2rθ + sin 2rθ)、f_{2r} = N^k(sin 2rθ − cos 2rθ)。

## 証明の骨子 (全文は kit PROOF.md)

1. **恒等式**: rc[r] = am^{k+r}ap^{k−r} = N^k e^{−2irθ} (am = A−Bi,
   ap = A+Bi)。K2701 の代数導出と同一内容の三角表示。
2. **drop 不変性** (定理 1): rung 4 点の (u,v) は
   {(Q,P), (P,Q), (−P,−Q), (−Q,−P)} (P = x_r+H_r, Q = x_r−H_r)。
   各点は P スロットと Q スロットを 1 つずつ持つため、任意の 1 点を
   除いても少なくとも一方の座標 multiset {P,Q,−P,−Q} は +M と −M
   (M = max(|P|,|Q|) = M_r) をともに残し、その座標の span は 2M。
   極 drop は両座標とも {±P,±Q} を残し span = 2M。全座標値が
   [−M, M] にあるため box5 = 2M が確定。
3. **象限符号則** (定理 2): |cos|+|sin| の象限展開を g/f の定義と比較。

## 系 1 (窓パターン・単原子達成則の構成的証明)

k ≥ 3 で窓内の符号パターンは区間計算のみで確定:

- **ep−** (θ ∈ (π/(4k−3), π/(4k−4))): r ≤ k−1 → +2g_{2r}
  (2rθ < 2(k−1)·π/(4k−4) = π/2)、r = k → +2f_{2k}
  (2kθ ∈ (π/2, π/2·k/(k−1)) ⊂ (π/2, π))。
- **ep+** (θ ∈ (π/(4k−4), π/(4k−5))): r ≤ k−2 → +2g_{2r}、
  r = k−1 → +2f_{2k−2}、r = k → +2f_{2k} (いずれも
  2rθ ∈ (π/2, π) ⊂ Q2)。

よって K2735 の単原子達成則 (ep− = {+2g_{2r}: r≤k−1} ∪ {+2f_{2k}}・
ep+ = {+2g_{2r}: r≤k−2} ∪ {+2f_{2k−2}, +2f_{2k}}・各 k 形式) の
**達成側が全称かつ構成的に証明**される: 各形式にちょうど 6 個の
witness (S_r の 6 個の 5 点部分集合) が対応する。
n = k の正確性 (他の単原子形式が達成されないこと) と below (box_q0
より下) 分類は本定理の範囲外で、C(4k+2,5) 完全列挙 (prescan
k=6..22) による有限検証のまま。

## 系 2 (窓境界 = r=k−1 象限境界・k=20 t* の解決)

窓境界 θ = π/(4k−4) (t = cot(π/(4k−4))) では 2(k−1)θ = π/2 が
ちょうど成り、r = k−1 の witness 値は 2N^k
(g_{2k−2} = f_{2k−2} = N^k = '1'・K2732 の θ₀ degeneracy と同一事実)。

**K2735 の k=20 ep+ 観測遷移 t* ∈ (24.177768, 24.177772) の正体は
窓境界 cot(π/76) = 24.177770864938772** (bracket 内に含まれ、
prescan38-remote.json の ep+ tRange 上端 24.177770864938772 と厳密一致)。
したがって:

- 「k=20 ep+ のみ窓内遷移あり」という解釈は誤りで、t* は ep−/ep+
  境界そのもの (k によらず存在するが、B ≤ 20 spot 格子が境界の
  両側に spot を持つのは k=20 が初めてだったため観測された)。
- spot 387/16 (t = 24.1875 > 24.17777) は **ep− 側** spot であり、
  +2g38 は ep− 標準パターン (r = 19 → +g_{38})。「ep+ の G 層」
  「異常に厚い G 層」は窓ラベルの誤り。
- k=17..19 の「hi 境界近傍に G 層なし」も当然 (ep+ 内で r = k−1 は
  常に f)。

## 機械検証

witness.js (kit 同梱): 197 spot (k=3..23 × {ep−, ep+, 窓外 battery} +
出版 prescan pinned spot (k=20: 387/16, 411/17・k=21: 465/19, 471/19・
k=22: 294/11, 449/17) + k=23 予測レーン (648/23 ep−・641/23 ep+)) ×
全 rung × 6 drop = **15,774 検査・allOK true**。象限予測 (浮動小数点)
と BigInt 原子同定が全 rung で一致 (象限境界近傍は guard で skip)。
象限別内訳 +g 1858・+f 422・−g 206・−f 143 (Q3/Q4 の負原子は窓外
spot で出現・象限則の一般性を確認)。決定性: 2 回実行で byte 一致
(sha256 9dc84c37…)。

k=23 予測レーン (648/23・641/23) は事前登録予測 (K2735 log) の
単原子則部分を定理から直接確認: ep− は r≤22 → +g・r=23 → +f、
ep+ は r≤21 → +g・r=22,23 → +f (s44 prescan が singleIdents で
検証可能)。

## 意義と接続

- **単原子達成則が実験則から定理へ昇格** (達成側): k-ladder の
  全 k で各形式 6 witness が構成的に書ける。
- **窓の非対称 (G-pattern vs F-pattern) の正体**は 2rθ の象限符号
  のみに帰着。r = k−1 が窓をまたぐときだけ +g/+f が入れ替わり、
  境界で両者は 2N^k に一致するため遷移は連続。
- K2732 の core 62 構成的導出と対象が補完的 (条件付き 7 形式 vs
  単原子 k 形式)。K2732 の「恒等式ペア + 範囲内候補 + 支配」構成の
  単原子特別ケースが本項の 6-subset 構成に対応。
- 窓外 spot では象限則により −g/−f の負原子 witness も出現
  (k=8 t=2..3 で確認)。形式宇宙 (K2701) の負側の構造的意味付け。

## 限界・未解決

- n = k の正確性 (単原子形式の完全性) は有限列挙のまま
  (k=6..22 全 spot・k=23 は s44 prescan で検証予定)。
- below 分類 (witness 値が box_q0 より下である条件) は本定理の
  範囲外。窓内では witness 値 k 個が常に below であることが
  有限列挙で観測されているが、その全称証明は未解決。
- 11×11 空盤 UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## 根拠

- `research/experiments/rung-witness-1355z-20261220/`
  (PROOF.md + witness.js + model.js + outputs/witness-1355z.json +
  README + MANIFEST)。
- 入力: model.js (s12-prescan kit と verbatim・sha256 56eaf81d…)。
- 観測源: K2735 kit の singleprobe.js/ladder-run.js (k=20 ep+ 遷移
  bracket・k=6..23 sweep)。
