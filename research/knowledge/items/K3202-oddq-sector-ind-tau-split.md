---
id: K3202
title: "TAU-SPLIT 予想 (conjectured、9/9): M 制限行和 A_j := Σ_{P∈M} E[j][P] (mod 4) は行の接線ペア tau_j のセクター型のみで決まる — (i) S-tau 行 (tau_j ∈ S_r) は q ≥ 11 で無条件に ≡ 2 (dim と無関係)、(ii) Δ := g(S) − g(M) ≡ 2 (mod 4) ⟺ dim ker B = 0 (q=5 込み保存素数 9/9)・Δ ≡ 0 ⟺ 影例外。q=83 (1730z・K3203) で g(S)=g(M)=2・Δ=0・GF(2) P2/P3 予測 (f(S)=f(M)=1) が的中。SECTOR-IND (K3201) の「全行 ≡ 2」検定が単一 M-tau 行検定に縮小される。q=89 (1730z fastlane・K3206・dim 6・3|ncls=90) で TS0/TS2/TS4/tangcorr は生存したが TS1/TS3 は反例 (g(S)=g(M)=0・「S 行は無条件 ≡2」も単一行検定も非普遍 — A_j ≡ |M|−2c mod 4 の定数は |M| mod 4 と f_M 定数 c で決まる)。GF(2) は P1/P3 生存・**P2 は反例** (q≥11 では初が q=89: f(S)=1 vs pinned 14≡0・第2が q=53: f(S)=1 vs pinned 8≡0・dim-0 側からは初)。K3207 の P2′ 則 (f(S)=0 ⟺ h/3 が奇素数・12/12) が q=5/53/89 の反例を単一現象に統一・TS3 は両側から反例 (53: false positive・89: false negative)"
kind: proposition
status: conjectured (TS0/TS2/TS4 は 10/10 で生存) + falsified (TS1/TS3 の定数「≡2」・反例 {q=5,53,89} = h/3 奇非素数 (K3207 P2′ 則で統一)・A_j ≡ |M|−2c mod 4 により定数は |M| mod 4 と f_M 定数依存) + falsified (GF(2) P2・反例 {q=53,89} (q≥11)・P1/P3 は 3|h 全 12 素数で生存)
topics: oddq, cprime, shadow, kernel, sector, tangent-pair, row-sum, class-circle
aliases: [TAU-SPLIT, tau-factorization, SECTOR-IND refinement, single-row dim test, GF(2) parity reformulation]
relations:
  - type: depends_on
    target: K3201
    note: "SECTOR-IND (dim > 0 ⟺ 1_M ∈ ker2 B ⟺ 全行 Σ_M E[j] ≡ 2 mod 4) の精密化。TAU-SPLIT が証明されると SECTOR-IND の行検定は「S-tau 行は無条件に 2」+「任意の単一 M-tau 行が 2」に縮小される (q ≥ 11)"
  - type: related
    target: K3199
    note: "mod-3 セクター分解 (S_r・M) の定義と SECTOR-ZEROSUM (proved)。M 制限和はセクター r+1 の類和 A_j = Σ_{c≡r+1} E[j][pair_of(c)] と一致 (各 M ペアはセクター r+1 に類をちょうど 1 個持つ) ため、TAU-SPLIT の証明は SECTOR-ZEROSUM と同じ単一セクター類和構造の上に載る"
  - type: related
    target: K3177
    note: "NEG-pair s(pair(c)) = pair(c+h) は 3|h でセクター型を保存するため tau のセクター型は s 不変。行の接線ペア tau_j と s の関係は未整理 (今後の精査課題)"
  - type: related
    target: K3195
    note: "証明ルート: CPP-SEC (proved) の行因子 (−1)^{cls(Y₁^a)}。行閉形式の行依存が tau_j のセクター型を経由するか (cls と typ(tau_a) の相関) が TAU-SPLIT 機構の候補"
  - type: related
    target: K3197
    note: "証明ルート: COMP-RANK (proved) の行因子 (−1)^{[crossed_a]}・対因子 X(P)。crossed_a と typ(tau_a) の相関がもう一つの候補。q=5 は d = ncls−1 (ξ=1 集合空) という特異ケースで、TAU-SPLIT の q=5 異常との関連が疑われる"
  - type: related
    target: K3162
    note: "dim ker B の全データ (q ≤ 83 で例外 {11,17,41,59,83}・他 0)。TS2 の Δ 二分法の突合せ対象"
  - type: related
    target: K3203
    note: "q=83 の抽出 (1730z・stack4 最小構成): TAU-SPLIT・GF(2) P2/P3 の q=83 予測が的中 (g(S)=g(M)=2・Δ=0・f(S)=f(M)=1・dim 2)。9 素数目のデータ点"
artifacts:
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/scripts/check_tau_split.py
    role: verifier
    note: "TS0 (S-tau クラス・M-tau クラス内で A_j mod 4 が定数)・TS1 (q≥11 で g(S)=2)・TS2 (Δ≡2 ⟺ dim 0)・TS3 (単一 M-tau 行検定が dim と一致)・TS4 (負の検査: M1/M2 部分セクター和は分解しない)・接線相関 (bulk+tang ≡ g(M) mod 4)。全 8 保存素数で全 PASS"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/outputs/tau_split_check.json
    role: data
    note: "素数ごとの g(S)・g(M)・Δ・整数クラス値・M1/M2 値・接線相関。ALL_PASS: TS0/TS1/TS2/TS3/TS4/接線相関すべて true"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/tau_split_check_v2.json
    role: data
    note: "TS 検定の拡張版 (1850z・3|h 素数で ALL PASS・boundary_3ncls_primes セクションに 67/73/79 の失敗を記録 = スコープデータ)"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/gf2_functionals_v2.json
    role: data
    note: "GF(2) 汎関数の拡張版 (1850z・G0-G5 は 3|h 素数で ALL PASS・G1 pinned S は 67/79 では成り立つが 73 では False — pinned S も 3|ncls 現象)"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/scripts/probe_gf2_functionals.py
    role: verifier
    note: "GF(2) 定式化の検証器 (G0-G5): f_M = a·1_M (mod 2) の typ(tau) 分解 (P1)・ピン止め S 値 f(S) = |S_r|−1 (P2・q≥11)・dim 反転 f(M)−f(S) = [dim=0] (P3)・TS0-TS2 との整合 (A_j = |M| − 2f_M(j))・1_M の一意性 (S_r/T/M1/M2 は分解しない)・f_Sr の不分解。G0-G3 は 8 素数・G4/G5 は q≥11 の 7 素数で ALL PASS (q=5 は |S_r|=1 の退化)"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/outputs/gf2_functionals.json
    role: data
    note: "素数ごとの f(S)・f(M)・G0-G5・セクター汎関数別の分解判定。q=83 予測: |S_r|=14 → f(S)=1・E3K dim∈{2,4} 予測なら f(M)=1 → 全行 A_j ≡ 2 (mod 4)"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/scripts/check_tau_split_q83.py
    role: verifier
    note: "1550z check_tau_split.py の q=83 拡張 (load_q・QS・例外リストのみの差分)。TS0-TS4・接線相関を 9 素数で実施 (1730z・K3203)"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/outputs/tau_split_check.json
    role: data
    note: "q=83 追加後の TS 検定結果 (9/9・q=83 は g(S)=g(M)=2・Δ=0・dim 2 で例外側)"
  - type: related
    target: K3205
    note: "スコープ確定 (1850z): TS0/TS1/TS2/tangcorr は 3∤ncls 素数 (q=67/73/79) では typ()-分割版が False — TAU-SPLIT は 3|ncls (⟺ 3|h・q≡5 mod 6) 現象であることが境界データで確認された (反例でなくスコープ確認・3|h 素数では 9/9 のまま)"
  - type: related
    target: K3206
    note: "q=89 (3|ncls=90・dim 6・k=3・1730z fastlane 抽出) の判定 — **3|ncls クラス内での初の反例**: TS0 ✓ (g(S)=g(M)=0 で typ 分解は保存)・TS2 ✓ (Δ=0 ⟺ dim>0 は 10/10 で生存)・TS4 ✓・tangcorr ✓ は生存。**TS1 ✗** (g(S)=0・「S-tau 行は q≥11 で無条件 ≡2」は偽)・**TS3 ✗** (単一 M-tau 行検定も偽)。機構: A_j ≡ |M| − 2·f_M(j) (mod 4) は恒等式 (G3) で、q=89 は |M|=30 ≡ 2 (mod 4)・f_M ≡ 1 → g = 30−2 = 28 ≡ 0。「≡2」が成り立つのは (|M| mod 4, c) = (0,1) または (2,0) のときのみ (q=83: (0,1)・q=17: (2,0)・q=89: (2,1) で破綻)。**GF(2): P1 ✓・P3 ✓ (f(M)−f(S)=0=[dim>0]) は生存だが P2 ✗** — f(S)=1 vs pinned |S_r|−1 = 14 ≡ 0 (mod 2)。q≥11 では初の P2 反例 (q=5 と同型の違反・1850z が 73 で見つけた 3∤ncls スコープ違反とは別の・3|ncls クラス内の本物の反例)"
  - type: related
    target: K3207
    note: "P2′ 則 (f(S) = 0 ⟺ h/3 が奇素数・3|h 全 12 素数 q ≤ 89 で 12/12) が本項目の P2 を置き換え。q=53 (0630z 抽出データの初 GF(2) 判定) が第 2 の P2 反例 (f(S)=1 vs pinned 8≡0・dim 0) で、同時に TS1 (g(S)=0) と TS3 (g(M)=2 で dim>0 と誤予測・false positive) も反例 — TS3 は q=89 の false negative と合わせ両側から反例。旧 P2 と P2′ は h/3 が偶数または奇素数のとき一致し、反例集合 {5,53,89} = h/3 ∈ {1,9,15} がちょうど食い違い集合。**P2′ + P3 で「最安 dim 証明書」が復活** (f(S) は h/3 の素因数分解から事前決定・単一 M-tau 行の偶奇で dim が決まる・mod 4 不要)"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/scripts/probe_gf2_functionals_q83.py
    role: verifier
    note: "1550z probe_gf2_functionals.py の q=83 拡張 (load_q・QS のみの差分)。G0-G5 + q=83 予測判定 (1730z・K3203)"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/outputs/gf2_functionals.json
    role: data
    note: "q=83 追加後の GF(2) 検定結果 (f(S)=f(M)=1・P2 pinned 予測 |S_r|=14 → 1 的中・P3 dim>0 → f(M)=f(S) 的中)"
date: 2026-12-24
---

# TAU-SPLIT: M 制限行和の接線ペアセクター型分解

## 主張 (conjectured、9/9 検証)

q ≡ 5 mod 6 (保存素数・3|h) とし、A_j := Σ_{P∈M} E[j][P]
(混合セクター M への行 j の制限和・K3201 SECTOR-IND の行和)、
tau_j := 行 j の接線ペア、typ ∈ {S_r, M} は K3199 のセクター型とする。

**TAU-SPLIT**:

1. **(分解)** A_j (mod 4) は typ(tau_j) のみで決まる
   (S-tau 行全体で一つの値 g(S)、M-tau 行全体で一つの値 g(M))。
2. **(無条件 S 値)** q ≥ 11 では **g(S) = 2 (mod 4)** が
   dim ker B の値と無関係に成立 (影例外・dim 0 保存素数の両方で)。
   q = 5 は唯一の逸脱 (g(S) = 0)。
3. **(Δ 二分法)** Δ := g(S) − g(M) (mod 4) について
   **Δ ≡ 2 ⟺ dim ker B = 0**・**Δ ≡ 0 ⟺ 影例外**。
   q = 5 を含む全 9 保存素数で完全分離。
4. **(単一行検定)** q ≥ 11 では
   **dim ker B > 0 ⟺ 任意の単一 M-tau 行 j で A_j ≡ 2 (mod 4)**。
   S-tau 行は常に 2 なので、K3201 の「全行 ≡ 2」検定は
   h 行から 1 行 (M-tau 行を 1 つ取るだけ) に縮小される。

### K3201 との関係

SECTOR-IND の「全行 A_j ≡ 2 ⟺ dim > 0」は TAU-SPLIT により
「S-tau 行は無条件に 2 (q≥11)」+「M-tau 行の値が dim を運ぶ」
に分解される。影例外では g(M) = 2 = g(S) で 2 つのクラス値が
合流 (分離の崩壊) し、dim 0 では g(M) = 0 で分離する。
TAU-SPLIT が証明されれば SECTOR-IND (の行和版) は従属し、
dim 検定のコストは抽出データから h 個の行和を計算する
処理から単一行のそれに落ちる。

## 数値検証 (check_tau_split.py + check_tau_split_q83.py → tau_split_check.json・9/9)

| q | dim | g(S) | g(M) | Δ | 備考 |
|---|-----|------|------|---|------|
| 5 | 0 | 0 | 2 | 2 | 異常: g(S)=0・g(M)=2 (逆転) |
| 11 | 2 | 2 | 2 | 0 | 例外 |
| 17 | 2 | 2 | 2 | 0 | 例外 |
| 23 | 0 | 2 | 0 | 2 | |
| 29 | 0 | 2 | 0 | 2 | |
| 41 | 2 | 2 | 2 | 0 | 例外 |
| 59 | 4 | 2 | 2 | 0 | 例外 |
| 71 | 0 | 2 | 0 | 2 | |
| **83** | **2** | **2** | **2** | **0** | **例外 (1730z・K3203・予測的中)** |

- TS0 (分解): 9/9。クラス内の整数値は複数あるが mod 4 で一意
  (例: q=59 S-tau 行の整数値 {−10,−2,2,6} はすべて ≡ 2)。
- TS1: q ≥ 11 の 8 素数すべてで g(S) = 2。
- TS2: Δ ≡ 2 は dim 0 の 4 素数 (5,23,29,71) ちょうど、
  Δ ≡ 0 は例外 5 素数 (11,17,41,59,**83**) ちょうど。
- TS3: 単一 M-tau 行検定が 8/8 (q≥11) で dim と一致。
- **TS4 (負の検査)**: M をパートナーセクターで M1/M2 に割った
  部分和は typ(tau_j) で分解しない (9/9 で非定数)。
  分解はフル M でのみ成立し、M1-M2 キャンセルが必要。
- **接線相関**: M-tau 行では A_j = bulk_j + tang_j
  (bulk_j := Σ_{P∈M∖{tau_j}} E[j][P] は奇 (自明: |M|−1 個の ±1 和)・
  tang_j = ±1) で、クラス定値性は
  **tang_j ≡ g(M) − bulk_j (mod 4)** という非自明な mod-4 相関を
  強制する (9/9 で成立)。S-tau 行の bulk は偶 (自明) かつ ≡ 2
  (非自明)。

## q=5 異常についての作業仮説 (未解決・記録)

q=5 は (i) |S_r| = 1 を持つ唯一の保存素数 (|S_r| = h/3 で
次小は q=11 の 2)、(ii) d = ncls − 1 を持つ唯一の素数
(K3197 の ξ=1 集合が空という特異ケースと同源)。どちらが
g(S)=0・g(M)=2 の逆転を説明するか (あるいは両方か) は未決。
Δ ≡ 2 (dim 0 側) は q=5 でも保たれているため、TS2 の Δ 二分法
は q=5 を含めて 9/9 で例外なし。

## 証明ルートのメモ (未解決)

1. **単一セクター類和構造**: 各 M ペアはセクター r+1 に類を
   ちょうど 1 個持つので
   **A_j = Σ_{c ≡ r+1 (mod 3)} E[j][pair_of(c)]**
   (ペア持ち上げ c ↦ E[j][pair_of(c)] の単一セクター類和)。
   これは SECTOR-ZEROSUM (proved) の証明ステップ 3 と同じ
   構造 (tP の M 和 = セクター r+1 の類和) であり、持ち上げ
   関数が文字和として閉じれば等比級数 (ζ³ ≠ 1) が効く。
   注意: S_r 制限和も (係数 2 で) セクター r の類和だが、
   こちらは typ(tau_j) で分解しない (TS4 と同型の非対称性)。
   したがって行閉形式の行因子は M 列で typ(tau_j) 依存に、
   S_r 列ではより細かい行依存に落ちる必要がある。
2. **行因子候補**: proved 済み rank-1 閉形式の行因子は
   (−1)^{cls(Y₁^a)} (K3195 CPP-SEC) と (−1)^{[crossed_a]}
   (K3197 COMP-RANK)。cls・crossed と typ(tau_a) の相関が
   TAU-SPLIT 機構の第一候補 (未検証)。
3. **前提**: E[j][P] の成分閉形式 (T3-CF チェーン・並走レーン) の
   完成がおそらく必要。接線エントリ E[j][tau_j] = tang_D[0] は
   行ごとに特殊で、接線相関 (bulk + tang ≡ g(M)) の証明には
   接線列の閉形式 (TAN-CF・K3196 で computed) の proved 化が要る。

## GF(2) 定式化 (P1/P2/P3・probe_gf2_functionals.py・G0-G5 全 PASS)

a_j := [E[j] = −1] (指示行・B の構成行そのもの) とおき、
GF(2) 汎関数 f_X(j) := (a_j·X) mod 2 を定義する。X = 1_M は
M 列上の −1 個数の偶奇で、A_j = |M| − 2 f_M(j) (整数式) により

    A_j ≡ 2 (mod 4)  ⟺  f_M(j) = 1。

したがって TAU-SPLIT は次の GF(2) 主張と同値:

- **P1 (分解)**: f_m(j) は各 tau クラス上で定数。[9/9]
- **P2 (ピン止め S 値)**: q ≥ 11 で **f_m(S クラス) = |S_r| − 1
  (mod 2)**。[8/8・q=5 は actual 1 vs pinned 0 で違反]
  **→ falsified**: q=53 (f(S)=1 vs pinned 8≡0・dim 0) と q=89
  (f(S)=1 vs pinned 14≡0・dim 6) で反例。**K3207 の P2′ 則
  (f(S) = 0 ⟺ h/3 が奇素数・12/12) が置き換え**: 旧 P2 と P2′ は
  h/3 が偶数または奇素数のとき一致し、h/3 ∈ {1,9,15} (奇非素数)
  がちょうど反例集合 {q=5,53,89}。P2′ + P3 で最安 dim 証明書は
  復活 (f(S) は h/3 の素因数分解から事前決定)
  (P2 ⟺ TS1: |M| = 2|S_r| により g(S) = |M| − 2f(S) ≡ 2 (mod 4)。)
- **P3 (dim 反転)**: **f_m(M クラス) − f_m(S クラス) =
  [dim ker B = 0] (mod 2)**。[9/9]
  (P3 ⟺ TS2: Δ = 2(f(M) − f(S)) mod 4。)

**P2 + P3 は最安の dim 証明書を与える**: f(S) は |S_r| から
事前に決まるので、単一 M-tau 行の f_m の偶奇だけで dim が
決まる (f(M) = f(S) ⟺ dim > 0・f(M) ≠ f(S) ⟺ dim 0)。
mod 4 計算すら不要の純 GF(2) 検定。

**一意性 (G4・q ≥ 11 で 8/8)**: セクター汎関数 X ∈
{1_M, 1_Sr, 1_T, 1_M1, 1_M2} のうち **1_M のみが typ(tau_j)
で分解する** (dim 0 素数 23, 29, 71 で有意・例外では f_m が
定数 = SECTOR-IND そのもの)。f_Sr は 7 種の行不変量
(typ(tau)・tau%3・j%3・j%2・tang・u[tau]・typ+tang) のどれでも
分解しない (G5・8/8) — M 特異性は頑健。

**q=83 的中 (P2/P3 経由・1730z・K3203)**: h = 42・|S_r| = 14 →
f(S) = 1 (P2 ピン止めどおり)。実測 f(M) = 1・dim ker B = 2 で
P3 の f(M) = f(S) ⟺ dim > 0 もどおり的中。E3K が予測した
dim ∈ {2, 4} の下側 (dim 2) が確定し、全行 A_j ≡ 2 (mod 4)
(SECTOR-IND 陽性テストと一致)。mod-24 最初の陽性前向き予測
(83 ≡ 11 mod 24) も的中。
q=5 の G4/G5 退化: |S_r| = 1 で 1_Sr が単列になり接線エントリ
構造から自明に分解するため、一意性は q ≥ 11 で有意。

## 限界

- TAU-SPLIT は conjectured (9/9・保存素数 q ≤ 83)。全称主張しない。
  q=83 は stack4 最小抽出 (K3203) で実施済み。
  q = 89, 101, ... での追試は stack4 抽出 (K3198 §5) と
  同時に実行可能 (単一行検定なので抽出後の検定コストは軽い)。
- TS3 の単一行検定は TAU-SPLIT (1)(2) を仮定しての帰結。
  単一行だけで dim を主張する場合はこの依存を明示すること。
- 整数レベルのクラス値 (A_j の整数そのもの) には構造主張しない
  (mod 4 のみ)。エントリは ±1 (q ≤ 71 の抽出データで確認)。

## 追補 (1730z fastlane・Commit 6): q=47/53 の整数レベル (mod-4) 判定 — q=53 の TS1/TS3 反例が mod-4 でも確認

Commit 3 (K3207) は GF(2) probe で q=53 の TS1/TS3 反例を確定
したが、出版済み check_tau_split.py の整数レベル検定
(TS0-TS4 + tangcorr) は q=47/53 未実施だった。同 checker
(1550z・byte-exact) を q=47/53 に適用 (キット
research/experiments/oddq-gf2-p2prime-1730z-20261224 Addendum 3):

- **q=47 (h=24・dim 0)**: g(S)=2・g(M)=0・Δ=2 —
  **TS0/TS1/TS2/TS3/TS4/tangcorr すべて True** (TAU-SPLIT 全検定
  合格のまま)。h/3=8 (偶数) → P2′ 分類 (K3207) どおり g(S)=2。
- **q=53 (h=27・dim 0)**: **g(S)=0・g(M)=2・Δ=2 — TS1=False・
  TS3=False** (TS0/TS2/TS4/tangcorr は True)。h/3=9 (奇非素数) →
  P2′ 分類どおり g(S)=0。g(M)=2 は単一行検定で dim>0 と誤予測
  (false positive) — **Commit 3 の GF(2) 反例の整数レベル確認**。
- SZ6 (s のセクター型保存・K3177 系 proved) も両素数で PASS
  (corroboration)。

これで TAU-SPLIT 検定族も抽出済み 3|h 全素数で実施済み
(q=89 は K3206・q=47/53 は本追補・他は 1550z/1850z)。
TS1/TS3 の反例状況 (K3207 で確定) に変更なし・q=47 は全検定
生存のまま 9 素数目 (3|h では 11 素数目) の支持データ点。
