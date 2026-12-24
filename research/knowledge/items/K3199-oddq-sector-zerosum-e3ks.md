---
id: K3199
title: "SECTOR-ZEROSUM 定理 (proved、q ≡ 5 mod 6 全称): 類円 Z_{q+1} の mod-3 セクター分解はペア対合 c ↦ d−c と内在的に整合し、保存ペア集合 S_r (|S_r| = h/3) と混合ペア集合 M (|M| = 2h/3) の各々で tP の総和が ≡ 0 (mod q)。証明 = K3099 Lemma MU (トレース写像のファイバー = 類ペア) + 等比級数 (ζ³ ≠ 1)。さらに E3K-S: (3) s 型保存は K3177 NEG-pair (s(pair(c)) = pair(c+h)) + 3|h の系として proved (SZ6・全 7 保存素数で数値確認)、(1) セクター純度・(2) トリプル 1S+2M は conjectured (5/5 検証・q=83 は [M,S,M])"
kind: proposition
status: proved (SECTOR-ZEROSUM + E3K-S (3)) + conjectured (E3K-S (1)(2))
topics: oddq, cprime, shadow, kernel, zero-sum, class-circle, trace-map
aliases: [sector zero-sum, mod-3 sector decomposition, E3K-S]
relations:
  - type: depends_on
    target: K3099
    note: "Lemma MU (トレース写像 c ↦ Tr(m²ζ^c)/2 のファイバーは類ペア {c, d−c} ちょうど・非退化円錐と直線の交点 ≤ 2 による・proved) が SECTOR-ZEROSUM のステップ 1"
  - type: depends_on
    target: K3177
    note: "NEG-pair の明示形 s(pair(c)) = pair(c+h) (well-defined 対合・tP(s(P)) = −tP(P)・proved 全奇素数 q) が E3K-S (3) の証明そのもの: 3|h により類残差 (c mod 3, d−c mod 3) は s 不変でセクター型が保存される (系・SZ6 で全 7 保存素数 q=5..59 を数値確認)"
  - type: related
    target: K3163
    note: "E3K の正準原子分割 (3k 原子・k トリプル) にセクター構造の制約を与える細化が E3K-S。q=11,17,41,59,83 で 5/5 検証。サイズ強制: |S_r| = h/3 = k 原子分・|M| = 2h/3 = 2k 原子分なので、セクター純度は全原子の (k, 2k) 分割を強制する"
  - type: related
    target: K3203
    note: "q=83 (h=42, 3|h) の抽出 (1730z・stack4 最小構成): SZ4 相当の q=83 拡大 (r=1・|S_r| = 14・|M| = 28・両ブロック tP 零和) と E3K-S (1)(2) の 5 例目 (原子セクター型 [M,S,M]・トリプル 1S+2M) を確定"
  - type: related
    target: K3204
    note: "SECTOR-ZEROSUM は DIVISOR-ORBIT-ZEROSUM 定理 (1630z・proved) の M=3 特殊化に相当 (mod-3 セクター = M=3 の ι 軌道ブロック)。K3204 は 3|h を仮定せず全真因数 M に一般化"
  - type: related
    target: K3201
    note: "SECTOR-IND 予想 (1550z・conjectured 8/8): 1_M ∈ ker2 B ⟺ 影例外。E3K を仮定すると 1_M ∈ ker2 B ⟺ E3K-S (1)(2) が proved (含意) なので、E3K-S の残る本体は単一ベクトルの kernel 所属検定に還元される"
  - type: related
    target: K3162
    note: "SECTOR-ZEROSUM は kernel 不要 (dim ker B = 0 の保存素数でも成立・SZ4 で q=5,23,29 を含む全 7 保存素数で確認)。影例外の零和構造の「背景定理」として E3K の原子零和の下位構造を成す"
artifacts:
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/scripts/verify_sectors.py
    role: verifier
    note: "SZ1 (tP 規約 tP(rep i) = −T(i+h)、q=11,17,19)・SZ2 (T ファイバー = 類ペア、全類、q=11,17,19)・SZ3 (セクター類和 = 0、q=11,17)・SZ4 (S_r/M の tP 零和、全 7 保存素数 q=5..59)・SZ5 (E3K-S 原子セクター純度・トリプル 1S+2M、4 例外)"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/scripts/analyze_atoms.py
    role: verifier
    note: "4 影例外 (q=11,17,41,59) の原子構造復元 (dim 2 はカーネルサポート 2h/3 の補集合、dim 4 は 6 原子分割)"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/scripts/verify_s_sector.py
    role: verifier
    note: "SZ6 (E3K-S (3) の数値確認: s 対合性・NEG-pair tP(s(P)) = −tP(P)・ラベル集合閉性・セクター型保存、全 7 保存素数 ALL PASS)"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/outputs/sector_analysis.json
    role: data
    note: "SZ1–SZ5 全出力 (ALL PASS。q=19 の SZ3 は 3 ∤ 20 でセクター構造自体が存在しないため対象外)"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/outputs/atoms_all.json
    role: data
    note: "q=11,17,41,59 の原子リスト・s 作用"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/outputs/s_sector_check.json
    role: data
    note: "SZ6 出力 (全 7 保存素数)"
  - path: research/experiments/oddq-q71-sectors-1550z-20261224/notes/notes-1550z.md
    role: log
    note: "SECTOR-ZEROSUM の証明 (§3)・E3K-S の詳細 (§4)・(3) 昇格の追記 (§4)"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/outputs/q83_post.json
    role: data
    note: "q=83 の SZ4 相当データ (1730z・r=1・|S_r| = 14・|M| = 28・両ブロック tP 零和)・原子セクター型 [M,S,M]・s 恒等 [0,1,2]"
  - path: research/experiments/oddq-q83-stack4-1730z-20261224/outputs/atoms_q83.json
    role: data
    note: "q=83 の原子リスト・s 作用 (1550z atoms_all 形式・atoms_all.json は \"83\" エントリ拡張版として同梱)"
date: 2026-12-24
---

# SECTOR-ZEROSUM 定理と E3K-S

## 設定 (q ≡ 5 mod 6、すなわち 3 | h)

類円 Z_ncls (ncls = q+1 = 2h) の mod-3 セクター分解を考える。
ペア対合 c ↦ d−c (d = Klog(τ²) mod ncls) は
2r ≡ d (mod 3) を満たすセクター r をちょうど 1 個保存し、
残り 2 セクターを交換する。よってペア集合 T (h 個の類ペア =
トレース写像のファイバー) は内在的に

- **S_r** (保存ペア): 両類とも ≡ r (mod 3)、|S_r| = h/3
- **M** (混合ペア): 類が {r+1, r+2} (mod 3) に跨る、|M| = 2h/3

に分裂する。この分裂は ker B と無関係に全保存素数で定義される。

## 定理 (SECTOR-ZEROSUM、proved、q ≡ 5 mod 6 全称)

    Σ_{P ∈ S_r} tP(P) ≡ 0 (mod q)  かつ  Σ_{P ∈ M} tP(P) ≡ 0 (mod q)

### 証明

T(c) := Tr(m2·ζ^c)/2 (m2 = τ²τ_K²、ζ = g2^{q−1} は位数 ncls) と
置くと、抽出規約により tP(ペア代表 i) = −T(i+h)。

1. **ファイバー構造** (K3099 Lemma MU、proved): c ↦ T(c) の
   ファイバーは類ペア {c, d−c} ちょうど。特に T(c) = T(d−c)
   であり、ファイバーはすべてサイズ 2 (不動点 2c ≡ d は不存在)。
2. **セクター類和の消滅**: 3 | ncls かつ ζ³ ≠ 1 (ζ は位数 ncls)
   なので等比級数により Σ_{c ≡ a (mod 3)} ζ^c = 0 (a = 0,1,2)。
   トレースの線形性から Σ_{c ≡ a} T(c) = 0。
3. **ペア和への落とし込み**: セクター r の類集合 (2h/3 個) は
   S_r のファイバーで分割される (各ファイバーは 2 類・ともに ≡ r)
   ので 0 = Σ_{c≡r} T(c) = 2·Σ_{P∈S_r} T(rep(P))。
   セクター r+1 の類集合は M のファイバーで分割され (各ファイバー
   は各セクターに 1 類ずつ)、T はファイバー上一定なので
   0 = Σ_{c≡r+1} T(c) = Σ_{P∈M} T(rep(P))。
   tP = −T(rep) により両者の tP 和は ≡ 0。∎

### 数値検証 (補助・独立)

SZ1 (tP 規約、q=11,17,19)・SZ2 (T ファイバー = 類ペア、全類、
q=11,17,19)・SZ3 (セクター類和、q=11,17) は証明の各ステップの
数値確認。**SZ4 は独立検証: 全 7 保存素数 q = 5, 11, 17, 23, 29,
41, 59 で S_r・M の tP 零和が成立** (dim ker B と無関係)。
**q=83 (1730z・K3203) でも SZ4 相当を確認: r=1・|S_r| = 14・
|M| = 28・両ブロック tP 零和** (抽出データ経由・8 保存素数目)。

## E3K-S: (1)(2) 予想 (conjectured、4/4) と (3) 定理 (proved)

dim ker2 B(E_q) = 2k > 0 (影例外) のとき:

1. **セクター純度** (conjectured): E3K の正準原子分割 (3k 個の
   零和原子・サイズ h/(3k)) の各原子は S_r または M の内部にある。
2. **トリプル構成** (conjectured): 各トリプル (3 原子) はちょうど
   1 個の S_r 原子と 2 個の M 原子からなる。
3. **s 型保存** (proved、下記系): s (K3177 NEG-pair 対合) は
   ペアのセクター型を保存する (S_r → S_r、M → M)。

サイズ強制: |S_r| = h/3 = k·h/(3k)、|M| = 2h/3 = 2k·h/(3k) なので、
セクター純度 (1) が成立すれば S_r 原子はちょうど k 個・M 原子は
2k 個であり、全 3k 原子の (k, 2k) 分割は自動的に整合する。
(2) はこの大域的計数より強い (トリプルごとの配分)。

**K3201 による還元 (1550z 追記)**: E3K を仮定すると
(1)(2) は「1_M ∈ ker2 B (SECTOR-IND)」と同値であることが
proved (含意として・K3201)。SECTOR-IND は 8/8 で検証済み
(conjectured) で、影例外 4 例では全行 Σ_M E[j] ≡ 2 (mod 4)
という検定で kernel 全計算なしに確認できる。

### (3) の証明 (proved、q ≡ 5 mod 6 全称・kernel 不要)

K3177 NEG-pair (proved、全奇素数 q) は s の類円上の明示形を
与える: **s(pair(c)) = pair(c+h)** (well-defined 対合・
tP(s(P)) = −tP(P))。q ≡ 5 mod 6 では h ≡ 0 (mod 3) なので、
ペアの類残差 (c mod 3, d−c mod 3) は c ↦ c+h の下で不変
(c+h ≡ c、d−c−h ≡ d−c mod 3)。セクター型 (S_r ⟺ 両類 ≡ r、
M ⟺ 類が {r+1, r+2} に跨る) はこの残差対のみで決まるので、
s は S_r ペアを S_r へ・M ペアを M へ写す。∎

これは kernel 仮定を一切使わない全称主張であり、dim ker B = 0 の
保存素数でもペア集合上でそのまま成立する。

数値検証 SZ6 (verify_s_sector.py → s_sector_check.json):
s 対合性・NEG-pair tP(s(P)) = −tP(P)・ラベル集合閉性・
セクター型保存を全 7 保存素数 q = 5,11,17,23,29,41,59 で確認
(ALL PASS)。

### 検証データ (SZ5、ALL PASS)

- q = 11 (k=1): 原子型 [M, S, M]
- q = 17 (k=1): [M, S, M]
- q = 41 (k=1): [M, S, M]
- q = 59 (k=2): [S, M, M, M, M, S] (両トリプル 1S+2M)
- **q = 83 (k=1・1730z・K3203): [M, S, M]** (5 例目)

q = 71 は dim ker B = 0 (K3198) で原子構造なし (自明に無矛盾)。

## 意義と未解決

- SECTOR-ZEROSUM は影例外の原子零和 (E3K) の「背景定理」:
  S_r・M 全体の零和は無条件で、原子零和はその細化。
  証明負担は「カーネルのサポートがセクターを切らない」こと
  (セクター純度) に集約され、これは F2 カーネルの構造問題として
  未解決。
- E3K-S が証明されれば、E3K の原子分割にセクター代数
  (Z/3 の作用との整合) が入り、k の上限・原子サイズの
  割当に新しい制約が入る可能性がある。
- s 型保存 (3) は proved に昇格済み (K3177 の明示形
  s(pair(c)) = pair(c+h) + 3|h の系)。残る未解決は
  (1) セクター純度 (= ker2 B のサポートがセクターを切らない
  こと) と (2) トリプルごとの 1S+2M 配分。

## 限界

- E3K-S (1)(2) は 5 例の有限検証 (conjectured)。全称主張しない。
  (3) は proved (K3177 NEG-pair + 3|h の系)。
- SZ1–SZ3 の数値確認は q ≤ 19 (T(c) の直接計算は模型構築が
  q ≤ 19 向け)。SZ4・SZ6 は抽出データベースで q ≤ 59・
  SZ4 相当は q=83 まで (1730z)。
- q=89 以降の保存素数での追加検証は今後の抽出に依存
  (q=89 は stack4 最小構成でも見積もり peak ~1.0-1.1GB で
  memcg 1040MB に対し危険域・フル stack4 が必要になる見込み)。
