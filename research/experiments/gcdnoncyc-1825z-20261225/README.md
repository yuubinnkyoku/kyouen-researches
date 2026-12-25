# gcdnoncyc-1825z-20261225 — gcd>1 積符号の非 cyclic 全称定理と cyclic 分類の完成 (THM-GCD-NONCYC)

セッション: 2026-12-25 1825z fastlane (task 4)
claim: `research/knowledge/claims/claim-2026-12-25-1825z-gcdnoncyc.md`
K項目: K3276 (新規)・K3263 / K3254 / K3255 / K3253 / K3258 最小更新

## 主張

**THM-GCD-NONCYC** (全称・アセンブリ証明)。

> m, n ≥ 3 かつ gcd(m, n) > 1 ⟹ E_m×E_n は非 cyclic（K3263 主 open「全称予想」の解決）。

**COR-CYC-CLASS** (全称)。K3225 (gcd=1 ⟹ cyclic) と合わせて

> **E_m×E_n (m, n ≥ 3) は cyclic ⟺ gcd(m, n) = 1**。

**COR-SINGLE-UNIV** (全称)。

> gcd(m, n) = 1 なら full N-cycle は Aut 内でちょうど 1 つの共役類で
> **#full = |Aut(E_m×E_n)|/(mn)**。

これで E_m×E_n (m,n ≥ 3) の full-cycle 構造が完全決定: gcd=1 は単一類・#full = |Aut|/N、gcd>1 は #full = 0。

## 証明（アセンブリの場合分け・m ≤ n に正規化）

cyclic の定義は K3263 LEM-CYCEQ（cyclic 同値 ⟺ Aut が full N-cycle を含む）。

1. **m = n（正方）**: K3255 SQ-NOCYC（m ≠ 4・Aut = (S_m×S_m)⋊C_2 に full m²-cycle なし）・m=4 は K3254 E44-NOCYC（Aut = AGL(4,2) に位数 16 なし）。gcd = m ≥ 3 > 1 なので非 cyclic。
2. **m = 4 < n・gcd > 1**: n は偶（gcd(4, n) > 1 ⟹ 2 | n）・n ≥ 6。K3273 COR-NO4N（Aut = G_n は full 4n-cycle を含まない）。
3. **それ以外（m ≠ n・m ≠ 4・3 ≤ m）**: 転置双対で正規化すると Aut = S_m×S_n:
   - m 奇（n ∉ {m, 4}）: K3258 THM-ODD-CLASS。
   - 両偶 6 ≤ m < n: K3274 THM-BOTH-EVEN。
   - m 偶 ≥ 6・n 奇: 転置で奇側を先頭にして K3258。
   K3253 GRID-CLASS（Aut = S_m×S_n ⟹ cyclic ⟺ gcd(m,n)=1）より gcd>1 なら非 cyclic。
   （(3,4) は THM-ODD-CLASS の除外ケースだが gcd=1 で予想のスコープ外。）

COR-CYC-CLASS: K3225 の CRT 対角シフト (i+1, j+1) ∈ grid ⊆ Aut が gcd=1 で full mn-cycle を与える（⟸）。⟹ は THM-GCD-NONCYC。

COR-SINGLE-UNIV: gcd=1 の全ケース: (i) Aut = S_m×S_n（非 leak）は K3260 COR-GRID（(i)+(ii) 充足 ⟹ 単一類・#full = (m−1)!(n−1)! = |Aut|/(mn)）、(ii) (4, 奇 n) は K3275 COR-SINGLE-CLASS、(iii) (3,4)/(5,4)（および転置）は K3260 APP-LEAK + leak54 kit。両偶は gcd ≥ 2 で空、正方は gcd > 1 で空。

## 検証

`scripts/verify_gcdnoncyc.py`（stdlib のみ・決定的・約 8.6 秒）。7 checks ALL PASS:

| check | 内容 |
|---|---|
| assembly_coverage | dim ≤ 20 全 105 ペア + m,n ≤ 12 全ペアでカテゴリ割当完全・判定 = gcd 規則。gcd>1 は 36 ケース（K3265 掃引領域の独立再現）・K3263 の 15 ケースは部分集合 |
| gridcyc_regression | K3253 GRID-CYC 再検: (3,4)..(5,6) の 7 ペア全列挙（最大 86400 組）で full ⟺ [σ m-cycle ∧ τ n-cycle ∧ gcd=1]・#full = (m−1)!(n−1)![gcd=1] |
| sqnocyc_anchor | K3255 再検: (S_m×S_m)⋊C_2 全列挙 m=3,4,5（72/1152/28800 元）で m²-cycle 0・**m=5 位数ヒストグラムが K3255 出版値と完全一致**・m=6 標本 20000 で 36-cycle 0 + π² cycle 数 ≥ 6（TRANS-CYC 機構） |
| agl4_regression | K3254 独立再計算: GL(4,2) 20160 元の位数は {1,2,3,4,5,6,7,15}（8 なし）・AGL(4,2) 322560 元全列挙で 16-cycle 0 |
| cyclic_counts | COR-SINGLE-UNIV 計数: grid 恒等式 (m−1)!(n−1)! = m!n!/(mn)・(3,5)=48・leak (3,4)=192/(5,4)=36864・H_n 閉形式 (n=3..13) |
| k3265_consistency | K3265 領域 36 ケース全部がアセンブリで非 cyclic（カテゴリ別内訳つき） |
| published_regression | CRT witness 6 ケース直接構成・COR-CYC-E3 (3,n) 整合・K3223/K3254/K3253/K3260/K3273/K3274/K3275 回帰 |

決定性: /tmp に copy して別 cwd で再実行、log byte-identical・JSON は meta.elapsed_sec 以外完全一致を確認済み。

## エピステミック状態

- THM-GCD-NONCYC・COR-CYC-CLASS・COR-SINGLE-UNIV は**全称**（アセンブリ証明: 引用する各構成要素 K3258/K3273/K3274/K3255/K3254/K3253/K3225/K3260/K3275 はすべて全称証明済み）。本キットの機械検証は有限アンカー（回帰・被覆表）であり、定理の本体は紙のアセンブリにある。
- 構成要素のうち転置双対 (Aut(E_m×E_n) ≅ Aut(E_n×E_m)) は K3258/K3274 の出版済み機構。
- E_2×E_n は全 n で cyclic（K3225・境界。m,n ≥ 3 の仮定は本質的）。
- 11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費。

## ファイル

- `scripts/verify_gcdnoncyc.py` — 検証器
- `outputs/gcdnoncyc_verify.log` — 実行ログ (ALL_PASS 7/7)
- `outputs/gcdnoncyc_verify.json` — 機械可読結果
- `MANIFEST-sha256` — ハッシュ
