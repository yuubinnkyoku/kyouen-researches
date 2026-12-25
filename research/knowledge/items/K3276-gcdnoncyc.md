---
id: K3276-gcdnoncyc
kind: theorem-package
status: proved
topics: code, product-code, cyclic-code, grid, automorphism-group, gcd, classification, full-cycle, conjugacy-class, assembly, parity-dichotomy, transpose-duality
aliases: [gcd greater than 1 product non-cyclic universal theorem, THM-GCD-NONCYC, COR-CYC-CLASS cyclic iff gcd 1, COR-SINGLE-UNIV single class and full count |Aut|/(mn) when gcd 1, E_m x E_n full-cycle structure complete, cyclic classification complete for all m,n >= 3, assembly of K3258 K3273 K3274 K3255 K3254 K3253 K3225]
relations:
  - type: resolves-open
    target: K3263
    note: "主 open「m,n ≥ 3 ∧ gcd(m,n) > 1 ⟹ 非 cyclic の全称証明」を解決（K3265 の 36 ケース計算証拠を全称定理に昇格）。アセンブリ: (i) 正方 = K3255 SQ-NOCYC / K3254 E44-NOCYC・(ii) min=4・偶 = K3273 COR-NO4N・(iii) その他 = K3258/K3274 で Aut = S_m×S_n ⟹ K3253 GRID-CLASS。CYC-OBS の重量枚挙子一般化は不要になった。"
  - type: resolves-open
    target: K3254
    note: "K3254 から K3263 に移管されていた全称予想を解決。E44-NOCYC（AGL(4,2) 位数 16 なし）が正方 m=4 の場合としてアセンブリに寄与。"
  - type: resolves-open
    target: K3255
    note: "open「全称予想の非正方検証」を解決（正方 SQ-NOCYC + 非正方 Aut 分類アセンブリ）。COR-CYC-CLASS: E_m×E_n（m,n ≥ 3）は cyclic ⟺ gcd(m,n) = 1。"
  - type: resolves-open
    target: K3253
    note: "open「残る反例探索（Aut が S_m×S_n を超えるケースの体系的特徴づけ）」を解決: Aut ≠ S_m×S_n ⟺ 正方（K3255）or min(m,n) = 4（K3273 leak 族）で、いずれのケースも非 cyclic。GRID-CLASS がアセンブリの核。"
  - type: resolves-open
    target: K3258
    note: "open「full-cycle 数 = |Aut|/N 観測の一般則化」を COR-SINGLE-UNIV で解決: gcd(m,n)=1 の全ケースで #full = |Aut|/(mn)・単一共役類（grid は K3260 COR-GRID・(4,奇) は K3275・(3,4)/(5,4) は K3260 APP-LEAK・転置双対）。gcd>1 は #full = 0。"
  - type: related
    target: K3225
    note: "gcd=1 ⟹ cyclic（CRT 対角シフト）が COR-CYC-CLASS の ⟸ 方向。E_2×E_n は全 n で cyclic（境界・m,n ≥ 3 の仮定は本質的）。"
  - type: related
    target: K3265
    note: "K3265 の dim ≤ 20 全 36 ケース掃引は本定理の計算証拠として完全に整合（検証器 k3265_consistency で 36 ケースの独立再現・カテゴリ別内訳つき）。"
  - type: related
    target: K3273
    note: "AUT4N-COMPLETE が場合 (ii)（min=4・偶 n ≥ 6 の COR-NO4N）と (4,奇) leak の COR-SINGLE-CLASS（K3275 経由）を供給。"
  - type: related
    target: K3274
    note: "BOTHEVEN-AUT が場合 (iii) の両偶 ≥ 6 の Aut = S_m×S_n を供給。"
  - type: related
    target: K3234
    note: "同一の全称命題（cyclic ⟺ gcd=1・m,n ≥ 3）+ Aut 完全決定が 0245z 並走セッションの K3234（grid 記法・c(x,y) 定義可能性と monodromy のルート）で先行全称証明済みだった（本項目出版後に K3297 で発見・同一符号を機械確認）。本項目は独立ルート（Aut 分類アセンブリ）による再証明。数値完全一致。"
  - type: related
    target: K3297
    note: "thread A/B 重複照合の本体記録（erratum 修正を含む）。"
artifacts:
  - research/experiments/gcdnoncyc-1825z-20261225/README.md
  - research/experiments/gcdnoncyc-1825z-20261225/scripts/verify_gcdnoncyc.py
  - research/experiments/gcdnoncyc-1825z-20261225/outputs/gcdnoncyc_verify.json
  - research/experiments/gcdnoncyc-1825z-20261225/outputs/gcdnoncyc_verify.log
open_questions: "CYC-OBS/DIM-OBS の独立 Aut-free ルートとしての一般化（重量枚挙子の一般比較・分類のためには不要になったが独立証明ルートの価値）。E_2×E_n 側を含む m ≤ 2 境界の統合分類。11×11 探索への接続: 非 cyclic 性は重量枚挙子妨害と同型の枝刈り情報になるか（長期レーンへの橋渡し）。"
date: 2026-12-25
session: 2026-12-25 1825z fastlane (task 4)
---

# GCD-NONCYC: gcd>1 積符号の非 cyclic 全称定理と cyclic 分類の完成（K3263 主 open・K3254/K3255/K3253/K3258 移管 open の解決）

（2026-12-25 1825z task 5 補記: 出版後に発見したが、同一の全称命題「m,n ≥ 3 で cyclic ⟺ gcd(m,n) = 1」+ Aut 完全決定は 0245z 並走セッションの K3234（grid(E_m,E_n) 記法・c(x,y) 定義可能性と monodromy のルート）が数時間先行して全称証明済みだった。E_m×E_n と grid(E_m,E_n) は同一符号（K3297 R1 で語集合一致を機械確認）。本項目の価値は独立ルート（Aut 分類完成のアセンブリ）による再証明であり、両ルートの数値は完全一致（K3297 R2-R8・8/8 ALL PASS）。詳細は K3297。）

## 主張（proved・全称・アセンブリ証明＋有限機械アンカー）

1. **THM-GCD-NONCYC**: m, n ≥ 3 かつ gcd(m, n) > 1 ⟹
   **E_m×E_n は非 cyclic**（K3263 主 open の解決）。
2. **COR-CYC-CLASS**: K3225 と合わせて
   **E_m×E_n (m, n ≥ 3) は cyclic ⟺ gcd(m, n) = 1**。
3. **COR-SINGLE-UNIV**: gcd(m, n) = 1 なら full N-cycle は Aut 内で
   **ちょうど 1 つの共役類**で **#full = |Aut|/(mn)**。
   ⟹ E_m×E_n (m,n ≥ 3) の full-cycle 構造の完全決定:
   gcd=1 は単一類・#full = |Aut|/N・gcd>1 は #full = 0。

## 証明（アセンブリの場合分け・m ≤ n に正規化）

cyclic の定義は K3263 LEM-CYCEQ（cyclic 同値 ⟺ Aut が full N-cycle を含む）。

(i) **m = n（正方）**: K3255 SQ-NOCYC（m ≠ 4・Aut = (S_m×S_m)⋊C_2
    に full m²-cycle なし）・m=4 は K3254 E44-NOCYC（Aut = AGL(4,2)
    に位数 16 なし）。gcd = m ≥ 3 > 1。
(ii) **m = 4 < n・gcd > 1**: n 側は偶数（gcd(4,n) > 1 ⟹ 2|n）・n ≥ 6。
    K3273 COR-NO4N（Aut = G_n は full 4n-cycle を含まない）。
(iii) **それ以外**: 転置双対で正規化し Aut = S_m×S_n
    （m 奇: K3258 THM-ODD-CLASS・両偶 6 ≤ m < n: K3274 THM-BOTH-EVEN・
    m 偶 ≥ 6・n 奇: 転置で K3258）⟹ K3253 GRID-CLASS
    ⟹ gcd > 1 なら非 cyclic。（(3,4) は除外ケースだが gcd=1。）

COR-CYC-CLASS の ⟸ は K3225 の CRT 対角シフト (i+1, j+1) ∈ grid ⊆ Aut。
COR-SINGLE-UNIV: gcd=1 の全ケース = (a) Aut = S_m×S_n（非 leak）は
K3260 COR-GRID（#full = (m−1)!(n−1)! = |Aut|/(mn)・単一類）・
(b) (4, 奇 n) は K3275・(c) (3,4)/(5,4) と転置は K3260 APP-LEAK +
leak54 kit。両偶は gcd ≥ 2・正方は gcd > 1 で空。

## 検証（computed・有限完全・決定的）

単一ファイル検証器（stdlib のみ・約 8.6 秒・決定的・別 cwd 再実行で
log byte-identical・JSON は meta.elapsed_sec 以外一致）が
**7 checks ALL PASS**:

- assembly_coverage: dim ≤ 20 全ペア + m,n ≤ 12 全ペアでカテゴリ割当完全・
  判定 = gcd 規則。gcd>1 は 36 ケース（K3265 掃引領域の独立再現）・
  K3263 の 15 ケースは部分集合。
- gridcyc_regression: K3253 GRID-CYC 再検（7 ペア全列挙・最大 86400 組）。
- sqnocyc_anchor: K3255 再検（(S_m×S_m)⋊C_2 全列挙 m=3,4,5・
  m=5 位数ヒストグラム出版値と完全一致・m=6 標本 + π² cycle 数 ≥ m）。
- agl4_regression: K3254 独立再計算（GL(4,2) 位数スペクトル・
  AGL(4,2) 322560 元全列挙で 16-cycle 0）。
- cyclic_counts: COR-SINGLE-UNIV 計数アンカー（grid 恒等式・leak 値・
  H_n 閉形式）。
- k3265_consistency: K3265 領域 36 ケース全部がアセンブリで非 cyclic。
- published_regression: CRT witness 6 ケース・COR-CYC-E3 整合・
  K3223/K3254/K3253/K3260/K3273/K3274/K3275 回帰。

## エピステミック状態

THM-GCD-NONCYC・COR-CYC-CLASS・COR-SINGLE-UNIV は全称（アセンブリ証明:
引用構成要素 K3258/K3273/K3274/K3255/K3254/K3253/K3225/K3260/K3275 は
すべて全称証明済み）。機械検証は有限アンカー（回帰・被覆表）であり、
定理の本体は紙のアセンブリにある。転置双対は K3258/K3274 出版済み機構。
11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費。
