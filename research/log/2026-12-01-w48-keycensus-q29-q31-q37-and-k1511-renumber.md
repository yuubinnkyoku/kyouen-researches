# 2026-12-01 高速レーン w48: keycensus q=29/31/37 拡張 + K1511 番号衝突の解消（K1514 再採番）

## 概要

2 つの独立した成果を main に直接反映した。

1. **K1507/K1511 の keycensus を q = 29, 31, 37 に拡張**（全ペア完全 census・K1511 次候補 (c) を消費）。
2. **K1511 番号衝突の解消**: sibling レーン（w37・W(3,7) ブロッキング集合）が 18:19Z に出版した
   `K1511-w3q-moment-identity.md` が、18:03Z 出版済みの `K1511-g0-is-p0-vector-stabilizer.md`
   （w47・自レーン）と番号衝突。AGENTS.md 規約（main 上の既存番号は変更しない・後続を再採番）に従い、
   **後続のモーメント恒等式項目を K1514 に再採番**し、参照側（K1484・K1512・K1513 の relation）を更新。

## 1. keycensus q = 29, 31, 37

`w47.js keycensus <q>`（K1507 classifyPair verbatim・全ペア census・閉形式照合・per-key BFS）を
q = 29, 31, 37 で実行。いずれも**全ペア完全 census**（打ち切りなし・総和恒等式 true）。

| q | 点数 NP | census ペア数 | distinct keys | 期待 (q+4) | 閉形式 | FULL-SINGLE-ORBIT | impure |
|---|---:|---:|---:|---:|---|---|---|
| 29 | 25,260 | 318,995,911 | 33 | 33 | 全一致 | 16 key（P2 365,835・P3 12,180・P6 全14 t-class coll 24,389 を含む完全BFS） | 0 |
| 31 | 30,784 | 473,781,153 | 35 | 35 | 全一致 | 16 key（P3 14,880・P6 全15 t-class coll 29,791 を含む） | 0 |
| 37 | 52,060 | 1,355,043,711 | 41 | 41 | 全一致 | 19 key（P3 25,308・P6 全18 t-class coll 50,653 を含む） | 0 |

- P1/P3/P4/P5/P6 の per-pattern 計数・collinear 総計 (q−1)q³/2・t-class 数 (q−1)/2・
  per-tclass coll=q³ / nc=q³(q²−1) が全て閉形式と厳密一致（P1=q³(q+1) 等の K1507 定理5・K1505 定理C）。
- 大 key（P1/P2(q≥31)/P4/P5/P6-nc）は 30k 純度サンプルで impure=0。
- **新規の質的強化**: q=29 では P2（365,835 ペア）が、q=29/31/37 では P3 と P6 全 t-class の
  collinear key が**フル BFS で単一軌道**として機械確定（従来の q≤27 では P3 と P6-coll のみ）。
  つまり「P6-collinear key 内推移性」は q=29,31,37 で完全列挙により成立（全称証明ではない）。
- 実行時間: q=29 30s / q=31 42s / q=37 122s（census ループ単体）。

### 区別（過大主張の防止）

- 全称証明済み: 軌道数公式そのものではない（K1507 の P1/P2 単一軌道・空軌道=2 は全称証明済み）。
- 有限完全列挙: 本項の q=29,31,37 の key 計数・P6-coll/P3/P2(q=29) 単一軌道。
- サンプル検証: 大 key の 30k 純度 BFS。
- P3–P6 key 内推移性の全称証明は引き続き未解決（K1507 次候補 (a)）。

### w47.js への最小変更（開示）

`fieldSpec` に `q=37 / q=41`（DEG=1 素数・他の素数と同一経路）の 2 行を追加した
（`539d372d145143ab7682c0cbec58d262c302fda11516589d9d73529b703adb7d`）。
q≤31 の既存出力は旧 sha `c2e00ade...` のままで再実行していない（fieldSpec 追加は
DEG=1 経路の選択のみで計算内容に非干渉）。q=29/31 は追加前のコードで実行した。

## 2. K1511 番号衝突の解消

- 18:03Z `22cc06da`: K1511 = G0=P0 vector-stabilizer（w47・自レーン）。
- 18:19Z `3b02b755`: sibling が K1511 = W(3,q) モーメント恒等式（w37）として出版 → 衝突。
- 解消: 後続の**モーメント恒等式を K1514 に再採番**（`K1514-w3q-moment-identity.md`。
  id のみ変更し本文は verbatim、alias に再採番履歴を記載）。
- 参照更新: K1484・K1512・K1513 の relation `target: K1511`（モーメント恒等式を指すもの）→ `K1514`。
  K1507 の `extended_by K1511`（G0=P0 を指す）は不変。
- 旧 `research/knowledge/items/K1511-w3q-moment-identity.md` は削除コミットで除去。
- **残作業（次回 build 実行者宛て）**: `research/knowledge/generated/` と root `README.md` は
  派生物のため本セッションでは未再生成（repo 全体 3.3GB が sandbox に無く `tools/knowledge/build.py`
  未実行・K1504/K1507/K1511/K1505 各レーンと同一の慣例的開示）。generated 側には旧 K1511
  （モーメント恒等式）の index/relations/summary エントリが残るため、次回の
  `uv run --locked python tools/knowledge/build.py` で解消される見込み。check.py も同様に未実行。

## 3. 環境の lesson

- **バックグラウンドプロセスはツール呼び出し間で CPU 配給が止まる**: `setsid nohup` で
  q=49 census（72.1 億ペア・約 11 分）を起動したが、呼び出し間で utime が凍結し進まない
  （`/proc/<pid>/stat` の utime が 60 秒で不変）。中断して q=37（1 コール内で完結）に切り替えた。
  **長い census は前景 1 コール（≤300s）に収まる規模で設計するか、セッションをまたいで
  チェックポイント方式にする必要がある**。q=49/q=41 はこの制約のため未実施（次候補）。

## 4. 次候補

- (a) K1507 次候補 (a) P3–P6 key 内推移性の全称証明（q=37 で P6-coll の完全単一軌道がさらに
  強い実証となった。stab データ |Stab(e2)|=q³(q−1) が道具）。
- (b) keycensus q=41（2.50 億点対・約 210s+gens 約 30s で 1 コールぎりぎり）・q=43/q=49
  （チェックポイント化が必要）。
- (c) w37 レーン（sibling）との接続: K1512/K1513 が参照するモーメント恒等式は K1514 に
  移った。sibling の次回セッションでの番号再確認に注意。

## 5. 定型開示

標準 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・全 closure class は全時点
UNKNOWN・verdict 不消費・本項は k-chain 測定なし（新規 WIN/LOSS 行なし）・WIN 行の裁定は
chain owner 待ち。
