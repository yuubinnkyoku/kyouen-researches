---
id: K3662
title: "定理 B2/B3/B4 — 域内バンド z = R−2, R−3, R−4 の R 普遍閉形式 (TL の下位ラング) と補題 SIG (バンド k のシグネチャ有限性)"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases: [Theorem B2, Theorem B3, Theorem B4, band-2 law, band-3 law, band-4 law, in-domain band ladder, Lemma SIG, signature finiteness, H(R,X,R-2), H(R,X,R-3), H(R,X,R-4), (2,1^r) band-4 family]
relations:
- type: builds-on
  target: K3646
  note: 外部入力は OV (域内 z ≥ R で H = 2(R mod 2)) と TL (K3660) のみ。B2 の B 子 = OV セル、B3/B4 の B 子 = TL または下位バンド セル
- type: builds-on
  target: K3660
  note: TL (band 1: H(R,X,R−1) = 1) の下位ラングとしてバンド 2/3/4 を決定。K3660 NEXT「z ≤ R−2 の帯の同型解析」の直接回答
- type: extends
  target: K3547
  note: K3547 OFFSET-0 の NEW (予想) セル H(σ,X,σ−2) (1-free → 0) と H(σ,X,σ−3) (1-free → 1 / has-1 → 2(σ mod 2) / all-ones → 0) が R = s インスタンスとして無条件証明化。R 普遍版はさらに全ての域内 R と z ∈ {0,1} 縁を含む
- type: related
  target: K3632
  note: TSI (H(R,X,z) = H(R−2,X,z−2)) は各バンドの値の R mod 2 周期性を与える。B2–B4 はこれと整合し、TSI が届かない z ∈ {0,1} 縁セル (B2: R=2,3 / B3: R=2,3,4 / B4: R=2..5) を明示的に決定
- type: related
  target: K3636
  note: K3636 残課題「in-domain top line (f_s, h_{s−1}) の法則化」(K3633 NEXT 3) への前進: バンド 2/3/4 の R 普遍法則は R = s と R = s−1 の top line セルを X 分類付きで決定
- type: related
  target: K3659
  note: MW3/L2 は域外 bound−3 対角線 (d−z = s−5)、本項目は域内バンド (z = R−k)。(z, d) 平面の相補る領域。B4 の例外族 (2,1^r) は E2 = (2,2,1^k) 型の単一例外族構造と同型だが域内では初出
artifacts:
- path: research/experiments/band234-ladder-1615z-20261228/PROOF-B234.md
  role: proof
  note: B2 (R 帰納・A子=TL・B子=OV) + B3 (A子=B2・B子=TL) + B4 (A子=B3・B子=B2・(2,1^r)/r1=1 例外族の安定性) + 補題 SIG ((k,R) 辞書式二重帰納) の完全証明
- path: research/experiments/band234-ladder-1615z-20261228/verify_b23.py
  role: verifier
  note: fail-closed。B2/B3/B4 census (s ≤ 16 各 12,185 セル bad=0) + SIG 整合性 (k=2..6, s ≤ 12, 13,230 セル 2,426 グループ 0 不一致) + cap プローブ + K3547 OFFSET-0 照合 + TAMPER 9/9 検出
- path: research/experiments/band234-ladder-1615z-20261228/engine.py
  role: code
  note: pin 952fcdae (dstab・twos-chain・threes-chain・grand-maxtoken・grand-unified・antiov キットと同一 blob)
- path: research/experiments/band234-ladder-1615z-20261228/xcheck_b23.py
  role: verifier
  note: 独立実装 (明示 dict メモ・別組成生成器・独立法則ポート): s ≤ 16 で 36,555 セル、s ≤ 20 で 138,042 セル bad=0
- path: research/experiments/band234-ladder-1615z-20261228/xcheck_b23.js
  role: verifier
  note: js エンジン (865b2f71 系 empty-fiber ショートカット) + 独立法則ポート: s ≤ 20 で 138,042 セル bad=0。両エンジン系で法則が成立 (域内セルは両エンジンで一致)
- path: research/experiments/band234-ladder-1615z-20261228/output/output_verify_b23.txt
  role: output
  note: ALL PASS の実行記録
date: 2026-12-28
---

## 定理 B2/B3/B4 (域内バンド 2/3/4 の R 普遍閉形式)

座標: H(R, X, z)、X = 空でない組成、s = s(X)、域内 = 1 ≤ R ≤ s。
**バンド k セル** := z = R−k (k=0 は OV 楔、k=1 は TL)。r1 = #1。

**定理 B2** (バンド 2): すべての X、1 ≤ R ≤ s に対し

- R = 1 → **1**
- R ≥ 2, 1 ∈ X → **2(R mod 2)**
- R ≥ 2, 1 ∉ X → **0**

**定理 B3** (バンド 3): すべての X、1 ≤ R ≤ s に対し

- R = 1 → **1**、R = 2 → **0**
- R ≥ 3, mixed (1 ∈ X ∧ ∃ part ≥ 2) → **2(R mod 2)**
- R ≥ 3, 1 ∉ X → **1**
- R ≥ 3, all-ones → **0**

**定理 B4** (バンド 4): すべての X、1 ≤ R ≤ s に対し

- R = 1 → **1**、R = 2 → **0**、R = 3 → **1** (X 非依存)
- R ≥ 4, 1 ∉ X → **2(R mod 2)** if 2 ∈ X、else **0** (全パート ≥ 3)
- R ≥ 4, all-ones → **2(R mod 2)**
- R ≥ 4, mixed, r1 = 1 → **1**
- R ≥ 4, X = (2, 1^r), r ≥ 2 → **1** (band-4 固有の例外族)
- R ≥ 4, mixed, r1 ≥ 2, X ≠ (2,1^r) → **2(R mod 2)**

### 証明の構造 (PROOF-B234.md・完全証明・外部入力は OV (K3646) と TL (K3660) のみ)

バンド k の子構造: **A 子 (x ≥ 2 のデクリメント) はバンド k−1 セル、
B 子 (1 の除去) はバンド k−2 セル、C 子はバンド k セル (R−1)**。
域内はすべての子で保存される (childR = R−1 ≤ s−1 = s(child))。

- **B2**: R 帰納。A 子 = TL (値 1)、B 子 = OV (値 2((R−1) mod 2))、
  C 子 = 1 ⊕ f2(R−1)。1 ∈ X なら オプション ⊆ {1, 2((R−1)mod2),
  1⊕2((R−1)mod2)} で mex = 2(R mod 2)、1 ∉ X なら {1} で mex = 0。
- **B3**: A 子 = B2 セル (値 2((R−1)mod2)·[1 ∈ Y]、1 ∈ Y ⟺ 1 ∈ X ∨ x=2)、
  B 子 = TL、C 子 = 1 ⊕ f3(R−1)。3 クラス (mixed / 1-free / all-ones) が
  それぞれ閉じた再帰を持つ。
- **B4**: A 子 = B3 セル、B 子 = B2 セル (値 2((R−1)mod2)·[r1 ≥ 2])。
  6 クラス (1-free×has2 / 1-free×all≥3 / all-ones / r1=1 / (2,1^r) r≥2 /
  その他 mixed) がそれぞれ閉じる。(2,1^r) 族は A 子が all-ones に落ち
  B 子値と C 子値 (0) で mex = 1 が安定する固有の例外構造。

### 補題 SIG (バンド k のシグネチャ有限性)

$$\mathrm{sig}_k(X) = (\min(r_1, \lfloor k/2 \rfloor),\ (c_j)_{2 \le j \le k-2},\ \varepsilon_{k-1})$$

(c_j = サイズ j パート数、ε_m = [∃ part ≥ m]) に対し、
**sig_k(X) = sig_k(X') ⟹ すべての域内 R で H(R, X, R−k) = H(R, X', R−k)**。
証明は (k, R) 辞書式二重帰納: A 子の族は「≥ k−1 のパートはすべて同一
シグネチャを生成する」で一致し、sig_{k−1}(Y_x)・sig_{k−2}(X∖1) の各成分は
sig_k から決定可能、C 子は sig_k 不変。k=2/3 の基底は TL/OV (X 非依存)。

帰結: 各バンド k の値は X の「サイズ k−2 までの切り詰め + 1 の個数
cap ⌊k/2⌋」のみに依存する。これが旧レーンの DEFm-Dn 則 (K3625 等) の
分類変数 (r, mu, minR, k…) がバンド番号とともに深くなる構造的理由を
一つの補題で説明する。cap の必要性は実測的分離で確認
(k=6: (1,1,9) と (1,1,1,9) はバンド 6 で 4 セル不一致、
(1,1,1,9) と (1,1,1,1,9) は全域一致)。

### 系

1. **K3547 OFFSET-0 の昇格**: K3547 予想の NEW セル
   (H(σ,X,σ−2) の 1-free → 0、H(σ,X,σ−3) の 3 クラス値) が
   R = s インスタンスとして証明化。境界セル H(1,(1),−1) = 1
   (σ=1 は C 手不在で平易式 2(σ mod 2) の適用外) と
   H(2,(2),−1) = 0 (K3547 注記「[2]@2 row −1 → 0」と一致) も
   R 普遍版の縁として明示。
2. **TSI 補完**: K3632 TSI は z ≥ 2 の R mod 2 周期のみを与える。
   B2–B4 は z ∈ {0,1} 縁を含む全 R の明示値を与え、周期 2 と整合。
3. **ラダーの見通し**: バンド 5 以降も同じ帰納構造 (A → k−1、B → k−2、
   C → k) で各バンドは有限クラス閉包を持つ (SIG 補題が X 側の有限性を
   保証)。クラス数はバンド番号とともに増えるため、個別法則化は
   バンド 5, 6 を次の候補とする。

### 検証 (verify_b23.py・fail-closed・ALL PASS)

- B2/B3/B4 census: s ≤ 16 全組成・全域内 R、各 12,185 セル bad=0。
- SIG 整合性: k=2..6, s ≤ 12、13,230 セル → 2,426 (k,R,sig) グループ、
  0 不一致。cap プローブ 5 組 (同 sig 4 組は全域一致、異 sig 1 組は
  4 セル不一致で分離を確認)。
- K3547 OFFSET-0 照合: R=s セル 1,827 個 bad=0 (境界 2 セル含む)。
- TAMPER 9 種 (法則摂動 8 + エンジン C-XOR 摂動 1) 全検出
  (bad = 1722/653/55/775/270/45/128/268/1108)。
- 独立検証: xcheck_b23.py (別コードパス実装) s ≤ 20 で 138,042 セル
  bad=0、xcheck_b23.js (js エンジン 865b2f71 系) s ≤ 20 で 138,042 セル
  bad=0。域内セルは両エンジン系で一致するため、法則は
  py (952fcdae) / js (865b2f71) 両系で成立。

### 備考

- 有限検証は転写エラーの安全網であり、全称主張の根拠ではない。
  全称側は人的証明 (外部入力: OV・TL、いずれも証明済み定理)。
- 用語の注意: 本項目の「バンド k」(z = R−k、域内) は K3636/K3637 の
  δ = d−z 対角線上の「band L」(域外アンカー・ラン長) とは別物。
- 11×11 には関与しない。verdicts 不消費・全 row adoption-pending
  scratch・WIN/LOSS 判定は chain owner 専権・check.py / build.py
  未実行 (PC 到達不可・scheduled task)。
