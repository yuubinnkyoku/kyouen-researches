---
id: K3127
title: "予想 C の証明昇格と強制残部の閉形式(奇数 q ノルム模型、全奇素数 q で proved): K3052 予想 C(m=(q+1)/2 線側 σ 不変解はちょうど 1 拡散軌道 + ちょうど 1 双璧対の片割れ + 他は全か無か、シグネチャ (拡散軌道, 半分双璧対, メンバー) ↔ 解が全単射、個数 2(q−1)。旧 status: q≤17 検証・未証明)が K3079(Thm A'・Cor 1.1・分類定理 CL・Theorem E・Lemma R)+ K3126 Lemma TWIN-Δ の系として全奇素数 q で証明された。さらに K3052 §9 の open item「シグネチャから残りの軌道を決める閉形式」が明示式で得られた: y(t') = 1 + σχ_q(t'−τ)、σ = +χ(2)(−1)^{(q+1)/2}(偶パリティ拡散軌道選択)/−(奇パリティ)、t 値 t' の非拡散 M-対は χ_q(t'−τ) = σ なら全含、−σ なら全除外。2(q−1) が K1822 census 値であることも系として確定"
kind: proposition
status: proved
topics: [geometry, verification]
aliases:
- Conjecture C (K3052) is now PROVED for every odd prime q as a corollary of K3079 plus the K3126 bridge: by Thm A' the line-side m=h covers biject with the admissible (y,z) class systems; by CL the valid y at m = h are exactly the Theorem E family y(t') = 1 + sigma chi_q(t'-tau) (mixed value only on the tau twin pair, one spread orbit with y=2, all other M-pairs all-or-nothing); by Cor 1.1 the signcount is 2 (the twin z-entry is free by CC2 + the bridge, no mixed asymmetric pairs), so exactly 2 covers per E-y and census[h] = 2(q-1); translating through the coupling gives exactly one spread orbit, exactly one halved twin pair with a member choice, all-or-nothing elsewhere, and the signature bijection
- closed form (forced rest, PROVED): given the signature (spread orbit s, twin t-value tau, member), the sign is sigma = -rho = +chi_q(2)(-1)^{(q+1)/2} for the even-parity spread orbit (pattern (2,0)) and -chi_q(2)(-1)^{(q+1)/2} for the odd one (Lemma R), and every other non-spread M-pair with t-value t' is fully included iff chi_q(t'-tau) = sigma, fully excluded iff chi_q(t'-tau) = -sigma; this is the explicit parametrization of the sigma-invariant m=(q+1)/2 line-side witnesses relevant to K1732
- the only novel ingredient is the K3126 bridge (Theorem E parametrizes GEOMETRIC twins via K3071 t-values, CC2 applies to ALGEBRAIC twins); everything else is a read-down of published proved theorems (K3079 closed the line-side K1822 census; this item reads the m=h cell structure down to the x level) - an "overlooked closure" of the same type as the 2350z K3109 closure
- machine verification (independent orbit-level implementation, q in {3,5,7,11,13,17,19,23}, ALL PASS): C1 for each twin pair x each spread orbit exactly one sigma solves the class system (Sy_i) and it matches the Lemma R prediction; C2 all 2(q-1) constructed covers satisfy EVERY orbit-level cover condition directly (sum_j nmat[P][j] x_j = h for all 2(q+1) point orbits), are pairwise distinct, and the signature is recovered from x; C3 the full-pair character rule chi_q(t'-tau) = +-sigma; C4 completeness by pruned DFS full enumeration with SET equality at q <= 19 (q=19: 36 covers), and at q = 23 the 44 constructed covers match the published 1717z collapse census cell 44 (completeness follows from Cor 1.1 + CL being proved)
evidence: 導出は research/experiments/oddq-twin-bridge-0100z-20261224/notes/conjc-closure.md §2(proved 定理のみに依存)。機械検証 verify_twin_bridge_conjc.py C1-C4(q≤23、line_collapse.py・cl_explicit.py と独立の実装、collapse 機構を使わず nmat から直接)。
relations:
- type: extends
  target: K3052
  note: "予想 C を verified → proved に格上げ(全奇素数 q)。§9 open item 2 件(逆方向は K3126、閉形式は本項)を閉鎖"
- type: depends_on
  target: K3079
  note: "Thm A'(x ↔ (y,z))・Cor 1.1(census = Σ signcount)・CL(m=h の有効 y = Theorem E 族のみ)・Theorem E(明示族)・Lemma R(ρ 閉形式)が主幹"
- type: depends_on
  target: K3126
  note: "Theorem E の τ(幾何学的双璧、K3071 t 値)への CC2(代数的双璧)適用を正当化する唯一の新規要素"
- type: related
  target: K1822
  note: "線側 m=(q+1)/2 セル 2(q−1) の構造説明が予想から定理に格上げ"
- type: supports
  target: K1732
  note: "m=(q+1)/2 の σ 不変 witness の完全パラメトライズ(シグネチャ + 閉形式)が明示的に得られた"
artifacts:
- path: research/experiments/oddq-twin-bridge-0100z-20261224/notes/conjc-closure.md
  role: proof-note
  note: "予想 C の系証明(§2)、エピステミック位置づけ(§3)、機械検証設計(§4)、status(§5)"
- path: research/experiments/oddq-twin-bridge-0100z-20261224/scripts/verify_twin_bridge_conjc.py
  role: verifier
  note: "C1-C4(独立実装、q ∈ {3,5,7,11,13,17,19,23} ALL PASS)"
- path: research/experiments/oddq-twin-bridge-0100z-20261224/outputs/verify_twin_bridge_conjc.json
  role: output
  note: "全チェック結果(ALL PASS)"
---

# 予想 C の証明昇格と強制残部の閉形式

## 命題 (status: proved、全奇素数 q)

K3052 の予想 C が K3079 + K3126 の系として全奇素数 q で証明された。

1. **構造定理**: m = h の線側 σ 不変被覆 x は
   (i) ちょうど 1 拡散軌道、(ii) ちょうど 1 双璧対の片割れ
   (メンバー選択)、(iii) 他の全 M-対は全か無か、を満たし、
   シグネチャ (拡散軌道, 半分双璧対の t 値 τ, メンバー) ↔ x が
   全単射、個数 2·(q−1)/2·2 = 2(q−1)。
2. **閉形式 (強制残部)**: σ = ±χ(2)(−1)^{(q+1)/2}(拡散軌道の
   ラベルパリティで符号、Lemma R)として
   **y(t') = 1 + σχ_q(t'−τ)**、すなわち t 値 t' の非拡散 M-対は
   χ_q(t'−τ) = σ なら全含、−σ なら全除外。
3. 導出: Thm A' (x ↔ (y,z)) + CL (有効 y = Theorem E 族のみ) +
   Cor 1.1 (signcount = 2、τ 対の z は CC2+K3126 で自由)。
   **唯一の新規要素は K3126 ブリッジ**(幾何学的/代数的双璧の
   同一性)。他は published proved 定理の読み下ろし。

## 根拠

- 導出: キット notes/conjc-closure.md §2。
- 機械検証 (独立実装): C1 (σ の一意性 + Lemma R 一致)、
  C2 (2(q−1) 個の構成 x が全 2(q+1) 点軌道で軌道レベル被覆条件を
  直接満たす・相異なる・シグネチャ復元)、C3 (全含/全除外文字規則)、
  C4 (q≤19 全列挙 DFS との集合一致、q=23 構成 44 = 1717z 崩壊
  census 44)。q ∈ {3,5,7,11,13,17,19,23} ALL PASS。
- collapse 機構 (line_collapse.py・cl_explicit.py) を使わない
  nmat 直接実装で、K3079 検証器とは独立。

## 限界・今後

- 予想 C' (点側 z-kill、K3071) には影響しない(線側の結果)。
- 閉形式は m = h に特有 (CL により他の m に解なし)。
