# AG(2,q) complete-cap minima: counting lower bounds, exact values for q=4,5,8,9,16, and the PG(2,q) correspondence

高速レーン 2026-11-29。K1409レジューム候補①②③に対応:

- ①AG(2,16) 完全capの最小サイズを厳密決定 → **9**
- ②下界の一般化: セカントの方向マッチング構造・共点構造による3補題
  (Lemma A/B/C) と全 q∈{4,5,8,9,16,32}・k∈[3,16] の判定表
- ③PG(2,q) 完全arc ⟺ AG(2,q) 完全cap の対応 (外部直線を介する) の形式的整理
  + 二重計数式 q²+q+1−C(k,2)−k(q+2−k) の有限検証
  + **PG(2,q) 完全arcの最小サイズを q=4,5,8,9,16 で厳密決定 (6,6,6,6,9)**

## 主結果

| q | AG(2,q) min complete cap | 根拠 | PG(2,q) min complete arc |
|---|---|---|---|
| 4 | 4 | 完全列挙 (120個の完全4-cap; K1408較正一致) | 6 |
| 5 | 5 | Lemma A で k≤4 排除 + witness | 6 |
| 8 | 6 | Lemma C で k=5 排除 + witness (K1300の極大{6,...}と整合) | 6 |
| 9 | 6 | Lemma A で k≤5 排除 + witness | 6 |
| 16 | **9** | Lemma A/C で k≤7 排除・k=8 は健全な枝刈り付き全探索で EXHAUSTED (15,902,266 nodes)・k=9 witness (2個) | **9** |
| 32 | 10 ≤ min ≤ 15 | Lemma C で k≤9 排除 (k=9: lhs=65 < rhs=162)・k=15 witness。k=14 は SA 141 restarts で best energy 1 (未発見・ヒューリスティック evidence のみ) | 10 ≤ min ≤ 15 |

PG列の証明: k-arc は C(k,2)+k(q+2−k) < q²+q+1 なら外部直線を持ち
(D1 の二重計数)、完全arc は外部直線 ℓ を無限遠直線に移すと AG(2,q)
の同サイズ完全cap を与える (D2)。よって PG の完全arc 最小値 ≥ AG の
完全cap 最小値 (小さい k では外部直線が常に存在するため)。逆向きは
「全方向セカント被覆」付き AG 完全cap が PG 完全arc になることから
witness で与える (q=16 の両 witness は 17/17 方向を被覆)。

## 構成

- `PROOF.md` — 補題 A/B/C、PG対応 D1/D2/D3 の証明メモ
- `scripts/capmin2.py` — GF/plane 構成 (self-test 付き)・下界機械・決定論的seeded SA・witness 検証
- `scripts/verify_independent.py` — 独立検証器 (GF(2^d) は log/antilog 表、GF(9) は 2x2 行列、行列式による共線判定のみ使用; capmin2 と別コード経路)
- `scripts/census.py` — AG 直線センサス + PG リフト + 方向被覆
- `scripts/gen_bounds.py` — 判定表 out/bounds_table.json 生成
- `scripts/run_all.py` — q≤9 の全結果の鮮度再生成 (決定論的)
- `scripts/dump_q.py` — q=16/32 平面のバイナリダンプ
- `scripts/search.js` — 増分更新 SA + directed repair (Node, 決定論的 xorshift128)
- `scripts/bb16.js` — 三角形正規化 + 正準順序 + must-join counting 枝刈りによる網羅的バックトラック (q=16)
- `out/` — 全出力 (sha256 snapshotted; `run_all.py` は byte-identical 再現を確認済み)

## 網羅探索 (bb16.js) の健全性

- 三角形正規化: 完全cap (k≥3) は三角形を含み、AGL(2,16) は非共線3点組上で推移的・cap/セカント/被覆/完全性を保存
- 分枝: 次点は「加可能」(その時点で3共線を作らない) かつ id が前点より大 (正準順序・重複なし)
- 枝刈り (sound): 「将来のどの置局でも覆えない」未カバー点は自ら S に入るしかない (must-join)。must-join 点数が残り予算 r を超えたら枝刈り。加可能性は単調減少するため現時点の加可能集合は未来の上界評価になり、prune は sound。r≤2 でのみ適用
- 較正: K=6 EXHAUSTED (18,230 nodes; Lemma A と一致)・K=7 EXHAUSTED (768,616 nodes; Lemma C と一致)・K=9 FOUND (5,272 nodes; witness [0,1,16,17,36,40,70,133,138] はSA witness とは別)・K=8 EXHAUSTED (15,902,266 nodes; 再実行で node 数同一・決定論的)

## 開示

- q=4 完全列挙は空集合を除き 1,792 cap (K1408 の「1,793」は空集合込みと解釈できる; 完全cap {4:120, 6:48} は正確一致)
- q=32 k=14 の「存在しない」という主張はしていない (SA が 141 restarts・best energy 1 で発見できなかったというヒューリスティック evidence のみ。min は 10..15 のまま)
- 探索系は決定論的 (seeded)。環境リセットにより作業treeが1回全滅したが全成果は鮮度再実行で byte-identical 再現済み
- 文献 (Davydov–Marcugini–Pambianco 系の complete caps/saturating sets) との照合は未実施。AG/PG最小値が既知の結果と重なる可能性は排除しない
- 標準11×11空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・S2・全closure class は全時点 UNKNOWN・verdict 不消費 (本成果はbookkeepingのみ)

## 再現

```sh
python3 scripts/run_all.py              # q≤9 全結果 (~100s)
python3 scripts/dump_q.py 16 scripts/lines.bin scripts/ptlines.bin scripts/meta.json
node scripts/bb16.js 8                  # EXHAUSTED, 15,902,266 nodes (~90-120s)
node scripts/bb16.js 9                  # FOUND
node scripts/search.js scripts 9 91 30  # SA k=9 witness
python3 scripts/dump_q.py 32 scripts/q32/lines.bin scripts/q32/ptlines.bin scripts/q32/meta.json
node scripts/search.js scripts/q32 15 11 30   # q32 k=15 witness
```

## kit構成に関する補足

- 平面バイナリ (lines.bin / ptlines.bin / meta.json, q=16・q=32) は
  `python3 scripts/dump_q.py` で完全に再生可能な派生物のため kit には含めていない。
  検証用 sha256 (ローカル生成物):
  - q16: lines.bin `8d7d292bcdc0f3924e4de4f9e39c9e90d205ad39335fe67201e7c97c650b4ad8`,
    ptlines.bin `4f77524dbc3a88374f9e383adf40fd588be37fe3c41b6c5809b227cf105db24c`,
    meta.json `b63612696ce28dfd4a674f57a1ec9b1884e43ad5c01e60008a433430610221fe`
  - q32: lines.bin `b19f96e3a649fc1835ae634bb8bc9e12ad517da40d715d8d6658cfd173c67a84`,
    ptlines.bin `3883dd3f9b611176389fc8bdab155832632d6f0c33388ac76b0afd053b138aa5`,
    meta.json `268827696f631e00514f73201ec3f28a3af06a9b6a57148fa35edabcac5364e1`
