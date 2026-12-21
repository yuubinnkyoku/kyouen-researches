# W_22 s=4 ゲームの全数 Grundy 分解と層構造 — 非 graded でも一様パリティ

- 実験日: 2026-11-28
- 対象: `research/experiments/design-kyouen-witt-20261125/output/board_w22.txt`
  （S(3,6,22)、22 点・77 hexad）の **s=4 共演ゲーム**
  （局面 = どの hexad とも高々 4 点で交わる点集合、全 311,543 局面）
- 目的: K1376 が記録した「W_22 s=4 ゲームは非 graded（極大 cap サイズ 8: 61,050 +
  10: 616）」の全数 Grundy 分解と層構造の解明。W10 語（重み 10 コード語 616 個
  = 極大 cap 全体）の k-部分集合と G 層の対応、極大拡大プロファイルと mex の機構、
  K1343（W_24 small-s 一様パリティ）との比較。
- 制限: 並列度は単一プロセス。全計算で 2^22 マスク走査（数秒）。

## 結果の要旨

1. **全数 DP（2 実装完全一致）**:
   - 新規 2^22 マスク走査 bottom-up DP（`scripts/grundy_dp_s4.c`、再帰・ハッシュなし）
   - K1341 時代の公表ツール `grundy_s_stats.c`（DFS + ハッシュマップ、s=4 で実行）

   の 2 つが SAFE / ROOT / SIZE×11 / GRUNDY×2 / GSIZE×11 の全行で完全一致。

2. **主結果 — 非 graded なのに一様パリティ**:
   SAFE = 311,543、Grundy 値は **0 と 1 のみ**、
   **G(k) = k mod 2 が k = 0..10 の全サイズで一様**（例外なし・全数検証）。
   空局面 G = 0（**後手勝ち**）。
   - K1376 が記録した極大 cap の混在（サイズ 8: 61,050 + 10: 616、合計 61,666）を
     DP で再確認（`k1376_max4caps_masks_equal`: 61,666 マスクが origin/main の
     `max4caps.txt` とマスクレベルで一致）。
   - それでも Grundy は一切混在しない。非 graded でも G ≥ 2 が現れない
     **初めての Witt 設計ゲーム**。鍵は極大 cap のサイズが 8 と 10 で
     **パリティが一致**（ともに偶数）すること。

3. **G 層の構造記述**（全数検証、`output/correspondence.json` 41/41 チェック PASS）:

   | k | G | 個数 | 構造的記述 |
   |---:|---:|---:|---|
   | 0-7 | k mod 2 | 215,981 | パリティ層。族所属は G を分裂させない（後述のプロファイル分裂はある） |
   | 8 | 0 | 88,770 | **極大 8-cap（終端）61,050 ⊔ W10 語の 8-部分集合 27,720 = 616·C(10,8)**。終端側は手なし → mex∅ = 0、W10 側は子 {G1: 2} → mex{1} = 0。二種が同じ G を共有 |
   | 9 | 1 | 6,160 | **W10 語の 9-部分集合** = 616·C(10,9)（多重度 1）。唯一の子 = その W10 語（G0） → mex{0} = 1 |
   | 10 | 0 | 616 | **W10 語そのもの = 終端 cap 全体**（手なし） |

   - W10 語族は **3-(22,10,48) 設計**: 各 k ≤ 3 の安全集合はちょうど
     616 / 280 / 120 / 48 個の W10 語に含まれる（全数・一様、
     280 = 616·10/22、120 = 280·9/21、48 = 120·8/20）。
   - 不安全 5-集合 = hexad の 5-部分集合全体（C(22,5) − safe5 = 462 = 77·6）。
   - k=8 での 2 分割は排他的: 極大 8-cap はどの W10 語にも含まれず（w10 = 0）、
     W10 8-部分集合はどの極大 8-cap にも含まれない（t8 = 0、同サイズなので自分以外
     あり得ないことと整合）。

4. **非 graded 構造の層への現れ方 — G は分裂せずプロファイルだけ分裂**:
   同じ (k, G) の中に「合法手数・子プロファイル」の異なる複数クラスが混在する
   （order-insensitive ハッシュで全数確認、`output/layers_raw.json`）:
   - k=4: {G1: 18}×6,160 + {G1: 16}×1,155（W10 所属数 18/16 に対応）→ ともに mex{1} = 0
   - k=5: {G0: 15}×18,480 + {G0: 17}×7,392 → ともに mex{0} = 1
   - k=6: {G1: 12}×55,440 + {G1: 10}×9,240 + {G1: 16}×2,464（W10 所属数 2/0 に対応）→ mex{1} = 0
   - k=7: {G0: 6}×73,920 + {G0: 7}×36,960 + {G0: 1}×2,640 + {G0: 15}×352 → mex{0} = 1
     - 73,920 = 616·C(10,7)（W10 7-部分集合、t8 = 3 + W10 = 1）
     - 352 = **heptad（ブロッキング 7-集合）**: 全 15 手が合法で、子はすべて極大 8-cap
     - 2,640: 手が 1 手だけのクラス（構造的同定は未実施 — 限界）
   - **二部構造の機構**: G1（奇数 k）局面の子はすべて G0、G0（偶数 k）非終端局面の
     子はすべて G1（終端なら子なし）。よって G はパリティのみで決まり、
     拡大プロファイル（どの極大 cap に何通りで拡大するか）は G に影響しない。
   - k=7 の双対性（全数、`output/dual7.txt`）:
     **「hexad と 4 点以上交わる 7-集合がある」⟺「hexad と全く交わらない
     7-集合がある」**。よって max 交わり ≤ 3 の 7-集合 = ブロッキング 7-集合
     = heptad 352 個、が 15 手クラスに一致。
   - 極大拡大プロファイル（t8 = 含まれる極大 8-cap 数、t10 = 含まれる W10 語数）:
     k=7 で (1,0)/(3,1)/(7,0)/(15,0)、k=8 で (1,0)/(0,1)、k=9,10 で (0,1)。
     9-集合は必ずちょうど 1 個の W10 語に拡大する。

5. **K1343（W_24 small-s）との比較**:
   - W_24 s=1..6 は全サイズ一様（s=2,4,5,6 は G = k mod 2）。
     **W_22 s=4 は「非 graded だが G = k mod 2 一様」で同じパリティ則に属する**。
     パリティは崩れない（崩れる場所は存在しない）。
   - G ≥ 2 が出る W_24 s=7（極大 12/13 のパリティ混在）や W_22 s=5（極大 11/12/15
     のパリティ混在）と対照的。**極大 cap のパリティが一致している限り
     一様パリティが保たれる**という描象を supports する。
   - W_22 s=5（K1341/K1376）との対比: s=5 は k ≤ 7 で (k+1) mod 2・k ≥ 8 で G2/G3 混在、
     空局面 G = 1（先手勝ち）。s=4 は全サイズ一様・空局面 G = 0（後手勝ち）。
   - W10 8-部分集合は s=5 ゲームでは G3@8 層（27,720）だが、s=4 ゲームでは
     G0@8 層 — 同じ集合族が s によって異なる役割を持つ。

## 方法

- `scripts/grundy_dp_s4.c`: 2^22 マスク全走査で safe（hexad と ≤ 4 点）をマークし、
  サイズ降順（10 → 0）の厳密 bottom-up DP（Gosper 列挙 + g[] 配列直接参照）。
  合法手は「p を含む hexad H で |m ∩ H| ≥ 4 があると違法」で判定。
  出力 `stats_dp.txt` / `maxcaps.txt`（grundy.bin / term.bin は 8 MB なので保存せず
  再実行で再現）。
- `scripts/grundy_s_stats_published.c`: K1341 の artifact を出した公表ツール
  （`research/experiments/pg2q7-cap-game-20261125/scripts/grundy_s_stats.c`）のコピー。
  `grundy_s_stats_pub.exe board_w22.txt 4` として s=4 を実行（第 2 実装）。
  ROOT 行の第 2 列は misère 勝敗（本 DP とは意味が違うため assemble では第 1 列のみ比較）。
- `scripts/census_s4.c`: grundy DP 出力（bin 2 種）+ hexad コード F2 張（[22,11]、
  2,048 語、重み分布 {0:1, 6:77, 8:330, 10:616, 12:616, 14:330, 16:77, 22:1}）から
  W10 語を抽出し、(k, G) × W10 所属 × 終端 × 子プロファイル × 拡大プロファイル
  (t8, t10) の全数 census。W10 k-部分集合の多重度ヒストグラム、
  恒等式チェック（checks_fail 0）を含む。
- `scripts/assemble.py`: 公表 artifact（K1376 の `families_raw.json` s4_game・
  `max4caps.txt`）と origin/main の board との突合、2 実装の全行一致、
  一様パリティ・層記述・mex 機構・拡大プロファイルの 41 チェック。
  board の突合は改行正規化後の sha256（Windows checkout の CRLF を吸収）。
- `scripts/dual7.py`: k=7 双対性の全数検証（C(22,7) = 170,544 全列挙）。

## 再現手順

```sh
cd research/experiments/w22-s4-game-20261128
gcc -O2 -o scripts/grundy_dp_s4.exe scripts/grundy_dp_s4.c
./scripts/grundy_dp_s4.exe scripts/board_w22.txt 2>output/dp_stderr.txt > output/stats_dp.txt
# （output/grundy.bin, output/term.bin, output/maxcaps.txt が再生成される）
gcc -O2 -o scripts/grundy_s_stats_pub.exe scripts/grundy_s_stats_published.c
./scripts/grundy_s_stats_pub.exe scripts/board_w22.txt 4 > output/stats_published.txt
gcc -O2 -o scripts/census_s4.exe scripts/census_s4.c
./scripts/census_s4.exe scripts/board_w22.txt 2>output/census_stderr.txt
uv run --locked python scripts/dual7.py
uv run --locked python scripts/assemble.py
# 最後に MANIFEST-sha256.txt を再生成（README/output/scripts の sha256 一覧）
```

## 限界

- 2,640 個の「手が 1 手」7-集合クラスの構造的同定（orbit・生成則）は未実施。
- W10 語族 3-(22,10,48) の k=4 での所属分裂（16/18）、k=6 での分裂（0/2）の
  設計論的説明は未実施（k=5 は一様 6）。
- 極大 8-cap 61,050 個の orbit 分解・hexad 交わりシグネチャは未実施
  （K1376 の s=5 側 census にある blocking 集合情報との接続も未探究）。
- 「極大 cap のパリティ一致 ⟹ 一様パリティ」という描象は本実験では有限計算の
  積み重ねから得た示唆であり、数学的証明は未取得。
- grundy.bin / term.bin は保存していない（各 4 MB、DP 再実行で完全再現）。
