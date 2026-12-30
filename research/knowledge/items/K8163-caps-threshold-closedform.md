---
id: K8163
title: CAPS w=3 ラダー閾値列の完全閉形式解 — q*_j = 2^j(2j+3) + ⌊j(j−1)/4⌋ (全 j ≥ 1)、cross(j+2) = 2^j(2j+1) + ⌊j(j−1)/4⌋ (全 j ≥ 2)。G3/G4 の全称化 (初等因数分解・整数 log2) により num/Δ 二分法が全 jk ≥ 4 で成立、K8062 定理W* が全 j で閉形式つきで確定
kind: theorem
status: proved
topics: [fixed-width, caps-counting, verification]
aliases: []
relations:
- type: extends
  target: K8062
  note: 定理W* の per-row 数学ゲート (G2 単一根位置・G3 N根計数・G4 マグニチュード) をすべて全称化し、閾値列を明示 2 項公式で確定。rank = 3 + #{j: q ≥ q*_j} の q 上限 (23573) が撤廃され全 q に (専有補題 K8060・全称との組合せ)
- type: extends
  target: K8156
  note: 定理2 (r ∈ μ±R) + 補題U を引用し、frac(μ) 場合分け代数 + margin ≥ 1/(2jk) > R (jk ≥ 501) + 直接符号チェック (jk=4..500) で ⌈r⌉ = ⌈μ⌉ を全 jk ≥ 4 で初決定。not_claimed「engine 閾値 q*_j (j ≥ 61) の値」を全 j で閉じる。成分 (U2a 多項式条件・H(jk)<−1・G/ρ 恒等式・U5a/U5b) を再検証
- type: extends
  target: K8089
  note: オフセット恒等式 ⌈r_n⌉−⌈r_c⌉ = 2^{jk−1} の別証明 (ceil 代数のみ・定理R の条件 (b)(c) 不要)。K8089 root 行 jk=23..60 が閉形式と完全一致
- type: closes
  target: K8068
  note: not_claimed「閾値比の漸近極限」を閉じる: q*_{j+1}/q*_j = 2(2j+5)/(2j+3) + O(j·2^{−j}) → 2、q*_j = j·2^{j+1}(1+3/(2j)+O(j·2^{−j}))
- type: extends
  target: K8145
  note: 全 jk 恒等式定理 (G1b: num = A·P/Q−(jk+3)、Δ = A·P/Q−(jk−3)) を組立に使用 (caps-qstar-row17-20 G1b と同内容)
- type: related
  target: K8159
  note: 出版 engine 行 q*_61..68・cross(63..70) が閉形式と完全一致 (CF1 回帰)。K8159 のコリジェンダム (K8155 小数転記ミス) は本キットに無関係
artifacts:
- path: research/experiments/caps-threshold-closedform-20261230/README.md
  role: proof
  note: 定理1–4・系1–3 の導出 (frac(μ) 4 ケース代数・⌈μ⌉ の閉形式化・G3 因数分解・G4 整数 log2・組立) とゲート表
- path: research/experiments/caps-threshold-closedform-20261230/scripts/verify_closedform_universal.py
  role: verifier
  note: CF1–CF11 fail-closed 検証器 (6958 per-jk 検査・チェックポイント分割)
- path: research/experiments/caps-threshold-closedform-20261230/output/closedform_verification.json
  role: data
  note: all_pass・新規 root 級決定整数 jk=71..500 (q*_69 = 83231709260577496892565、q*_498 ≈ 8.18e152)
- path: research/experiments/caps-threshold-closedform-20261230/MANIFEST.sha256
  role: manifest
  note: 内容ハッシュ
scope: "行プロファイル軸 (行内位置不使用)。w=3・全 j ≥ 1 (num) / j ≥ 2 (cross) の全称定理。w ≥ 4、d=1/d=0、11×11、ゲーム勝敗、jk=3 の cross 族、P の内部区間根構造 (K8148/K8164 レーン)、rank 組立自体の再証明は主張しない。j ≥ 69 の engine semantics は num/Δ レベル全称成立・行ごとの convention 適用確認は今後課題。"
evidence: "機械検証 ALL GATES PASS (~11 秒): CF1 全出版行回帰 (q* j=1..68・cross jk=4..70・K8089 root 38 行)、CF2 積形式 bigint 直接符号チェック P(⌈μ⌉−1) ≤ 0 < P(⌈μ⌉) 994 行 (jk=4..500 両族) + ⌈μ⌉=閉形式、CF3/CF3b frac(μ) 4 ケース公式と margin ≥ 1/(2jk) の base+step 多項式証明、CF4 普遍尾部 R < 1/(4jk) (m(jk) 増加・2^500 > 712·501⁴)、CF5 G3 係数恒等式 N·(2t−2fl−1) = 2^half·t(t−1)(2t−1)(3t−4fl−3)·O_n (jk=4..500・sympy tie 4..30)、CF6 G4 整数 log2 (jk=4..500) + 中心二項係数帰納 (2m+1)² ≥ 4m(m+1)、CF7/CF9 engine 直接値との照合 (jk=4..10・決定整数)、CF8 構造と漸近 (j ≤ 497)、CF10 jk=3 num 直接 (P_1 = t²−9t+6・Sturm・engine)、CF11 K8156 成分再検証 (補題U 多項式条件・H(jk)<−1 jk=4..300・H 単調標本・G/ρ 恒等式 jk=4..25・U5a/U5b)。"
---

## 改番記録 (2026-12-30・1500z レーン)

旧 id **K8160** (1600z レーン・14:34Z 出版) は、14:29:49Z 出版の
K8160-multi-pivot-terminal-parity (multi-pivot レーン) と id 二重使用の状態にあった
(1436z レーン監査ログ 2026-12-30-1436z-k8160-k8161-collision-audit.md が記録し、
改番判断を caps レーンに委ねていた)。先出版 (14:29:49Z) が K8160 を保持し、
後出版の本項目を **K8163** に改番、旧ファイル K8160-caps-threshold-closedform.md は
同日のコミットで削除した (K8149→K8161 解消と同じ再採番運用・AGENTS.md)。
数学的内容 (定理1–4・系1–3・スコープ) は改番時点で無変更。本文中の旧
「K8149 レーン」表記 (caps-root-structure2) は第 2 回改番に合わせ K8164 レーンに
更新した。K8160 は今後 multi-pivot-terminal-parity を指す。

q ≥ 4 (t = q−1)、w = 3 に対する全称定理。**K8062 定理W* の閾値列が
明示 2 項公式で完全決定**され、裏付く二分法が全称化される。

**定理1 (閉形式)**: 全 j ≥ 1 で q\*_j = 2^j·(2j+3) + ⌊j(j−1)/4⌋、
全 j ≥ 2 で cross(j+2) = 2^j·(2j+1) + ⌊j(j−1)/4⌋。
root 級では ⌈r_n(jk)⌉ = 2^{jk−2}(2jk−1) + K、⌈r_c(jk)⌉ =
2^{jk−2}(2jk−3) + K、K = ⌊(jk−2)(jk−3)/4⌋ − 1 (両族共通・全 jk ≥ 4、
num は jk=3 も)。j=1..68 の全出版 engine 行・K8089 root 行 38 行と
完全一致。

**定理2 (G3 全称化・新)**: N = 2t(2t−1)Q(t) − (t−1)(t+1)Q(t+1) =
2^half·t(t−1)(2t−1)·O_n(t)·(3t−4fl−3)/(2t−2fl−1) が t ≥ jk で
正。A/Q は全 jk ≥ 2 で [jk, ∞) 上狭義単調増加。per-row Sturm G3 は
不要に。

**定理3 (G4 全称化・新)**: A(t\*)/Q(t\*) ≥ jk+5・A(tc)/Q(tc) ≥ jk−1
(全 jk ≥ 4)。中心二項係数下界の帰納ステップは正確恒等式
(2m+1)² ≥ 4m(m+1)。

**定理4 (二分法全称化)**: 全 jk ≥ 4 で num ≤ −1 / ≥ 2 が t\* で、
Δ ≤ −2 / ≥ 2 が tc で分かれる (組立: 補題U + G1b 恒等式 + 定理2/3 +
整数性)。engine 読みにより rung (j+2,1) が Φ(3) を超える ⟺
q ≥ 2^j(2j+3)+⌊j(j−1)/4⌋ が**全 j ≥ 1** で成立。

**系**: (1) rank = 3 + #{j: q ≥ q\*_j} が全 q に拡張 (K8060 専有補題
(全称) + K8062 組立)。 (2) オフセット恒等式の別証明 (ceil 代数のみ)。
(3) 閾値比 → 2 (K8068 not_claimed 解決)。

主張しないこと: w ≥ 4、d=1/d=0、11×11、ゲーム勝敗、jk=3 cross、
rank 組立自体の再証明。j ≥ 69 の行ごとの engine convention 適用確認
(G5 相当) は今後課題 (閉形式により O(1))。

[証明・検証](../../experiments/caps-threshold-closedform-20261230/README.md)
