---
id: K3297-emxen-grid-reconcile
kind: reconciliation
status: proved
topics: code, product-code, grid, cyclic-code, automorphism-group, classification, cross-validation, erratum, dedup, notation-identity, thread-reconciliation, k-factor
aliases: [E_m x E_n equals grid(E_m,E_n) notation identity machine-checked, thread A emxen vs thread B grid duplication record, K3234 prior publication of all-parity gcd classification, K3273 G_n equals K3234 V4-flip family, Aut not S_m x S_n iff m=n or 4 in {m,n} erratum fix, cross-thread numerical agreement anchors, merged open questions k>=3 full-cycle counting]
relations:
  - type: related
    target: K3234
    note: "照合対象（thread B 本体・0245z 先行）。(T) と Aut 表の thread A による再導出の対応と数値一致を記録。"
  - type: related
    target: K3276
    note: "THM-GCD-NONCYC は K3234 (T) の独立再証明（アセンブリルート）。K3276 に補記済み。"
  - type: related
    target: K3273
    note: "G_n = K3234 V4フリップ族群（同一群・公式一致）。"
  - type: related
    target: K3274
    note: "両偶 ≥ 6 の Aut = S_m×S_n は K3234 generic 行に含まれる。"
  - type: related
    target: K3253
    note: "GRID-CLASS は K3234 (T) の generic ケースと一致。task 4 で出版した open_questions 記述の erratum を修正。"
  - type: related
    target: K3254
    note: "(4,4) = RM(1,4)・(3,6) は K3234 の行と一致。"
  - type: related
    target: K3255
    note: "正方 Aut は K3234 m=n 行と一致。task 4 記述の erratum を修正。"
  - type: related
    target: K3258
    note: "THM-ODD-CLASS は K3234 m=3/generic 行と一致。E34 は K3234 (3,4) 2304 と一致。"
  - type: related
    target: K3263
    note: "CYC-OBS と同型の重量分布ルートは K3234 S8 が先行使用。"
  - type: related
    target: K3275
    note: "#full 単一類理論は thread B に未対応（重複なし）。K3297 R4 が (4,5) を独立機械確認。"
  - type: related
    target: K3221
    note: "thread A の基本設定（E_n = 偶重量語）。K3233/K3234 と生成元が文字通り同一であることを R1 で機械確認。"
  - type: related
    target: K3236
    note: "thread B の k≥3 拡張。merged open 1（k≥3 #full 理論）の接続先。"
artifacts:
  - research/experiments/emxen-grid-reconcile-1825z-20261225/README.md
  - research/experiments/emxen-grid-reconcile-1825z-20261225/scripts/verify_emxen_reconcile.py
  - research/experiments/emxen-grid-reconcile-1825z-20261225/outputs/emxen_reconcile_verify.json
  - research/experiments/emxen-grid-reconcile-1825z-20261225/outputs/emxen_reconcile_verify.log
open_questions: "1. k≥3 への #full = |Aut|/N 単一類理論の拡張（thread B の pairwise-coprime cyclic 分類 K3235/K3236 と thread A の K3259/K3260/K3275 計数理論の橋渡し・未着手）。2. k≥3 で偶数因子を含む一般分類（K3234 open の継承）。3. V4フリップ族の k≥3 類似物（K3234 open の継承）。4. E_2×E_n の Aut = C_2≀S_n（n ≥ 3）と #full = (n−1)!·2^{n−1} = |Aut|/(2n) 単一類の既存扱い確認（K3222/K3225 に既にあるか要照合・本項目 R6 は n ≤ 4 の brute と構成 witness の回帰のみ）。[2026-12-25 2030z 更新: 4 は K3279 で解決（K3222/K3225 を照合し cyclic 構造は既存だが Aut 同定・#full 計数・単一類は未着手の新規領域と確認。K3279 が COR-E2N-AUT（Aut = C_2≀S_n・|Aut| = 2^n n!・n=2 は反復符号で S_4 例外）・COR-E2N-FULL（criterion: τ n-cycle ∧ Σε 奇・#full = |Aut|/(2n)・単一類・C_Aut(c) = ⟨c⟩）・COR-E2N-SIGN（sgn = (−1)^{Σε}・指数 2・R(∩A) = ∅）を全称確定。R6 brute 値 (2,2)=24・(2,3)=48・(2,4)=384 と回帰一致。）][2026-12-25 2030z 更新2: 2 の第一族 E_2×E_m×E_n（m,n ≥ 3）は K3281 で解決（THM-E2MN: Aut = C_2^{mn}⋊Aut(Q')・Q' = Q_{m,n}（両奇）/ E_m×E_n（それ以外）・u_0 = u_1 の fiber flip C_2^{mn} 機構・R ≠ ∅ ⟺ gcd(m,n)=1・#full = |Aut|/(2mn) 単一類・sgn = (−1)^{Σε}・R(Aut∩A_{2mn}) = ∅。商の Aut は新規の THM-QAUT（パリティなし grid Q_{m,n} = {a⊕b} の完全分類: S_m×S_n / (S_m×S_m)⋊C_2 / C_2≀S_n）で決定され、Aut(Q) = Aut(E_m×E_n) ⟺ 4 ∉ {m,n}（V4フリップ族・AGL(4,2) はパリティ現象）も確定。境界の E_2×E_2×E_n もスライス定数で Aut = S_4≀S_n（n=2 は完全反復で S_8）。残るは k ≥ 4・E_2 因子 2 個以上・4 を 2 つ以上含む族。）]"
date: 2026-12-25
session: 2026-12-25 1825z fastlane (task 5)
---

# EMXEN-GRID-RECONCILE: 2並走スレッドの重複発見・同一性確認・相互検証（K3253-K3276 と K3233-K3238 の照合）

## 発見（2026-12-25 1825z task 5）

repo 上で同じ符号族が2つの互いに無知な並走スレッドで研究されていた:

- **thread A**（E_m×E_n 記法）: K3221-K3225（基本設定・奇×奇 CRT・E_2×E_n 境界・現状）→ K3253（GRID-CYC・E_3×E_9）・K3254（(4,4)=RM(1,4)・(3,6)）・K3255（正方）・K3256（G_6 supergroup）・K3258（m 奇）・K3259/K3260（full-cycle 計数）・K3263（CYC-OBS/DIM-OBS）・K3265（dim≤20 掃引）・K3273（Aut(E_4×E_n)）・K3274（両偶）・K3275（(4,奇) 単一類）・K3276（THM-GCD-NONCYC）。
- **thread B**（grid(E_m,E_n) 記法）: K3233（奇 2因子分類）・**K3234（全パリティ 2因子分類: cyclic ⟺ gcd=1（全 m,n ≥ 3）+ Aut 完全決定表）**・K3235（k=3）・K3236（k≥3 奇）・K3237/K3238（grid-sum 核/イデアル構造）。

K3234（0245z）は thread A の 0930z-1825z 各項目が再導出するより数時間先行して、(T)（= K3276 THM-GCD-NONCYC + COR-CYC-CLASS）と Aut 表（= K3254 (4,4)/(3,6) 行・K3255 正方行・K3258 m=3/generic 行・K3273 V4フリップ族 = G_n・K3274 generic 行）を全称証明済みだった。両スレッドとも相手を一度も引用していない。

## 主張（proved・機械確認）

1. **THM-NOTATION-ID**: E_m×E_n（thread A: X(i,j) = u_i⊕v_j・u ∈ E_m・v ∈ E_n）と grid(E_m,E_n)（thread B: R_{0,a}・C_{0,b} 生成）は**同一符号**（生成元が文字通り同一・dim = (m−1)+(n−1)−[m偶][n偶]）。R1: 3 ≤ m,n ≤ 7 の25ペアで語集合完全一致。
2. **COR-AUT-CHAR（erratum 修正版）**: m,n ≥ 3 で **Aut(E_m×E_n) ≠ S_m×S_n ⟺ m = n ∨ 4 ∈ {m,n}**。task 4 で K3253/K3255 の open_questions に出版した「⟺ min(m,n) = 4」は (3,4)/(4,3)（min=3・|Aut| = 2304 ≠ 144）に対して誤りで、本項目で修正済み。K3276 の場合分けは gcd>1 の範囲では影響なし（(3,4)・(5,4)・(4,奇) はすべて gcd=1 で、gcd>1 ∧ 4 ∈ {m,n} ∧ m≠n ⟹ min=4）。
3. **相互検証（8/8 ALL PASS・決定的・約7秒）**: (3,3) 72（9! 完全列挙）・(3,4) 2304（行定義可能性 + 行保存 82944 全列挙）+ #full 192 = |Aut|/12 + |C(c0)| = 12（単一類）・(4,5) V4族 737,280（24576→6144 写像・K3234 S10 の独立再現）+ #full 36,864 = |Aut|/20 + |C(c0)| = 20（単一類・K3275 の独立機械確認）・(4,6) 4,423,680 の算術三角形（K3256 |G_6| = K3273 = K3234 公式）・Aut 表 36 ペア対応（3 ≤ m,n ≤ 8）・CRT 境界回帰（10 ペア + flip-cycle witness n=2..6,12 + brute (2,2)=24/(2,3)=48/(2,4)=384）・c(x,y) 定義可能性値（6 ペア直接計算）・(4,4) = RM(1,4)（語集合 + 重量分布 {0:1,8:30,16:1} + AGL(4,2) 322,560 全要素 membership）。

## スレッド固有成果（重複なし・維持）

- thread A のみ: #full = |Aut|/N 単一類計数理論（K3259/K3260/K3275）・CYC-OBS/DIM-OBS（K3263）・dim≤20 36ケース掃引（K3265）・E_2×E_n 境界（K3222/K3225）・E_3×E_9 の L(K_9) 構造証明（K3253）・G_6 発見（K3256）。
- thread B のみ: k≥3 分類（K3235/K3236）・grid-sum 核/イデアル構造（K3237/K3238）・c(x,y) 定義可能性手法・S_4/V_4 = S_3 monodromy 論法（(4,偶 n≥6) の no-4n-cycle の独立全称証明）・V4 4対1パラメトライズ。

両ルートの一致自体が相互証拠（K3276 アセンブリ vs K3234 定義可能性+monodromy は独立の全称証明ルート）。

## エピステミック状態

本項目は再証明ではなく照合記録: THM-NOTATION-ID と有限一致点は機械確認（決定的・別 cwd 再実行で log byte-identical・JSON は timestamp なし）。COR-AUT-CHAR は K3234 の全称証明済み Aut 表の読み替え（有限アンカー R3/R5）。erratum は K3253/K3255 の該当箇所を本コミットで修正済み。11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py は repo checkout なし運用の慣例開示。

## リナンバーの記録（2026-12-25 2030z fastlane）

本項目は当初 K3277-emxen-grid-reconcile として出版された（出版コミット
2eff7083・19:28:03Z・fetch-back 17/17 blob SHA 照合一致）。並走 1930z
セッションが K3277-agrid-hol-a-intersect（A-INTERSECT・19:25:07Z 出版）を
先行出版しており K 番号が二重採番になっていたため、repo 慣例（後出版が
リナンバー: evhol K3263→K3264・w37 K3273-3275→K3290-3292 の先例）に従い
本項目を K3297 にリナンバーした（内容は同一・id と参照のみ更新）。
K3297 は最新 main のコミット一覧で空き確認済み（w37 が K3290-3296 使用・
K3278-K3289 は本日の in-flight セッション用に空けた）。参照更新対象:
K3234/K3253/K3254/K3255/K3258/K3263/K3273/K3274/K3275/K3276 の relation・
claim-2026-12-25-1825z-emxenreconcile・log-2026-12-25-emxenreconcile-1825z・
キット README。旧 K3277-emxen-grid-reconcile.md は削除済み。
キットの script/outputs は出版時の決定的成果物なので改変しない。
キット README は参照を K3297 に更新し、MANIFEST の README 行を再計算
（script/outputs 行は不改変）。
