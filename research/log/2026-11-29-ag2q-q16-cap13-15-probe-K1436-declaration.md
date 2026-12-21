# K1436 宣言: AG(2,16) cap 13/14/15 probe (事前登録・publish-then-execute)

- 日時: 2026-11-29
- HEAD pin: `d69f47e51cb235022b5d2f334ab06d53808f7f21` (宣言時点の main)
- 仮番号: K1436 (K1435 完了直後に着手・統合時に衝突すれば再採番)
- 実験dir (kit): `research/experiments/ag2q-q16-cap13-15-hyperoval-probe-20261129/`
- 方式: 自実行・GitHub API 出版のみ・branch/PR なし (publish-then-execute)
- 位置づけ: K1435 resume (a)「中間層ゼロの一般偶数q化」の q=16 側第一歩。

## 主張 (宣言時点の事前登録)

AG(2,16) (GF(16)=GF(2)[t]/(t⁴+t+1)・mod 0x13・点 id=y·16+x) でサイズ t∈{13,14,15}
(=q−3..q−1) の cap を決定的 greedy-restart (xorshift・seed 昇順) で各 200 標本生成し、
(a) u (K1418/K1423 規約・17 方向)、(b) PG(2,16) の 18-arc (hyperoval) への拡張可能性
  (constructive witness 記録・budget 3×10⁶ node)、(c) witness の無限遠点数と u の一致、
を測定する。併せて正則 hyperoval (放物線 y=x²+垂直∞+核) の 16 点アフィン部分の
全 120 通り 14 点部分集合について「H 外アフィン点の追加不能性」を全数検査する。

### 事前登録表 (fresh run が byte 再現すべき値・開発測定の固定)

- t=13: 200 標本・extendable 199・非包含 1 (seed 949・S=[78,241,248,25,45,27,51,0,184,42,1,131,154]・u=0・**PG完全**・拡張 DFS nodes=1 で即枯渇 = 1点も追加不能)・uHist {0:157, 2:43}
- t=14: 200 標本・extendable 200・uHist {0:157, 2:43}
- t=15: 200 標本・extendable 200・uHist {0:157, 2:43}
- (t=13/14/15 の同一 seed は greedy path の prefix 階層であることを開示: 同一
  histogram は prefix ネスティングの帰結。)
- witness 無限遠数 == u: 599/599 (非包含 1 は witness なし)。
- bonus: 120/120 の 14 点部分集合で H 外アフィン点追加不能。
- 核 = 256 (∞_{m=0})・hyperoval アフィン部分 16 点。

### 解釈の事前登録

- seed 949 の 13-cap は PG(2,16) 完全 arc かつ hyperoval 非包含
  (**サイズ 13 = q−√q+1 は Ball–Lavrauw Thm 50 (K1423 T3 と同一の expository 引用・
  原典照合は K1423 どおり未実施) の上界ちょうど**)。q=8 の完全 6-arc (escape 層) と同型。
- t≥14 (=q−√q+2) の包含 400/400 は上界引用と整合する [HEURISTIC] 支持証拠
  (greedy の hyperoval-bias を開示・全数主張しない)。

### 検証 (fail-closed)

- Python 独立実装: 共線判定で PG(2,16) の線を独自構築し、全 600 record の cap 性・u・
  witness の 18-arc 性・包含・無限遠数==u を再検査、完全 13-arc に独立全数拡張探索、
  核一意性。**16 checks ALL=PASS 必須**。
- 決定性: probe 2走 byte-identical。
- 開発バグ事前開示: (1) verify 初版 collinear の垂直線退化 (全点 True)、
  (2) line 重複 key 誤り、(3) u の direction 復元の line-index 依存 (無限遠点からの
  復元に変更)、(4) probe の `const blocked` 再代入 (実行時即検出)、
  (5) 初期「hyperoval−2点+外部1点」構成は全 trial 空振り (14 点部分集合に追加可能な
  外部点が存在しない) → bonus 全数検査に転用。

## スコープ

[HEURISTIC] 標本調査 + [WITNESS] 1 個の完全非包含 arc + [EXHAUSTIVE] bonus 検査に限定。
t=14/15 の AG(2,16) 全数 census は範囲外。u=|H∩ℓ∞| の一般証明は未解決のまま。
標準 11×11 空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・S2・
全 closure class は全時点 UNKNOWN・verdict 不消費。
