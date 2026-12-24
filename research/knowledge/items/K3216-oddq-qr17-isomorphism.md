---
id: K3216
title: "QR_17 同型の構成的証明 (computed): q=373 の関係コード R = K_atom^⊥ (dim 9・長さ 17) は 2 元 QR 符号 QR_17 と明示的に同型。Aut(R) は 17-cycle σ (orbit [0,1,5,9,13,14,10,6,2,16,3,7,11,15,12,8,4]) を含み (co-degree グラフ G₃ は 8-正則・co-degree {2:68 対, 3:68 対}・orbit backtracking で発見・σ(R)=R を全 512 語で直接検証)、σ による relabel で R は cyclic になり、R_cyclic は剰余集合 {1,2,4,8,9,13,15,16} circulant + all-ones から独立構成した QR_17 と符号集合として完全一致 (乗法子不要)。よって K_atom(q=373) = QR_17^⊥ が符号同型として確定し、K_atom 分類は 25 例外中 24 が同型レベル・残る重量分布同定は [15,6,6] (q=89) のみ"
kind: proposition
status: computed
topics: oddq, cprime, shadow, kernel, atoms, code, qr-code, isomorphism, automorphism, cyclic-code
aliases: [QR_17 isomorphism proof, q373 relation code is QR_17, 17-cycle automorphism, K_atom q373 determined]
relations:
  - type: strengthens
    target: K3215
    note: "q=373 = QR_17^⊥ の「重量分布一致による同定 (同型未証明)」を明示的同型写像つきの確定に強化。25 例外中 24 が同型レベルで確定 (残るは [15,6,6] at q=89)"
  - type: depends_on
    target: K3214
    note: "251-401 拡大センサスで発見された q=373 (dim 8・m=17) の kernel から計算"
  - type: related
    target: K3209
    note: "17 = h/11 (h=187=11·17)・m=17 は h の素因子。QR 符号 (剰余集合 mod 17) の出現はブロック長 h-整除則 (K3215) の理論化への最重要データ点"
artifacts:
  - path: research/experiments/oddq-census-ext-251-401-20261224/scripts/verify_qr_isomorphism.py
    role: verifier
    note: "co-degree グラフ構成 → Aut(G₃) の 17-cycle orbit backtracking → σ(R)=R 全語検証 → cyclic relabel → QR_17 との集合一致比較"
  - path: research/experiments/oddq-census-ext-251-401-20261224/outputs/qr_isomorphism.log
    role: data
    note: "実行出力 (co-degree {2:68,3:68}・G₃ 8-正則・σ orbit・σ(R)=R True・cyclic True・R_cyclic==QR_17 True)"
  - path: research/experiments/oddq-census-ext-251-401-20261224/notes/notes-2150z-addendum.md
    role: log
    note: "方法と結論の詳細・補足観察 (σ orbit 差分列の幾何的意味は未調査)"
date: 2026-12-24
---

# QR_17 同型の構成的証明 (q=373)

## 主張 (computed・構成的)

q=373 の関係コード R = K_atom^⊥ ⊂ GF(2)^17 (dim 9) は QR_17 と
明示的に同型である:

1. weight-5 語は 34 個。点対の co-degree (両点を含む weight-5 語
   の個数) は {2: 68 対, 3: 68 対}。G₃ (co-degree 3 の点対グラフ)
   は 8-正則。
2. 符号自己同型は co-degree を保存するので Aut(R) の 17-cycle は
   Aut(G₃) に含まれる。orbit backtracking (prefix 伸長時に
   (v_i, v_j) ∈ G₃ ⟺ (v_{i+1}, v_{j+1}) ∈ G₃ を枝刈り) で
   **17-cycle σ: orbit [0, 1, 5, 9, 13, 14, 10, 6, 2, 16, 3, 7,
   11, 15, 12, 8, 4]** を発見。σ(R) = R を全 512 語で直接検証 ✓。
3. 点 v_k ↦ k と relabel すると R は shift 不変 (cyclic) ✓。
4. **R_cyclic == QR_17** (剰余集合 {1,2,4,8,9,13,15,16} の
   circulant + all-ones から独立構成・512 語すべて一致・乗法子
   x ↦ ax は不要だった)。

よって K_atom(q=373) = R^⊥ ≅ QR_17^⊥ が**符号同型として確定**。
(q=269 の (E_5)^3 と合わせ) K_atom 分類は 25 例外中 24 が同型
レベルで確定し、重量分布同定どまりなのは [15,6,6] (q=89) のみ。

## エピステミック状態

有限対象の明示的同型 (決定的計算・再現済み)。全称主張なし。
σ orbit の差分列 (+1,+4,+4,+4,+1,−4,−4,−4,…) と原子の幾何
(pair classes) の関係は未調査。11×11 空盤 UNKNOWN 不変・
verdicts 不消費。
