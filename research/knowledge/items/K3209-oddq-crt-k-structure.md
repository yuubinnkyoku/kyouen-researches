---
id: K3209
title: "CRT k-structure 補題: E3K (dim ker B = 2k・3k | h = (q+1)/2 ⟺ 6k | q+1) と mod-24 ヒューリスティック (dim > 0 ⟺ q ≡ 11 or 17 mod 24・影例外 {11,17,41,59,83,89}) の交差 — (A) k ≡ 0 (mod 4) は q ≡ 23 (mod 24) を強制し両陽性クラスと非両立 (mod-24 の下で dim = 8, 16, 24, … は決して起きない)、(B) q ≡ 17 (mod 24) は k 奇数のみ許容、(C) q ≡ 11 (mod 24) は k 奇数または k ≡ 2 (mod 4)。既知 6 例外は 6/6 整合。正誤: 「k=4 は q=107」は二重に誤り (12 ∤ 54・補題 A)。標的精緻化: q=107 は k=6/9 の最初の候補 (許容 k = {1,2,3,6,9,18})・q=179 は k=5 の最初の候補・q=149 (P2′ 判別実験) は mod-24 陰性で dim 0 予測 (P2′ の f(S)=1 と整合)"
kind: proposition
status: proved (補題 A/B/C の CRT 算術: 初等整除 + gcd(6k,24) 論法・有限確認 k ≤ 40) + conditional (dim = 8 等の排除は mod-24 ヒューリスティック (conjectured) に条件付き) + computed (標的リスト q < 2000)
topics: oddq, cprime, shadow, kernel, E3K, mod-24, CRT, divisibility, target-selection
aliases: [CRT k-structure, k=4 impossibility, mod-24 x E3K interaction, k-parity lemma]
relations:
  - type: depends_on
    target: K3163
    note: "E3K 構造 (既知 6 影例外すべてで dim ker B = 2k・3k | h・ker ≅ (E_3)^k) が k の定義を与える。本項は E3K の必要条件 3k | h と mod-24 の交差のみを扱い、E3K 自体の証明・反証には触れない"
  - type: related
    target: K3207
    note: "mod-24 ヒューリスティックは K3207 キット README の標的選定 (q=101/107/149) と共通。q=149 は P2′ 判別実験 (P2′: f(S)=1・旧 P2: 0) だが本項の mod-24 陰性判定 (149 ≡ 5 mod 24) からも dim 0 ⟹ f(M)=f(S) ⟹ f(S)=1 が従い P2′ 側と二重に整合"
  - type: related
    target: K3206
    note: "q=89 (k=3・dim 6・h=45) は補題 B の実例 (89 ≡ 17 mod 24 で k=3 は奇数)。q=89 原子数系列 3·(1,2,5) の次データ点候補は k=5 (q=179) または k=6 (q=107) — k=4 は補題 A で存在しない"
  - type: related
    target: K3162
    note: "dim ker B 全データ (q ≤ 89・例外 {11,17,41,59,83,89})。補題 A が dim = 8 の不在を mod-24 条件付きで予測し、k=2 (q=59) と k=3 (q=89) の間の k=4 ギャップを説明"
artifacts:
  - path: research/experiments/oddq-gf2-p2prime-1730z-20261224/scripts/crt_k_structure.py
    role: verifier
    note: "自己完結 (データ依存なし・純算術)。補題 A (k ≡ 0 mod 4 で k=4..40 の両クラス CRT 不可能)・補題 B/C (k × クラス許容表 k=1..30)・既知 6 例外整合・k=4/q=107 正誤 (12 ∤ 54)・新 k 値ごとの最初の候補素数表 (q<2000)・次の 3|h 素数 16 個の許容 k 精緻化。ALL CHECKS PASS"
  - path: research/experiments/oddq-gf2-p2prime-1730z-20261224/outputs/crt_k_structure.json
    role: data
    note: "構造化結果 (lemmas A/B/C・k_allowed_classes・checks 6 例外・correction_k4_q107・first_candidates_per_new_k・next_3h_primes_refinement)"
  - path: research/experiments/oddq-gf2-p2prime-1730z-20261224/outputs/crt_k_structure_output.txt
    role: data
    note: "実行ログ (人間可読・決定的)"
---
# CRT k-structure 補題 (E3K × mod-24)

## 主張

E3K (K3163): 既知 6 影例外 {11,17,41,59,83,89} すべてで
dim ker B(E_q) = 2k かつ 3k | h (h = (q+1)/2)、すなわち
**6k | q+1**。mod-24 ヒューリスティック (K3162 データからの経験則):
dim > 0 ⟺ q ≡ 11 or 17 (mod 24)。

この 2 つの交差を CRT で解析した:

### 補題 A (proved・初等)

k ≡ 0 (mod 4) ⟹ 24 | 6k | q+1 ⟹ q ≡ 23 (mod 24)。
q ≡ 23 は mod-24 陽性クラス {11, 17} のどちらでもない。

**従って (mod-24 ヒューリスティックの下で) k = 4, 8, 12, …
すなわち dim = 8, 16, 24, … は決して起きない。**
有限確認: k = 4, 8, …, 40 のすべてで両クラス CRT 不可能。

### 補題 B (proved)

q ≡ 17 (mod 24) ⟹ q+1 ≡ 18 (mod 24)。6k | q+1 から
gcd(6k, 24) | 18。k 偶数なら gcd(6k,24) ≥ 12 かつ 12 ∤ 18。
**従って q ≡ 17 (mod 24) では k は奇数のみ。**
(q=17, 41, 89 の k=1,1,3 と整合。)

### 補題 C (proved)

q ≡ 11 (mod 24) ⟹ q+1 ≡ 12 (mod 24)。gcd(6k, 24) | 12。
k ≡ 0 (mod 4) なら gcd = 24 ∤ 12。**従って k 奇数または
k ≡ 2 (mod 4)。** (q=59 の k=2 と整合。)

既知 6 例外はすべて CRT 整合 (6/6)。

## 正誤 (erratum)

1730z セッションレジュームの「k=4 は q=107 (3k|h・h=54)」は
二重に誤り: (1) 3k | h は 12 | 54 を要求するが 12 ∤ 54、
(2) 補題 A により k=4 は q ≡ 23 (mod 24) を強制し mod-24 陽性
クラス (107 ≡ 11) と非両立。出版済み項目への影響なし
(レジューム内の未実施計画の誤記)。

## 標的精緻化 (computed・q < 2000)

- **q=107** (h=54・≡11・陽性): 許容 k = {1,2,3,6,9,18}。
  **k=6 (dim 12)・k=9 (dim 18) の最初の候補**。
- **q=179** (h=90・≡11・陽性): 許容 k = {1,2,3,5,6,10,15,30}。
  **k=5 (dim 10) の最初の候補** (q=59 は 15|30 で k=5 も許容だが
  実測 k=2)。
- q=113 (h=57・≡17): k = {1,19}。q=137 (h=69・≡17): k = {1,23}。
  奇数大 k (dim 38/46) の候補。
- q=101/149 (≡5・陰性): dim 0 予測。**q=149 は P2′ 判別実験
  (K3207) で、mod-24 陰性とも整合** (dim 0 ⟹ P3 で f(M)=f(S)
  ⟹ f(S)=1 = P2′ 側)。
- k=4/8/12: 候補なし (補題 A)。

## エピステミック状態

補題 A/B/C の算術は proved (初等整除・有限確認 k ≤ 40)。
dim = 8 等の排除は **mod-24 ヒューリスティックに条件付き**
(mod-24 自体は conjectured・6 例外 + q ≤ 89 陰性データのみ)。
標的リストは computed (q < 2000)。E3K の 3k | h 自体も
conjectured (6/6)。全称主張なし。11×11 空盤 UNKNOWN 不変・
verdicts 不消費・check.py/build.py 未実施 (repo checkout なし・
慣例開示)。

## 次の判別機会

- q=107 抽出 (pack 拡張前提) で k=6 か k=9 が実現するか:
  実現すれば E3K の k 系列は {1,2,3} を超えて初の偶数 k>2・
  補題 C の k ≡ 2 (mod 4) クラスの初実例になる。
- q=179 で k=5 が実現すれば原子数系列 3·(1,2,5) の次点
  (m=2^k−k 候補は k=5 で 27・要検証)。
