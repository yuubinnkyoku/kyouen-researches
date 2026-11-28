---
id: K1382
title: "W_22 s=2/s=3 と W_24 s=6 の全数 DP — 極大パリティ一様の 3 データ点は K1298 公式に全数一致、s=6 は safe 局面がドデカッド部分集合と完全一致"
kind: computation
status: computed
topics: [grundy, geometry, statistics]
aliases:
- design parity census 2026-11-29
- W_22 s=2 and s=3 full mask DP
- W_24 s=6 dodecad subset game
- s=6 census of dodecad subsets
relations:
- type: verifies
  target: K1298
  note: 極大パリティ一様の 3 盤（W_22 s=2 偶数・W_22 s=3 奇数・W_24 s=6 偶数）の全数 DP が定理の公式 G = (p − |S|) mod 2 と G ∈ {0,1} に 3 盤とも例外なく一致。K1381 限界に「証明は未取得」と記された描象（極大パリティ一致 ⟹ 一様パリティ）自体が本定理の (b)⟹(a) に含まれることも確認
- type: supports
  target: K1381
  note: 描象（極大 cap サイズのパリティ一致 ⟹ 一様パリティ、混在 ⟹ 高次 G）への第 4〜6 データ点として 3 盤がすべて support（最大 G はいずれも 1）。混在側の対偶（混在 ⟹ G ≥ 2 存在）も K1298 の定理系である
- type: extends
  target: K1343
  note: s=6 行の根拠を公表ツール出力から 2^24 全数マスク走査 DP へ昇格（SAFE/SIZE/GRUNDY は公表値と完全一致）。GSIZE により G = k mod 2 の一様性が k = 0..12 全 13 層で全数確定
- type: related
  target: K1350
  note: s=6 版 census。K1350 が s=7 で D_k ⊆ T_k と層分裂を示したのに対し s=6 では safe 局面 = D_k が全 13 層で成立し（非ドデカッド safe 0 個）、多重度分裂（k=6 の 16/18）は G を分裂させない
- type: related
  target: K1293
  note: W_22 s=3 ゲーム（K_3 = 7・graded・heptad 352）の全数 DP 再確認。公表出力 grundy_w22.txt と SAFE/ROOT/SIZE/GRUNDY 全行一致。極大スペクトルの作業仮説「hexad 3 点」は否定され極大は 7 点 heptad
- type: related
  target: K1300
  note: s パラメータ共演ゲームの規約（局面 = 各ブロックと高々 s 点、手 = 1 点追加、通常プレイ）に厳密に従う。盤は design-kyouen-witt-20261125 の board_w22.txt / board_w24.txt のバイト一致コピー
artifacts:
- path: research/experiments/design-parity-census-20261129/README.md
  role: log
  note: 方法・結果・再現手順・限界の総括
- path: research/experiments/design-parity-census-20261129/MANIFEST-sha256.txt
  role: manifest
  note: 実験dir全ファイルの SHA-256
- path: research/experiments/design-parity-census-20261129/scripts/grundy_dp_full.c
  role: solver
  note: 2^n マスク全走査 bottom-up DP（K1381 の grundy_dp_s4.c の board/s/maxk 一般化）。s=4 再実行が K1381 stats_dp.txt と全行一致
- path: research/experiments/design-parity-census-20261129/scripts/grundy_s_stats_published.c
  role: solver
  note: 公表ツール grundy_s_stats.c のコピー（K1381 MANIFEST と同一 sha）。W_22 s=2/s=3 の第 2 実装
- path: research/experiments/design-parity-census-20261129/scripts/census_w24_s6.c
  role: solver
  note: Golay 張（オクタッド 759 → 4096 語 → 重み 12 が 2,576）による多重度配列と DP 出力の 2^24 全走査クロス集計（K1350 census.c 系統）
- path: research/experiments/design-parity-census-20261129/scripts/verify_structures.py
  role: verifier
  note: heptad 同定・全対極大・k=6 多重度分裂のオクタッド同定・多重度一様性の独立検証
- path: research/experiments/design-parity-census-20261129/output/w22_s2_stats.txt
  role: data
  note: W_22 s=2 の SAFE/SIZE/GRUNDY/GSIZE 全行（SAFE 254・極大 2 のみ 231・GSIZE 片側のみ）
- path: research/experiments/design-parity-census-20261129/output/w22_s3_stats.txt
  role: data
  note: W_22 s=3 の全行（SAFE 18,162・極大 7 のみ 352・GSIZE 片側のみ）
- path: research/experiments/design-parity-census-20261129/output/w24_s6_stats.txt
  role: data
  note: W_24 s=6 の 2^24 全数 DP 全行（SAFE 1,937,867・極大 12 のみ 2,576・GSIZE 13 層すべて片側）
- path: research/experiments/design-parity-census-20261129/output/w24_s6_maxcaps.txt
  role: data
  note: 終端 cap 2,576 個のマスク一覧（Golay 重み 12 語と一致）
- path: research/experiments/design-parity-census-20261129/output/w22_s2_published.txt
  role: certificate
  note: 公表ツールの s=2 実行（DP と SAFE/SIZE/GRUNDY/GSIZE 全行一致）
- path: research/experiments/design-parity-census-20261129/output/w22_s3_published.txt
  role: certificate
  note: 公表ツールの s=3 実行（DP と全行一致）
- path: research/experiments/design-parity-census-20261129/output/census_w24_s6_raw.json
  role: data
  note: s=6 全数 census（safe_k = D_k 全層一致・多重度ヒストグラム・クラス別 G・終端 = ドデカッド・ドデカッド-オクタッド交差 132/495/132 の checks 付き）
- path: research/experiments/design-parity-census-20261129/output/verify_structures.json
  role: certificate
  note: 構造検証の全チェック結果（ALL_OK true）
- path: research/experiments/design-parity-census-20261129/scripts/board_w22.txt
  role: data
  note: design-kyouen-witt-20261125/output/board_w22.txt のバイト一致コピー（sha c1c018e67…）
- path: research/experiments/design-parity-census-20261129/scripts/board_w24.txt
  role: data
  note: design-kyouen-witt-20261125/output/board_w24.txt のバイト一致コピー（sha 467fa7dc2…）
scope: W_22（S(3,6,22)、22 点 77 hexad）の s=2・s=3 ゲーム（2^22 マスク全走査 DP）と W_24（S(5,8,24)、24 点 759 octad）の s=6 ゲーム（2^24 マスク全走査 DP）の極大 cap スペクトル・全数 Grundy 分解、および W_24 s=6 のドデカッド部分集合所属と Grundy の全数 census。
evidence: "2 系統の実装 — (i) K1381 の grundy_dp_s4.c を board/s/maxk に一般化した 2^n マスク全走査 bottom-up DP（再帰・ハッシュなし。移植検証として s=4 再実行が K1381 の stats_dp.txt と全行一致）、(ii) K1341 時代の公表ツール grundy_s_stats.c（DFS + ハッシュマップ）。W_22 s=2 は両実装が SAFE/SIZE/GRUNDY/GSIZE 全行一致（SAFE 254 = 1+22+231、終端 231、GRUNDY 0:232/1:22、G(∅)=0）。safe 局面は 2 点以下の全部分集合のみ（λ3 = 1 より任意の 3 点が一意な hexad に載り 3-集合は常に不安全、K_2 = 2 は K1274 上界 (s−2)λ2/λ3 + 2 = 2 が tight）、極大 cap はすべての 231 対（verify_structures.py で mask レベル一致）で graded 偶数、G = k mod 2 が全層一様。W_22 s=3 は DP が SAFE 18,162・終端 352・GRUNDY 0:9,306/1:8,856・G(∅)=1 で、K1293 の公表出力 grundy_w22.txt と SAFE/ROOT/SIZE/GRUNDY 全行一致、公表ツール s=3 再実行とも全行一致。極大 cap はサイズ 7 の 352 個のみ（C(22,7) = 170,544 の全列挙で max hexad 交わり ≤ 3 は 352 個のみ、すべての hexad と交わるブロッキング集合 = heptad、K1381 dual7 と同じ数）で graded 奇数、G = (k+1) mod 2 が全層一様。W_24 s=6 は 2^24 全走査 DP が約 55 秒で SAFE 1,937,867・終端 2,576・GRUNDY 0:955,651/1:982,216・G(∅)=0、K1343 の根拠 grundy_w24_s6.txt（公表ツール出力）と SAFE/SIZE/GRUNDY 完全一致（ROOT 行第 2 列は misère 値で DP 未計算のため比較外）、GSIZE の 13 行がすべて片側のみで G = k mod 2 が k = 0..12 全層一様（例外 0）。census_w24_s6.c は Golay 張（オクタッド 759 個の線形張 4,096 語、重み分布 0:1/8:759/12:2576/16:759/24:1）で多重度配列を構築し origin/main の dodecads.txt 2,576 マスクと一致を確認、grundy.bin/term.bin との 2^24 全走査クロス集計で (a) 全 13 層で safe_k = D_k（ドデカッド k-部分集合の相異なる個数）が一致しドデカッド部分集合でない safe 局面は 0 個、(b) 多重度は k ≤ 5 で一様 2576/1288/616/280/120/48（= 2576·C(12,k)/C(24,k)）、k = 7 で一様 6、k = 8 で一様 2、k ≥ 9 で一様 1（ドデカッド交差 ≤ 8）、(c) k = 6 のみ多重度 16（21,252 = 759·C(8,6)）と 18（113,344）に分裂し、verify_structures.py の全数検証で多重度 16 クラス = オクタッド 6-部分集合全体、多重度 18 クラス = 非オクタッド 6-集合全体と mask レベル一致（113,344 は K1343 の s=5 safe 6-集合数と同じ）、(d) 多重度分裂は G を分裂させない（両クラスとも G=0 = k mod 2）、(e) DP 終端集合 = ドデカッド集合（一致）、ドデカッド-オクタッド交差は全 2,576 個で {2:132, 4:495, 6:132} の一様（K1350 と一致）。構造機構は safe = ドデカッド部分集合より k-部分集合の合法手が包含ドデカッドの (k+1)-部分集合のみで、子は常に反対パリティの G をもち mex が毎層 k mod 2 に収束する純粋なパリティ鎖。追加観察として s=3-safe 6-集合 2,464 個が K1381 の s=4 解析の W10 非所属 6-集合クラス（s4-safe ∧ 非 W10 = 2,464）と mask レベルで完全一致（67,144 個の s4-safe 6-集合の全数検証）。描象判定は 3 盤とも極大パリティ一様（偶/奇/偶）で Grundy {0,1}・層一様・最大 G = 1 となり support、かつ K1298 が同値定理（(a) ⟺ (b)、G = (p − |S|) mod 2）として既に証明済みのため本計算は定理の全数予測確認を兼ねる。misère は DP 未計算だが K1298 公式から p 偶数盤（s=2, s=6）は先手勝ち、p 奇数盤（s=3）は後手勝ちが従い、公表ツール ROOT 行の第 2 列（s=2 で 1、s=3 で 0、s=6 で 1）と整合。"

---

# W_22 s=2/s=3 と W_24 s=6 — 極大パリティ一様の 3 データ点

## 全数 DP の主結果

| game | SAFE | 極大スペクトル | パリティ | G(∅) | Grundy 分布 | G 則（全数） | 最大 G |
|---|---:|---|---|---:|---|---|---:|
| W_22 s=2 | 254 | {2: 231}（全 231 対） | 偶数一様（graded） | 0 | 0:232, 1:22 | G = k mod 2 | 1 |
| W_22 s=3 | 18,162 | {7: 352}（heptad） | 奇数一様（graded） | 1 | 0:9,306, 1:8,856 | G = (k+1) mod 2 | 1 |
| W_24 s=6 | 1,937,867 | {12: 2,576}（ドデカッド） | 偶数一様（graded） | 0 | 0:955,651, 1:982,216 | G = k mod 2 | 1 |

- 3 ゲームとも Grundy 値は {0, 1} のみ、同一サイズ内で G は一様
  （GSIZE の全行が片側のみ、例外 0）。K1298 の公式
  `G(S) = (p − |S|) mod 2`（p = 極大サイズの共通パリティ）と全数で一致。
- **描象判定** — K1381 の「極大 cap サイズのパリティ一致 ⟹ 一様パリティ、
  混在 ⟹ 高次 G 出現」に対する第 4〜6 データ点は **3 盤とも support**。
  ただし描象自体は K1298（proved）の同値定理 (a) ⟺ (b) に含まれる
  （K1381 限界の「証明は未取得」の記述は本定理で覆盖済み）。
  本計算の新しい内容は極大スペクトルの確定と s=6 の構造 census にある。

## W_22 s=2 — safe は 2 点以下のみ、極大 = すべての対

- S(3,6,22) では任意の 3 点が一意な hexad に載る（λ3 = 1）ため
  3-集合は常に不安全。safe 局面 = 2 点以下の全部分集合
  （254 = 1 + 22 + 231）。
- 極大 cap は**すべての 231 対**（verify_structures.py で全対集合と mask 一致）。
  graded・偶数一様。K1274 の一般上界 `K_2 ≤ (s−2)λ2/λ3 + 2 = 2` が tight。
- 2 実装（マスク走査 DP と公表ツール）が全行一致。

## W_22 s=3 — K1293 の再確認、極大は heptad 352

- K1293 の s=3 ゲーム（K_3 = 7・graded）を全数 DP で再確認。
  公表出力 grundy_w22.txt と SAFE/ROOT/SIZE/GRUNDY 全行一致。
- 極大 cap はサイズ 7 の **352 個のみ**。C(22,7) = 170,544 の全列挙で
  max hexad 交わり ≤ 3 の 7-集合は 352 個のみで、すべての hexad と交わる
  ブロッキング集合（heptad）— K1381 dual7 の数と一致。
- 作業仮説「極大スペクトル = hexad 3 点」は**否定**
  （極大は 3 点ではなく 7 点 heptad）。

## W_24 s=6 — K1343 の s=6 行の全数昇格

- 2^24 マスク全走査 DP（約 55 秒）で SAFE 1,937,867、終端 2,576
  （サイズ 12 のみ）。K1343 の根拠 grundy_w24_s6.txt（公表ツール出力）と
  SAFE/SIZE/GRUNDY 完全一致。
- GSIZE の 13 行がすべて片側のみで **G = k mod 2 が全層一様**（全数）。
  K1343 の s=6 部分が公表ツール出力から独立系統の全数 DP に昇格。

## s=6 census — safe 局面 = ドデカッド部分集合そのもの

全 13 層で safe_k = D_k（ドデカッド k-部分集合の相異なる個数）が一致し、
ドデカッド部分集合でない safe 局面は **0 個**（2^24 全走査）。
つまり s=6 ゲームは「ドデカッドの部分集合ゲーム」と同一視できる。

| k | safe = D_k | 多重度 | G |
|---:|---:|---|---:|
| 0 | 1 | 2576 一様 | 0 |
| 1 | 24 | 1288 一様 | 1 |
| 2 | 276 | 616 一様 | 0 |
| 3 | 2024 | 280 一様 | 1 |
| 4 | 10626 | 120 一様 | 0 |
| 5 | 42504 | 48 一様 | 1 |
| 6 | 134596 | **16: 21,252 / 18: 113,344** | 0 |
| 7 | 340032 | 6 一様 | 1 |
| 8 | 637560 | 2 一様 | 0 |
| 9 | 566720 | 1 一様 | 1 |
| 10 | 170016 | 1 一様 | 0 |
| 11 | 30912 | 1 一様 | 1 |
| 12 | 2576 | 1 一様 | 0（終端） |

- 多重度の k ≤ 5 一様値は 2576·C(12,k)/C(24,k)。k ≥ 9 はドデカッド交差 ≤ 8
  により自動的に 1。
- **k=6 の分裂の同定（全数・mask レベル）**: 多重度 16 クラス 21,252 =
  759·C(8,6) は**オクタッドの 6-部分集合全体**、多重度 18 クラス 113,344 は
  非オクタッド 6-集合全体と一致。113,344 は K1343 の s=5 safe 6-集合数と同じ
  （s=5 で不安全なオクタッド 6-部分集合が多重度 16 側に対応）。
- 多重度分裂は **G を分裂させない**（両クラスとも G = 0 = k mod 2）—
  K1381 の「プロファイルは分裂するが G は分裂しない」の s=6 版。
- 終端 = ドデカッド 2,576 そのもの。ドデカッドの外部点 12 個の追加は
  すべて不合法（ドデカッド-オクタッド交差 {2:132, 4:495, 6:132} の最大 6 +
  外部点で 7 になる）。K1350 の「s=7 ではドデカッドは非極大（12 手合法・G=1）」は
  s=6 では「極大・終端・G=0」に反転。
- 機構: safe = ドデカッド部分集合なので、k-部分集合の合法手は
  包含ドデカッドの (k+1)-部分集合のみ。子は常に反対パリティの G をもち、
  mex が毎層 k mod 2 に収束する**純粋なパリティ鎖**。

## 追加観察 — K1381 の k=6 分裂の幾何的内容

- s=3-safe 6-集合 2,464 個は、K1381 の s=4 解析の
  「W10 語に含まれない 6-集合」クラス（s4-safe ∧ 非 W10 = 2,464）と
  **mask レベルで完全一致**（67,144 個の s4-safe 6-集合の全数検証）。
  6-集合については「hexad と 4 点交わる ⟺ W10 語に含まれる」（s=4-safe 範囲）。

## 比較

- **K1343（W_24 s=1..6）**: s=6 の一様パリティ G = k mod 2 を全数 DP で
  確定。K1343 の「s=2,4,5,6 で k mod 2、s=1,3 で (k+1) mod 2」という整理は
  極大サイズのパリティ p で統一される（W_24 では s=1 の極大サイズ 1 と
  s=3 の極大サイズ 3 のみ奇数で、他は s=2 で 2、s=4 で 4、s=5 で 6、
  s=6 で 12 とすべて偶数 — G = (p − k) mod 2 に書き換えると
  K1298 の公式そのものになる）。
- **K1350（W_24 s=7）**: s=6 では D_k = safe 全体（層分裂なし・終端はドデカッド
  自身）、s=7 では D_k ⊆ T_k で 9/10/11 層が D と T\D に分裂 —
  同じボードの s 隣接 2 値で構造が反転する対比。
- **K1381（W_22 s=4）**: 非 graded（8/10 混在）でも一様パリティ。
  本項の 3 盤は graded でパリティ一様 — 「非 graded でも一様」に
  「graded なら一様（K1298 により必然）」を加えた。

## 限界

- すべて全数有限計算で、新しい数学的証明は含まない。
- 「safe = ドデカッド部分集合」は全数計算であり、設計論的証明
  （例: オクタッド交差 ≤ 6 の 7-集合はドデカッド部分集合）は未取得。
- misère 値は DP で未計算（K1298 公式と公表ツール ROOT 第 2 列からの間接確認）。
- W_22 s=3 の 4/5-集合層（6,160・7,392）の構造同定は未実施
  （5-集合 7,392 が K1341 s=5 表の k=5 と同じ数なのは未検証の一致）。
