---
id: K3201
title: "SECTOR-IND 予想 (conjectured、9/9): 混合セクター指示ベクトル 1_M は影例外ちょうどで ker2 B(E_q) に入る — dim ker B > 0 ⟺ 1_M ∈ ker2 B ⟺ 全行で Σ_{P∈M} E[j][P] ≡ 2 (mod 4)。q=83 (1730z・K3203) で陽性テストが的中 (dim 2・|M| = 28・全行 ≡ 2)。条件付き定理 (proved、含意として): E3K を仮定すると 1_M ∈ ker2 B ⟺ E3K-S (1) セクター純度 + (2) トリプル 1S+2M — E3K-S の本体が単一ベクトルの kernel 所属検定に還元される。q=89 (1730z fastlane・K3206・dim 6) で GF(2) 定式化は的中 (f_M 全行定数 1 → 1_M ∈ ker2 B) だが mod-4 形態 SI1b は反例 (g(S)=g(M)=0・A_j ≡ |M|−2c mod 4 で「≡2」は |M| mod 4 と f_M 定数 c に依存し非普遍)"
kind: proposition
status: conjectured (SECTOR-IND 10/10・q=89 で GF(2) 定式化的中) + proved (E3K 条件下の同値定理) + falsified (SI1b mod-4 形態・q=89 で反例)
topics: oddq, cprime, shadow, kernel, sector, class-circle, zero-sum
aliases: [sector indicator, 1_M kernel membership, mixed-sector shadow, SECTOR-IND]
renumber_note: "当初 K3200 として起草したが、出版直前の確認で並走 1605z レーンが K3200-oddq-halfneg を先に出版済みと判明したため K3201 に再採番 (AGENTS.md: main 既存の K 番号を優先・相手ファイルには不触)"
relations:
  - type: depends_on
    target: K3138
    note: "Theorem SR (影可解性 ⟺ 1_S ∈ ker2 B(E))。SECTOR-IND は「M-shadow 系 (S = M) の可解性 ⟺ 影例外」という読み替え。mod-4 行和判定 (1_S ∈ ker2 B ⟺ |S| 偶数かつ全行 Σ_S E[j] ≡ Σ_S E[0] (mod 4)) は B の構成から従う初等補題 (K3163 注記)"
  - type: related
    target: K3199
    note: "mod-3 セクター分解 (S_r・M) の定義と E3K-S。本項目の条件付き定理により E3K-S (1)(2) は E3K + SECTOR-IND に還元される。(3) s 型保存は K3177 系として既に proved"
  - type: related
    target: K3163
    note: "E3K (ker2 B ≅ (E_3)^k・正準原子分割・k トリプル) が条件付き定理の仮定。1_M ∈ ker2 B は「M が原子の和集合でトリプルごとちょうど 2 原子」という E3K-S (1)(2) と同値"
  - type: related
    target: K3162
    note: "dim ker B の全データ (q≤83 で例外 {11,17,41,59,83} のみ・他は 0)。SECTOR-IND の陰性側 (dim 0 ⟹ 1_M ∉ ker2 B) は保存素数 4 例 (q=5,23,29,71) で検証"
  - type: related
    target: K3203
    note: "q=83 の抽出 (1730z・stack4 最小構成): SECTOR-IND の陽性テスト的中 (dim 2・SI0/SI1/SI1b とも True・|M| = 28 で全行 Σ_M E[j] ≡ 2 mod 4)。9 素数目のデータ点"
  - type: related
    target: K3177
    note: "NEG-pair s(pair(c)) = pair(c+h)。s はセクター型を保存 (E3K-S (3)・proved) ため、1_M は s 不変 (1_M(s(P)) = 1_M(P))。kernel が s 不変 (T3-INV/K3184 ライン) であれば 1_M の kernel 所属は s と両立する"
  - type: related
    target: K3202
    note: "TAU-SPLIT による精密化 (後追い出版): 行和 A_j = Σ_M E[j] (mod 4) は行の接線ペア tau_j のセクター型のみで決まり、S-tau 行は q≥11 で無条件に ≡ 2。本項目の「全行 ≡ 2」検定は「任意の単一 M-tau 行 ≡ 2」に縮小される (TS3)"
  - type: related
    target: K3205
    note: "q=73/79 (3∤ncls・1850z 抽出) でも SI0/SI1 は False (dim 0 と整合・対象外クラスの陰性確認)。重要なスコープ情報: SI0 (GF(2) matvec・B·1_M = 0) は 3∤ncls 素数でも dim 0 証明書として有効だが、SI1b (mod-4 行和 ≡ 2) は q=67/73/79 で False — SI1b の正当性は 3|ncls の零和構造 (SECTOR-ZEROSUM) に依存し、3∤ncls では成り立たない"
  - type: related
    target: K3206
    note: "q=89 (3|ncls=90・dim 6・k=3) の判定: **GF(2) 定式化の SECTOR-IND は的中** — f_M(j) = 1 が S/M 両クラスの全行で定数 (P1 ✓) → (a_j + a_1)·1_M = 0 ∀j かつ |M| = 30 偶 → 1_M ∈ ker2 B(E_89)・dim > 0 (10/10)。**しかし SI1b (全行 Σ_M E[j] ≡ 2 mod 4) は 3|ncls 素数でも反例**: g(S) = g(M) = 0。機構: A_j ≡ |M| − 2·f_M(j) (mod 4) で |M| = 30 ≡ 2 (mod 4)・f_M ≡ 1 → A_j ≡ 28 ≡ 0。「≡2」は |M| mod 4 と f_M 定数 c の両方に依存 (q=83: |M|=28≡0・c=1 → 2。q=17: |M|=6≡2・c=0 → 2。q=89: |M|=30≡2・c=1 → 0)。mod-4 検定は恒等式 A_j ≡ |M|−2c の c を仮定しない限り証明書として使えない"
artifacts:
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/scripts/check_sector_ind.py
    role: verifier
    note: "SI0 (B·1_M = 0 の GF(2) 直接 matvec)・SI1 (kernel 基底 span 所属・第2実装)・SI1b (全行 Σ_M E[j] ≡ 2 mod 4・第3定式化)・SI2 (kernel 联合定常性原子のセクター純度)。全 8 保存素数で 3 実装一致"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/outputs/sector_ind_check.json
    role: data
    note: "SI0/SI1/SI1b: 影例外 4 例 (q=11,17,41,59) で全 True・dim 0 の保存素数 4 例 (q=5,23,29,71) で全 False。SI2: 例外 4 例で原子セクター純度 True (SZ5 と独立再現)"
  - path: research/experiments/oddq-u1-holes-1850z-20261224/outputs/sector_ind_check_v2.json
    role: data
    note: "SI 検定の拡張版 (1850z・12 素数 = 9 セクター素数 + 67/73/79): SI_iff_dim_all True。3∤ncls 素数では SI0 は dim 0 と整合 (False) だが SI1b は False (mod-4 行和証明書は 3|ncls 現象)"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/scripts/check_sector_ind_q83.py
    role: verifier
    note: "1550z check_sector_ind.py の q=83 拡張 (load_q・QS・例外リストのみの差分)。SI0/SI1/SI1b/SI2 を 9 素数で実施 (1730z・K3203)"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/outputs/sector_ind_check.json
    role: data
    note: "q=83 追加後の SI 検定結果 (9/9・影例外 5 素数 {11,17,41,59,83} すべて True・dim 0 の保存素数 4 例 {5,23,29,71} すべて False・対象外の q=67 (3∤h) も False)"
date: 2026-12-24
---

# SECTOR-IND: 混合セクター指示ベクトルの kernel 所属

## 主張 (conjectured、8/8 検証)

q ≡ 5 mod 6 (保存素数・3 | h) とし、mod-3 セクター分解
(K3199) の混合ペア集合 M (|M| = 2h/3、常に偶数) の
指示ベクトル 1_M ∈ F_2^T について:

**SECTOR-IND**: dim ker2 B(E_q) > 0 ⟺ 1_M ∈ ker2 B(E_q)

すなわち (K3138 Theorem SR により) **M-shadow 系の可解性は影例外
ちょうどと同値**。⟸ は自明 (1_M ≠ 0 なので kernel が非自明になる)。
内容は ⟹ (影例外なら 1_M が必ず kernel に入る) である。

既知の mod-4 行和判定 (K3163 注記・B の構成からの初等補題) により
3 つの同値な形で検証できる:

    1_M ∈ ker2 B ⟺ B·1_M = 0 (GF(2))
                  ⟺ |M| 偶数 かつ 全行 j で (a_j + a_0)·1_M = 0
                  ⟺ 全行 j で Σ_{P∈M} E[j][P] ≡ 2 (mod 4)

(3 番目は行 j=0 の値が実際に 2 (mod 4) であることも含む。
a_j = [E[j] = −1] の指示行。)

## 数値検証 (SI0/SI1/SI1b・3 実装一致・9/9)

- 影例外 (dim > 0): q = 11 (dim 2)・17 (dim 2)・41 (dim 2)・
  59 (dim 4)・**83 (dim 2・1730z・K3203)** — **SI0・SI1・SI1b
  すべて True**。
  特に SI1b: 全行で Σ_M E[j] ≡ 2 (mod 4) が成立
  (|M| = 4, 6, 14, 20, 28 といずれも定数 2)。
- dim 0 の保存素数: q = 5・23・29・71 — **SI0・SI1・SI1b すべて
  False** (行和は 0 と 2 が混在し非定数)。
- 対象外の q = 67 (3 ∤ h・セクター構造なし) も False
  (参考データ点)。

陰性側は安価な dim 0 証明書として使える: 抽出データから
h 個の行和 Σ_M E[j] (mod 4) を計算するだけで (kernel 全計算
なしで) 1 行でも非定数なら dim ker B = 0 が確定する。

## 条件付き定理 (proved、含意として)

**定理 (E3K 条件下)**: E3K (K3163: ker2 B(E_q) ≅ (E_3)^k・
T の正準原子分割 3k atom (サイズ h/(3k))・k トリプル・
kernel = 「原子上定数かつトリプルごと偶数重量」のベクトル)
を仮定する。このとき

    1_M ∈ ker2 B(E_q) ⟺ E3K-S (1) セクター純度 かつ (2) トリプル 1S+2M

### 証明

(⟸) E3K-S (1)(2) が成立するとき、1_M は各原子上定数
(M は原子の和集合) で、各トリプル内の M 原子数は 2 (偶数)。
E3K の構造により 1_M ∈ ker2 B。

(⟹) 1_M ∈ ker2 B とする。E3K より 1_M は原子上定数なので
M は原子の和集合であり、S_r = T∖M も原子の和集合。
各原子は M か S_r のいずれかに含まれる (セクター純度 (1))。
さらに 1_M のトリプルごとの重量 (トリプル内の M 原子数) は
偶数、すなわち各トリプルで ∈ {0, 2}。M の原子数は
|M|/(h/(3k)) = (2h/3)·(3k/h) = 2k 個で、k トリプルでの
合計が 2k・各トリプル ∈ {0, 2} より全トリプルがちょうど 2。
よって各トリプルは 2 M 原子 + 1 S_r 原子 (トリプル構成 (2))。∎

この定理により、E3K-S の残る本体 (1)(2) は「単一の明示的
ベクトル 1_M が kernel に入るか」という検定に置き換えられる。
SECTOR-IND (影例外 ⟺ 1_M ∈ ker2 B) が証明されれば、
E3K + SECTOR-IND から E3K-S 全体 (1)(2)(3) が従う
((3) は K3177 系として既に proved)。

## 予測 (q=83 は的中・今後の抽出テスト)

- **q = 83 (1730z・K3203 で的中)**: 83 ≡ 5 mod 6・h = 42・3|h・
  mod-24 陽性クラス 83 ≡ 11 から dim > 0 が予測され、
  SECTOR-IND は **全行 Σ_M E[j] ≡ 2 (mod 4)** を予測した。
  抽出の結果 dim ker B = 2・|M| = 28 で全行 ≡ 2 が成立
  (**陽性テスト的中**・影例外集合は {11,17,41,59,83} に拡大)。
- q = 89 (≡ 5 mod 6・h = 45・E3K は dim ∈ {2, 6, 10}):
  同様に定数 2 予測。

q=89 抽出 (フル stack4 が必要になる見込み・K3198) は
SECTOR-ZEROSUM (proved)・E3K・mod-24・SECTOR-IND の 4 予測を
同時にテストする次の機会。

## 証明ルートのメモ (未解決)

Σ_{P∈M} E[j][P] ≡ 2 (mod 4) の全行安定性は、E 行成分の
閉形式 (K3195 CPP-CORE の行閉形式 chi(z_a(Q)) = −chi(c*/2)·
(−1)^{[Q>d]}・K3197 COMP-RANK のランク 1 残差 S(a,P) =
(−1)^{[crossed_a]}·X(P)) を混合セクター M 上で文字和として
足し上げることで攻められる可能性がある。M の類はセクター
r+1・r+2 に分布し、tP はトレース写像 T(c) = Tr(m2·ζ^c)/2 の
ファイバーで一定なので、Σ_M は「セクター上の文字和」に
帰着し、SECTOR-ZEROSUM と同じ等比級数 (ζ³ ≠ 1) 構造が
効く可能性がある。ただし E[j][P] は assembly (接線成分・
sel/u 分岐込み) なので、T3-CF チェーン (K3195/K3196/K3197・
並走レーン) の完成が前提になる可能性が高い。

## 限界

- SECTOR-IND は conjectured (9/9・保存素数 q ≤ 83)。
  全称主張しない。q = 89, 101, ... で反例の可能性は
  残る (特に dim > 0 かつ 1_M ∉ ker2 B のパターン)。
- 条件付き定理は E3K (conjectured・4/4) を仮定する含意として
  proved。E3K 自体の証明状況は K3163 による。
- q ≡ 1 mod 6 (3 ∤ h) ではセクター構造自体が存在しないため
  SECTOR-IND は適用外 (q=67 は 67 ≡ 1 mod 6 で対象外)。
- SI1b の定数 2 は行 j=0 の値由来 (|M| と E[0] の M 制限の
  −1 個数で決まる)。「2」という値そのものに普遍的意味は
  主張しない (行間の一致が本質)。

## 追記 (同セッション後半3): TAU-SPLIT による精密化 (K3202)

本項目の行和 A_j = Σ_{P∈M} E[j][P] を行の接線ペア tau_j の
セクター型別に再集計すると、**A_j (mod 4) は typ(tau_j) のみで
決まる** (8/8)。q ≥ 11 では S-tau 行 (tau_j ∈ S_r) は
**dim と無関係に常に ≡ 2** で、影例外との差は M-tau 行の値
(g(M) = 2 ⟺ 例外・g(M) = 0 ⟺ dim 0) に集中する。
Δ := g(S) − g(M) ≡ 2 ⟺ dim 0 (q=5 込み)・Δ ≡ 0 ⟺ 例外。
したがって「全行 ≡ 2」検定は「任意の単一 M-tau 行 ≡ 2」に
縮小される (ただし TAU-SPLIT の分解を仮定)。
詳細・検証 (TS0-TS4) は K3202 と
check_tau_split.py → tau_split_check.json。

## 追補 (1730z fastlane・Commit 6): q=47/53 判定で SECTOR-IND の抽出データ検証が完結

1550z sector_ind_check.json ({5,11,17,23,29,41,59,71}+67) にも
1850z v2 ({5,…,83}) にも **q=47/53 (0630z 抽出データ) が未実施**
だった (q=89 は K3206 で実施済み)。出版済み check_sector_ind.py
(1550z・byte-exact) を load_q 拡張ドライバで q=47/53 に適用
(再抽出なし・キット research/experiments/oddq-gf2-p2prime-1730z-20261224
Addendum 3・scripts/sector_probe_family_published_data.py):

- q=47 (h=24・dim 0): **SI0=False・SI1=False・SI1b=False**
  (M 制限行和 mod 4 は {0,2} で非定数) — dim-0 証明書どおり。
- q=53 (h=27・dim 0): **SI0=False・SI1=False・SI1b=False**
  (行和 {0,2}) — 同上。

**dim > 0 ⟺ SI0 は抽出済み 3|h 全 12 素数で判定済みになった**
(dim>0 側 6 例はすべて SI0=True・dim-0 側 6 例はすべて False・
反例なし)。ドライバは出版スクリプト自身の 8/9 素数ループも
再実行し出版 ALL_PASS 値を完全再現 (cross-check)。
