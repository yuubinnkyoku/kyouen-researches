---
id: K3334-emxen-awlem
kind: theorem-package
status: proved
topics: oddq, code, cyclic-code, product-code, weight-enumerator, six-sum-hash, five-sum-hash, four-sum-hash, three-sum-hash, value-class-dp, route-independence, coverage-check, negative-result, prefilter, gcd, memory-constraint, determinism, environment-reset-incident
aliases: [AW-LEM general weight-w criterion via ordered disjoint (t, w-t) pairs for all t, AW-LEM universal without A2=0 assumption, A11 and A12 instances via five-six and six-six sums, t-route independence A8 t3==t4 and A10 t4==t5 machine check, value-class DP route for small deg g, lemma lineage A2-A34-A56-A78-A910 unified]
relations:
  - type: resolves-open
    target: K3323
    note: "K3323 open_questions「A910-LEM の w ≥ 11 拡張: A_11 = #{互いに素な (5-集合, 6-集合): 5-和=6-和}/462・A_12 = #{互いに素な 6-集合対: 6-和相等}/462（C(36,6)=1,947,792 で実行可能圏）」を解決: AW-LEM 一般形を確立し A_11/A_12 を新インスタンスとして 673 符号バッテリーで全語列挙と完全一致。"
  - type: related
    target: K3323
    note: "補題系譜の統一: A2-LEM (K3266) → A34-LEM (K3268) → A56-LEM (K3269) → A78-LEM (K3319) → A910-LEM (K3323) はすべて AW-LEM の t=1..5 インスタンス。"
  - type: related
    target: K3319
    note: "A78-LEM (w=7,8) は AW-LEM の t=3/t=4 イスタンス。本キットは A_8 の t=3 ルートと t=4 ルートの一致も機械検証。"
  - type: related
    target: K3327
    note: "同セッションの dim 27 境界掃引キット。AW-LEM の O(N^6) 6-和ハッシュは N ≥ 147 で適用外（大 N 掃引は全語列挙が決着）という適用範囲認識を共有。（2026-12-26 0545z fastlane 注記: この relation が意図する dim 27
境界掃引キットは同セッションの環境リセット事故で出版前に喪失し item 化されて
いない。main の K3327 は 0240z セッションの k3red-even（別内容）であり、
target は意図した項目を指していない。）"
artifacts:
  - research/experiments/emxen-awlem-0230z-20261226/README.md
  - research/experiments/emxen-awlem-0230z-20261226/scripts/emxen_awlem_verify.py
  - research/experiments/emxen-awlem-0230z-20261226/outputs/out-awlem_battery.json
  - research/experiments/emxen-awlem-0230z-20261226/outputs/out-awlem_battery.log
  - research/experiments/emxen-awlem-0230z-20261226/outputs/run-all.log
  - research/experiments/emxen-awlem-0230z-20261226/outputs/MANIFEST-sha256
open_questions: "AW-LEM の w ≥ 13 拡張の実行可能性: A_13 は 6-和×7-和突合せで C(36,7)=8,343,680（バッテリー全体で約 5 億 7-和反復・純 Python で 20-40 分圏）・A_14 は 7-和×7-和で同一表から算出可能。t-ルート独立性の追加検証: A_12 の t=5 ルート (5,7)-対/C(12,5)=792 は 7-和表が必要。値類 DP 路の deg g ≥ 9 への適用（状態数 49·2^d の制約・d ≤ 14 あたりまで実行可能か）。"
date: 2026-12-26
session: 2026-12-26 0230z fastlane
---

# AW-LEM（一般形・全 w ≥ 2 全 t）と w=11,12 インスタンス・t-ルート独立性（K3323 open の解決）

（K番号について: 当初この成果に仮番号 K3325 を充てていたが、並走 0240z
セッションが K3324 (k3kernel-31)・K3325 (k3endpt-odd) を取得したため
K3326 へ再採番し出版した（2026-12-26 04:02:45Z）。出版時の空き確認に
使った search_code では K3326-k3evenq0（0240z セッション・03:11Z 出版）
が検出されず、main 上で番号衝突が確定した。AGENTS.md の衝突規約
（後着を次の空き番号へ再採番）により、2026-12-26 0545z fastlane
セッションが K3334 へ再採番した。）

## 主張

1. **AW-LEM（全称・初等・証明つき・一般形）**:
   g | x^N+1（g = 1 を含む）について p_i := x^i mod g とおく
   （⟨g⟩ = {c : deg c < N, g | c}・重量 w 語 ⟺ p-和 0 の w 点
   部分集合・K3268/K3269/K3319/K3323 と同一の設定）。
   このとき**任意の w ≥ 2 と 1 ≤ t < w** に対して:

   > **A_w = #{(T, U): T ∩ U = ∅, |T| = t, |U| = w − t, Σ_T p = Σ_U p} / C(w,t)**
   > （(T, U) は順序つき対）

   証明: (T, U) ⟼ (S = T∪U, T) は全単射。順方向:
   T∩U = ∅・Σ_T = Σ_U ⟹ |S| = w・Σ_S = Σ_T + Σ_U = 0（char 2）。
   逆方向: 零和 w 点集合 S の t 点部分集合 T に U = S∖T を対応させると
   Σ_U = Σ_S − Σ_T = Σ_T（char 2・Σ_S = 0）。零和 w 点集合は
   C(w,t) 個の t 点部分集合を持つので対数 = A_w × C(w,t)。∎
   **A_2 = 0 を仮定しない**（disjointness を明示的に課す）。
   t = w/2 のとき順序つき対数 = 2 × 順序なし対数で、K3323 の
   「A_10 = 順序なし 5-集合対 / 126」と本一般形の「順序つき / 252」は同一。
   系: A2/A34/A56/A78/A910-LEM（K3266..K3323）はすべて
   t = 1..5 のインスタンス（補題系譜の統一）。
2. **新インスタンス（本キットの計算対象）**:
   - A_11 = (5,6)-順序つき対 / C(11,5) = 462
   - A_12 = (6,6)-順序つき対 / C(12,6) = 924
   - A_10 は t=4 ((4,6)/C(10,4)=210) と t=5 ((5,5)/252) の 2 ルート
   - A_8 は t=3 ((3,5)/C(8,3)=56) と t=4 ((4,4)/70) の 2 ルート
   t-ルート間の一致が一般形の「どの t を選んでも同じ」の機械検証。
3. **実装 2 路（双方とも順序つき互いに素対を忠実に数える）**:
   - bucket 路（deg g ≥ 9）: 3..6-和ハッシュ表 + disjointness 走査
     （K3323 a910_hash の直接拡張・O(N^6)）。
   - dp 路（deg g ≤ 8）: x mod g の位数 r による値類分解と値類 DP
     （状態 (a,b,diff)・遷移重み C(m,ca)·C(m−ca,cb) で disjointness
     を重みで厳密に課す）。小 deg 符号は bucket 路のバケット占有率が
     爆発するため DP 路で処理。6 ≤ deg g ≤ 8 は両路二重計算で一致確認。

## 検証

**awlem battery（ALL PASS）**: K3319/K3323 と同じ 673 符号バッテリー
（N ∈ {10,...,36}・dim ≤ 18・A_2 > 0 の 95 を含む）で 6 ルート
すべてが全語列挙（Gray 参照路）と完全一致（mismatch 0）:

- ルート内訳: bucket 557（deg g ≥ 9）・dp 55（deg g ≤ 5）・
  dp+dual 61（6 ≤ deg g ≤ 8・bucket 路との二重計算合致）。
- **A_11 > 0 は 110 符号（max 44,310）・A_12 > 0 は 557 符号
  （max 88,796）**。
- **t-ルート独立性: a8_t3 == a8_t4 が 673/673・
  a10_t4 == a10_t5 が 673/673**（全符号で 2 ルート一致）。
- 割り切れ assert（cnt % C(w,t) == 0）は全 673 符号・6 ルートで成立
  （補題の機械検証）。
- 決定性: 別 cwd ckpt-resume 再実行で checks byte-identical
  （det witness）+ ckpt なし部分再計算 10 レコード
  （重い bucket 符号 N=30/35/36・dp 符号・二重計算符号の代表）が
  本実行 ckpt と完全一致。
- 単体検証: g=1 N=12（零イデアル）で A_8=C(12,8)・A_10=C(12,10)・
  A_11=C(12,11)・A_12=1 を再現・g=x+1（全 p_i=1）で A_11=0 を再現。

## エピステミック状態

- AW-LEM は全称・初等（証明は紙の上で完結・検証器 docstring に同一内容）。
  673 符号の一致は有限検証であって証明の代わりではない。
- bucket/dp 2 路の二重計算合致は実装検証であって AW-LEM の証明の
  一部ではない。
- O(N^6) の 6-和ハッシュは N ≥ 147 では C(147,6) ≈ 1.7e12 で適用外
  （大 N 掃引は全語列挙が決着・K3323 と同一の境界認識）。
- 11×11 空盤の勝敗 UNKNOWN は不変・verdicts は不消費。
