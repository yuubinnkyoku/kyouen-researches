---
id: K3204
title: "DIVISOR-ORBIT-ZEROSUM 定理 (proved、全奇素数 q 全称): 類円 Z_{q+1} のペア対合 c ↦ d−c の Z/M 巻き上げ (a ↦ d−a mod M) の軌道ブロック B_[r] = {P : rep(P) mod M ∈ {r, d−r}} は、ncls = q+1 の真因数 M ごとに tP 零和 Σ_{P∈B_[r]} tP ≡ 0 (mod q) を満たす。証明 = K3099 Lemma MU + 等比級数 (ζ^M ≠ 1)。K3199 SECTOR-ZEROSUM (M=3) の全真因数への一般化。系 (proved): s(pair(c)) = pair(c+h) (K3177) は任意の M のブロックに s: B_[a] ↦ B_[a+h mod M] として落ちる。ATOM-ORBIT 予想 (conjectured、5/5): 影例外の E3K 正準原子は M=6 ブロックの細分 (k=1 は一致・k=2 は 2:1)"
kind: proposition
status: proved (DIVISOR-ORBIT-ZEROSUM + s-ブロック公式) + conjectured (ATOM-ORBIT)
topics: oddq, cprime, shadow, kernel, zero-sum, class-circle, trace-map, divisor-orbit, atom
aliases: [divisor orbit zero-sum, mod-M orbit block, SECTOR-ZEROSUM generalization, ATOM-ORBIT, s-block action]
relations:
  - type: generalizes
    target: K3199
    note: "SECTOR-ZEROSUM (proved) は M=3 の場合に一致 (Z/3 上の ι 軌道 = 不動セクター r* と残り 2 残差の対 = S_r と M)。K3204 は 3|h を仮定せず全奇素数 q・ncls の全真因数 M で成立する"
  - type: depends_on
    target: K3099
    note: "Lemma MU (トレース写像 T(c) = Tr(m2·ζ^c)/2 のファイバーは類ペア {c, d−c} ちょうど・proved) が証明ステップ 2 (ブロック類和のペア和への落とし込み)"
  - type: depends_on
    target: K3177
    note: "NEG-pair の明示形 s(pair(c)) = pair(c+h) (proved 全奇素数 q) が s-ブロック公式の証明そのもの"
  - type: related
    target: K3163
    note: "ATOM-ORBIT 予想: 影例外 (dim ker2 B = 2k > 0 ⇒ q ≡ 5 mod 6 ⇒ 6 | ncls 真因数) の E3K 正準原子 (3k 個・サイズ h/(3k)) と M=6 ブロック (サイズ h/3) の関係。k=1 では原子 = ブロック (q=11,17,41 で再検証・q=83 は軽量再検証 q83_light.py で一致確定)、k=2 では各ブロック = 原子 2 個の和 (q=59)。ATOM-ORBIT (k=1) から E3K-S (1) セクター純度・(2) トリプル 1S+2M が機械的に従う"
  - type: related
    target: K3201
    note: "SECTOR-IND (1_M ∈ ker2 B ⟺ 影例外) との接続: k=1 では M=6 ブロック = 原子なので、ATOM-ORBIT が成立すれば混合セクター指示 1_M のサポート構造が mod-6 ブロック代数の言葉で書ける。q=83 (k=1・dim 2) では SECTOR-IND が成立すれば 1_M ∈ ker2 B と M=6 ブロック分割がカーネル構造の両側の描写になる"
  - type: related
    target: K3205
    note: "q=73 (ncls=74・d=21)・q=79 (ncls=80・d=77) の抽出データでの全 M スイープ (1850z): pass 集合 = 真因数集合 ({1,2,37} / {1,2,4,5,8,10,16,20,40})・converse OK — q≡1 mod 6 素数では初の抽出データによる定理検証 (定理自体は全称 proved なので確認)。追補 (1850z 第 2 コミット): q=59 (ncls=60)・q=67 (ncls=68)・q=71 (ncls=72) の抽出データスイープも pass = 真因数集合・converse OK — 抽出データ検証は抽出済み全 6 大型素数 (59,67,71,73,79,83) で完結。追補 2 (1730z・oddq-gf2-p2prime キット): q=47 (ncls=48)・q=53 (ncls=54) の抽出データスイープ (0630z 出版データを直接使用) も pass = 真因数集合 ({1,2,3,4,6,8,12,16,24} / {1,2,3,6,9,18,27})・converse OK・q=89 は K3206 の post 解析で検証済み — **抽出データ検証は抽出済み全素数 (q ≤ 89・小素数は 1630z light スイープ・大型は 47,53,59,67,71,73,79,83,89) で完結**"
artifacts:
  - path: research/experiments/oddq-divisor-orbits-1630z-20261224/scripts/divisor_orbits.py
    role: verifier
    note: "DO0 (ペアデータ整合)・DO1 (ブロック分割・M|ncls でのサイズ公式 ncls/M・ncls/(2M))・DO2 (全 M ∈ 1..ncls のブロック零和)・DO3 (逆: pass 集合 = 真因数集合)。素数ごとに抽出 JSON も保存"
  - path: research/experiments/oddq-divisor-orbits-1630z-20261224/scripts/mod6_orbits.py
    role: verifier
    note: "MO1-MO2 (M=6 ブロック零和 ⟺ 6 が ncls の真因数)・MO3 (1550z 原子ファイルとの d・ペア集合・tP 全件一致)・MO4 (ATOM-ORBIT: 原子のブロック包含・k=1 一致・k=2 の 2:1 細分・新抽出 tP での原子零和再計算)・MO5 (s-ブロック公式 r ↦ r+h mod 6 の原子 s 作用との一致)・MO6 (M=3 ブロック vs 1550z SZ4 の r・サイズ・零和の再現)"
  - path: research/experiments/oddq-divisor-orbits-1630z-20261224/outputs/divisor_orbits_summary.json
    role: data
    note: "全素数の M スイープ要約 (pass 集合 = 真因数集合・converse_ok)"
  - path: research/experiments/oddq-divisor-orbits-1630z-20261224/outputs/mod6_orbits.json
    role: data
    note: "M=6 ブロック (ペアリストつき)・零和・ATOM-ORBIT・s-ブロック検証・MO6 (SZ4 再現) の出力"
  - path: research/experiments/oddq-divisor-orbits-1630z-20261224/scripts/q83_light.py
    role: verifier
    note: "q=83 の軽量再検証: d = Klog(τ²) mod ncls と tP を GF(q^4) 演算のみ (幾何不要) で再計算し、全真因数 M の零和・converse・M=6 ブロックを確定。d=59・全 M PASS・ブロック = 1630z 原子 B1/B2/B3 と完全一致"
  - path: research/experiments/oddq-divisor-orbits-1630z-20261224/scripts/verify_q83_light.py
    role: verifier
    note: "軽量パスの等価検証: 同一計算を q=5,11,13,19 でフル抽出 (divisor_orbits.py) と全件比較し ALL PASS"
  - path: research/experiments/oddq-divisor-orbits-1630z-20261224/outputs/divisor_orbits_q83_light.json
    role: data
    note: "q=83 軽量再検証の完全出力 (d・h・全 M スイープ・M=6 ブロック・tP 先頭)"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/divisor_orbits_q73.json
    role: data
    note: "q=73 の全 M スイープ (1850z・ncls=74・抽出データ直接): pass = {1,2,37} = 真因数集合・converse OK"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/divisor_orbits_q79.json
    role: data
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/divisor_orbits_q59.json
    role: data
    note: "追補 (1850z 第 2 コミット): q=59 (ncls=60・d=15) pass = {1,2,3,4,5,6,10,12,15,20,30} = 真因数集合・converse OK"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/divisor_orbits_q67.json
    role: data
    note: "追補 (1850z 第 2 コミット): q=67 (ncls=68・d=41) pass = {1,2,4,17,34} = 真因数集合・converse OK"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/divisor_orbits_q71.json
    role: data
    note: "追補 (1850z 第 2 コミット): q=71 (ncls=72・d=45) pass = {1,2,3,4,6,8,9,12,18,24,36} = 真因数集合・converse OK"
    note: "q=79 の全 M スイープ (1850z・ncls=80・抽出データ直接): pass = {1,2,4,5,8,10,16,20,40} = 真因数集合・converse OK"
date: 2026-12-24
---

# DIVISOR-ORBIT-ZEROSUM 定理と ATOM-ORBIT 予想

## 設定 (K3199 と共通)

q を奇素数、ncls = q+1 = 2h、ζ = g2^{q−1} (位数 ncls)、
d = Klog(τ²) mod ncls (奇・K3177)。類ペア T = {{i, (d−i) mod ncls}}
(h 個・トレース写像 T(c) = Tr(m2·ζ^c)/2 のファイバー・K3099)、
tP は抽出規約 tP(pair(c)) = −T(c+h) = T(c) (ζ^h = −1)。

## 定理 (DIVISOR-ORBIT-ZEROSUM、proved、全奇素数 q 全称)

M を ncls の真因数 (M | ncls、M < ncls) とする。
対合 ι: a ↦ d−a (mod M) の Z/M 上の軌道は
2 点軌道 {r, d−r} (M 偶のとき全部) と不動点 (M 奇のとき
ちょうど 1 個・2r ≡ d mod M) で、ペア集合 T を

    B_[r] := {pair(i) : i mod M ∈ {r, d−r mod M}}

に分割する (ペアの 2 類 i, d−i は mod M で ι ペアをなすので
ペアはブロックを跨がない)。このとき**すべてのブロックで
tP 零和**:

    Σ_{P ∈ B_[r]} tP(P) ≡ 0 (mod q)

### 証明 (K3199 の M=3 証明の一般化)

1. **ブロック類集合**: C_B := {c ∈ Z/ncls : c mod M ∈ 軌道} は
   B のペアの類の和集合で、各ペアの 2 類はともに C_B に入る。
2. **ファイバー構造** (K3099 Lemma MU・proved): T(c) = T(d−c)
   かつファイバー = 類ペアなので
   Σ_{c ∈ C_B} T(c) = 2·Σ_{P ∈ B} tP(P)。
3. **等比級数**: C_B は類円上の 2 つの等差類集合
   O_r = {r + kM} と O_{d−r} = {d−r + kM} (k = 0..ncls/M−1)
   の和で、
   Σ_{c ∈ O_r} ζ^c = ζ^r·(1−ζ^{ncls})/(1−ζ^M) = 0
   (ζ は位数 ncls・M < ncls より ζ^M ≠ 1)。トレースの線形性から
   Σ_{O_r} T = Σ_{O_{d−r}} T = 0。∎

M=1 は全ペアの零和 (C_B = 全類・Σζ^c = 0)、M=2 は d 奇より
単一軌道で同じく全ペア零和。**3|h を仮定しない**点が
K3199 (M=3・q ≡ 5 mod 6) との違いで、q ≢ 5 mod 6 の素数でも
ncls の真因数 (例: q=7 では M ∈ {1,2,4}) すべてで成立する。

### 逆の経験的成立 (computed・本キット)

DO2 を M ∈ 1..ncls の**全部** (真因数でない M も含む) で走らせた
ところ、全テスト素数で「全ブロック零和」は真因数ちょうどで
成立し、M = ncls (ブロック = 個々のペア) や M ∤ ncls
(類の残差分布が不均一で等比級数が壊れる) では必ず非零ブロック
が存在した (DO3・converse)。真因数性は零和の成立条件として
経験的に sharp。

**補題 (proved・機構の崩壊)**: M ∤ ncls のとき
ncls = aM + b (0 < b < M) と置くと各残差 r の類数
m_r ∈ {a, a+1} で、等比級数
Σ_{c ≡ r} ζ^c = ζ^r (1 − ζ^{m_r M})/(1 − ζ^M) は
m_r M ∈ {ncls − b, ncls + (M − b)} が ncls の倍数になり得ない
(0 < M − b < M < ncls) ことから**すべての r で非零**。
すなわち証明の各ステップの等比級数は真因数でない M では
1 個も消えない。ただしブロック和 = (1/4)Tr(m²(S_r + S_{d−r}))
の 2 つの非零残差和がトレースの前でキャンセルする可能性は
この補題では排除できず、「どれかのブロックが非零」は
有限観測 (computed) とする。

## 系: s-ブロック公式 (proved、全奇素数 q)

K3177 NEG-pair の明示形 s(pair(c)) = pair(c+h) から、任意の
M (≤ ncls) に対し s は ι 軌道を

    s: B_[a] ↦ B_[a+h mod M]   (軌道 {a, d−a} ↦ {a+h, d−a−h})

に写す (ペア pair(c+h) の類残差は c+h と d−c−h で、後者は
d−(c+h) mod M)。M=6・q ≡ 5 mod 6 では h ≡ 0 or 3 (mod 6) なので
s はブロック上で恒等 (h ≡ 0) または 1 不動 + 1 交換 (h ≡ 3)。
q=11,83 (h≡0) の観測された s 恒等作用・q=17,41 (h≡3) の
1 固定 + 1 交換、q=59 (k=2) のブロック内原子交換
[s_action = (5,4,3,2,1,0)] がすべてこの公式で説明される。

## ATOM-ORBIT 予想 (conjectured、5/5)

影例外 (dim ker2 B(E_q) = 2k > 0) では E3K の必要条件から
q ≡ 5 mod 6、よって 6 | ncls は真因数 (q ≥ 11)。M=6 ブロックは
3 個・サイズ h/3 で、E3K 原子 (3k 個・サイズ h/(3k)) と
サイズが整合する。**ATOM-ORBIT: E3K 正準原子は M=6 ブロックを
細分する**:

- k=1 (q=11,17,41,83): 原子 = ブロックそのもの (3 原子 = 3 ブロック)。
- k=2 (q=59): 各ブロック = 原子 2 個の非交和 (2:1 細分)。

### 帰結 (k=1 で ATOM-ORBIT を仮定した場合)

M=6 ブロック {r, d−r} 内のペアの mod-3 残差対は r のみで決まり、
2r ≡ d (mod 3) の r は Z/3 上ちょうど 1 個なので、3 ブロックは
1 個の S_r 型 (両残差 ≡ r) と 2 個の M 型に分かれる。よって
**E3K-S (1) セクター純度・(2) トリプル 1S+2M が機械的に従う**
(K3199 の残る本体が k=1 では ATOM-ORBIT に帰着)。

### 検証 (本キット・MO1-MO6)

- DO2/DO3: q = 3,5,7,11,13,17,19,23,29,31,37,41,43 の全 13 素数で
  pass 集合 = 真因数集合 (converse OK・無例外)。
- MO1/MO2: M=6 零和は 6 が ncls の真因数の素数
  (q ≡ 5 mod 6・q ≥ 11) ちょうどで成立 (q=59 込む 14 素数で
  定理予測と一致)。
- q=11,17,41: 1550z キットの原子データ (atoms_all.json) との
  d・ペア代表集合・tP 全件一致を確認した上で、原子 = M=6
  ブロック (k=1)・s-ブロック公式の原子レベル一致を再検証。
- q=59 (k=2): 各原子は単一ブロックに包含・各ブロックは
  原子 2 個の和・s はブロック内で原子を交換 (h=30 ≡ 0 mod 6
  でブロック恒等・原子レベル (5,4,3,2,1,0))。
  (直接 model 構築は重いため atoms_all.json をデータソースに
  使用・data_source フィールドで区別。)
- MO6: M=3 ブロックは 1550z SZ4 の保存セクター r・サイズ
  |S|=h/3, |M|=2h/3・両ブロック零和を q=5,11,17,23,29,59 で
  再現 (独立実装による SZ4 の再導出)。
- q=83 (k=1): 1630z セッションの stack4 抽出 (456s) で
  原子 = mod-6 ブロック ({0,5},{1,4},{2,3} 型) であることを
  実測し、さらに本セッションで**軽量再検証 (q83_light.py)**
  により確定: d = Klog(τ²) mod ncls と tP は GF(q^4) 演算のみ
  で計算できる (幾何不要・cprime_data と同一の公式)ので、
  GF4Lite3(83) 単一インスタンスで再計算したところ
  **d=59・全真因数 M ∈ {1,2,3,4,6,7,12,14,21,28,42} PASS・
  converse OK・M=6 ブロックが 1630z 記録の原子 B1/B2/B3 と
  完全一致** (verify_q83_light.py で軽量パスのフル抽出との
  等価を q=5,11,13,19 で検証)。dim ker B・det・SNF・E3K
  カーネル構造は幾何が必要で K3203 (全再抽出) 待ち。
- ATOM-ORBIT 5/5 (q=11,17,41,59,83)・k=3+ の例は未観測。
  全称主張しない。

## 数値検証 (DO0-DO3・全素数)

| q | ncls | 真因数 (すべて PASS) | 逆 (DO3) |
|---|------|----------------------|----------|
| 3 | 4 | 1, 2 | OK |
| 5 | 6 | 1, 2, 3 | OK |
| 7 | 8 | 1, 2, 4 | OK |
| 11 | 12 | 1, 2, 3, 4, 6 | OK |
| 13 | 14 | 1, 2, 7 | OK |
| 17 | 18 | 1, 2, 3, 6, 9 | OK |
| 19 | 20 | 1, 2, 4, 5, 10 | OK |
| 23 | 24 | 1, 2, 3, 4, 6, 8, 12 | OK |
| 29 | 30 | 1, 2, 3, 5, 6, 10, 15 | OK |
| 31 | 32 | 1, 2, 4, 8, 16 | OK |
| 37 | 38 | 1, 2, 19 | OK |
| 41 | 42 | 1, 2, 3, 6, 7, 14, 21 | OK |
| 43 | 44 | 1, 2, 4, 11, 22 | OK |

(q=83 の全真因数
M ∈ {1,2,3,4,6,7,12,14,21,28,42} も軽量再検証
q83_light.py で ALL PASS・converse OK・d=59。)

## 意義と未解決

- SECTOR-ZEROSUM (K3199) は「M=3 に限る」背景定理だったが、
  実は**すべての真因数 M** で同じ機構が働く。影例外の零和構造
  (E3K 原子) を制約する「背景定理の族」が ncls の因数分解と
  同型に存在する。
- ATOM-ORBIT が証明されれば、k=1 影例外の E3K は
  M=6 ブロック代数の言葉で完全に決定される。次の自然な問い:
  k=3 以上で何:1 細分が起きるか。q=89 (≡17 mod 24・陽性予測・
  h=45・3k | h で k ∈ {1,3,5,15}) が最初のテスト候補。
- 逆 (DO3) は有限観測。M ∤ ncls で零和が必ず壊れることの
  証明は自明ではない (類の残差分布の不均一性と tP の値分布の
  相互作用) が、等比級数の必要性から示せる可能性がある。

## 限界

- 定理・系は全称証明 (K3099・K3177 は proved 依存)。
- ATOM-ORBIT は conjectured (5/5・k=3 以上は未観測)。
- DO2/DO3 のフル抽出による有限検証は q ≤ 43。
  q=83 の divisor-orbit 部分 (d・tP・全真因数 M の零和・
  converse・M=6 ブロック) は**軽量再検証 (q83_light.py・
  GF(q^4) 演算のみ・幾何不要) で確定済み** (computed):
  d=59・全真因数 M ∈ {1,2,3,4,6,7,12,14,21,28,42} PASS・
  converse OK・M=6 ブロック 3 個が 1630z 記録の原子
  B1/B2/B3 と完全一致。
- q=83 の幾何依存の実測値 (dim ker B = 2・5 番目の影例外・
  det C = 2150066² 完全平方・SNF(C)=[1^39,2150066,2150066]・
  h=42) はアーティファクト喪失のため再抽出で確定させる
  まで参照値として扱う (K3203 として次回出版予定)。

