# AG(2,64) u=3 完全 cap の構成的存在 — K1425 予想C1' (u≤2) の反例

## 前提 [PROVEN・K1425]

極大 cap ⟺ 完全 cap (初等同値: p∉S が加可能 ⟺ p を通る全直線が S と ≤1 点
⟺ p がどの secant 上にもない)。ゆえ乱順 greedy の終端は常に完全 cap。

## 主張 [VERIFIED-WITNESS・構成的]

AG(2,64) = GF(2^6) (modulus 0x43) に **u=3 の完全 cap** が存在する:
サイズ27 (seed 65), サイズ26 (seed 65), サイズ25 (seed 67) の3 witness。
いずれも独立検証器 (全ペア secant 列挙・生成器とコード共有なし) で
cap 性・完全性・u=3 が PASS (`out/verify_u3_out.json`, 3/3)。

## 帰結

- **K1425 予想C1'「AG(2,2^h) の完全 cap は u≤2」は反例で閉じる (h=6)**。
- q=4,8 全数観測 (u∈{0,2})・q16/32 標本 (u≤2) は有限事実として有効。
- K1424 定理A/B (u=0/2 ⟺ PG 完全 arc 対応) は無傷。u≥3 型は
  対応の外のさらなる経路 (K1425 u=1 型の拡張)。
- 未決定方向の選び方に明らかなパターンなし (witness 0: {∞,19,23},
  1: {42,60,63}, 2: {5,52,53})。

## [HEURISTIC] q=64 greedy 標本 (計1,055,000 restarts, 決定的)

| run | restarts | seed | u-hist |
|---|---|---|---|
| q64 (witness) | 5,000 | 64 | {0:4901, 1:94, 2:5} |
| q64b | 50,000 | 65 | {0:49038, 1:947, 2:13, 3:2} |
| q64c | 500,000 | 66 | {0:490293, 1:9594, 2:113} |
| q64d/w2 | 500,000 | 67 | {0:490361, 1:9510, 2:128, 3:1} |

合計 u-hist {0:1034693, 1:20145, 2:146, 3:3}, **u≥4 はゼロ標本**
(非存在主張ではない)。u=3 出現率 ≈ 2.8e-6/restart。
サイズ別: 完全 cap はサイズ23..31 (u=1 はサイズ24..29, u=2 は24..27, u=3 は25..27)。
greedy 最小完全サイズは23 (K1416 の下界13・上界23の間・greedy非最適)。

## 較正 [EXACT]

engine (scripts/greedy_u.js) は K1425 `scripts/greedy_u.py` の忠実移植
(同一 greedy アルゴリズム・CPython MT19937 + random.Random.shuffle を bit-exact 再現)。
q16 (20000, seed 42) と q32 (4000, seed 43) の u-hist・size_u が
出版 `out_greedy_u.json` と完全一致 (`out/out_cal.json`, 4/4 比較 PASS)。
MT19937 移植は Python 3.12 の getrandbits(32/31/1)・shuffle 出力と一致で直接較正。
開発バグ開示: (1) 初回の GF modulus を10進誤変換 (0x13→4111) — u値の異常分布で即発覚。
(2) init_by_array/init_genrand の乗算が 2^53 超で精度損失 — Math.imul で修正、
Python 生値 (2746317213/478163327/0/1592467581) との一致で確認。
環境リセット1回 (>280sコマンド): 宣言後・kit出版前だったため publish-then-execute
設計により無損失・同一seedで全出力再生成・較正値は再現済み。

## 残る開放

- u は h とともに増えるか (u_max(h): h≤3: 2 (全数/標本), h=4,5: ≤2 (標本),
  h=6: ≥3 (witness))。q=128 での u=4 探索は未実施。
- u=1/2/3 型完全 cap の分類・計数。u≥4 の存在。

標準 11×11 空盤・19 roots・二石root・第三手・S2・全closure class は全時点
UNKNOWN・verdict 不消費 (本成果は有限幾何 bookkeeping)。
