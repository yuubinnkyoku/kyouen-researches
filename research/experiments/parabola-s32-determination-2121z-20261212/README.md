# s(32) = 9 完全確定（2121z 高速レーン・2026-12-12）

放物線零和盤（整数窓 [−n,n]、零和4点 = 共円4点）の n=32 における
最小飽和（極大）安全サイズ **s(32) = 9** を完全確定した。
K2219 エラータで残された s(32) ∈ {9, 10} を閉じる。

## 1. 結果

**s(32) = 9**（厳密）。

- **下界 s(32) ≥ 9**: 鳩の巣必要条件 m − k ≤ C(k,3)（K2200 §2・証明付き）。
  m = 65 で k=8 は 65 − 8 = 57 > C(8,3) = 56 により先験的不可能。
- **上界 s(32) ≤ 9**: 9点飽和安全集合の構的証人
  **t = {−20, −10, −7, −4, −3, −1, 1, 19, 32}**
  （idx [12, 22, 25, 28, 29, 31, 33, 51, 64]）。

K2219 の10点証人 t={−32,−31,−25,−16,0,8,18,20,22,+32}（s(32) ≤ 10）は
上界として本結果に置き換えられる（10点証人自体は有効なまま）。

## 2. 証人の検証（エンジンに依存しない二系統）

存在主張は検索エンジンの健全性に依存せず、証人の直接検証で成立する。

**系統1: 出版検証器 verify_new_witnesses.py**（1550zキット pin
850489a1…・geom.py e73cba0f…・fetch後 sha256 byte-exact）:

```
n=32 k=9 nodes=1022676845 witness t=[-20, -10, -7, -4, -3, -1, 1, 19, 32]:
SAFE (both predicates) + SATURATED -> maximal, size 9
VERIFIED 1 witnesses
```

零和述語・一般化円行列式（Laplace）の両述語で全 C(9,4)=126 の4点組が
禁止されず、全56外点がブロック済み（output/verify_n32_output.txt）。

**系統2: self-contained 検証 scripts/independent_check_n32.py**
（本キット同梱・盤面とwitnessだけから再計算・検証器とコード無共有）:

```
[1a] quads fully inside S: 0 (expect 0)
[1b] 4-subsets of S summing to 0: 0/126 (expect 0)
[1c] opposite-sum disjoint pair conflicts: 0 (expect 0)
[2a] outside points: 56, unblocked: 0 (expect 0)
[2b] distinct triple sums: 66/84, needed values: 56, missing: 0 (expect 0)
VERDICT: PASS
```

安全3定式化（インスタンスquad表・零和4点組・逆符号和交錯ペア）・
飽和2定式化（外点ブロック・必要値の三重和被覆 56/56）すべて PASS。
84三重組は66値の和に圧縮され、必要な56値ちょうどを過不足なく被覆する
（output/independent_python_check.txt）。

## 3. 発見手段: satcheck2.mjs（independent_satcheck.mjs の Number 3語忠実移植）

K2219 により satsearch.mjs（lo/hi 2語）は n≥32 で使用禁止。本命エンジンは
1350zキットの independent_satcheck.mjs（BigInt 単語マスク・逆レックス順DFS・
m=65健全）。BigInt 演算がボトルネック（~545K nodes/s）のため、
同一の木（同一順序・同一枝刈り・同一ノード計数・同一次証人停止）を
Number 3語マスク（各≤26ビット・語長暗黙仮定なし: m≤78 で健全）で
忠実移植した **scripts/satcheck2.mjs**（~740K nodes/s）で実行した。

追加機能: チェックポイント（explicit stack 化・240秒デッドラインごとに
stack/nodes/found/exceeded を JSON 保存・再開で正確に続きから実行）。
ノード上限到達時もチェックポイントを保存（再開で上限を上げて継続可能）。

### 較正（すべて node-exact・witness-exact）

| インスタンス | satcheck2 | original (BigInt) | 出版値 |
|---|---|---|---|
| n=23 k=8 | 18,317,241 found・witness_idx一致 | 18,317,241 found・同 | 18,317,241 |
| n=24 k=8 | 23,268,070 found・witness_idx一致 | 23,268,070 found・同 | 23,268,070 |
| n=25 k=9 | 13,953,590 found・witness_idx一致 | 13,953,590 found・同 | 13,953,590 |
| n=25 k=8 | 155,782,435 found=false exhausted=true | — | 155,782,435（独立実装較正値） |
| n=25 k=8（2分割チャンク+チェックポイント再開） | 155,782,435・単発と完全一致 | — | — |

### 本番実行（n=32 k=9・limit 1e12・7チャンク・計~28分）

output/run_chunks.jsonl 参照。累計 1,022,676,845 nodes で証人に到達
（first-witness-stop・ノード上限未到達）。6チャンク目まで（984,950,002n）
は最上位分岐「t=+32 を含む」の内部で未発見だったが、第7チャンク
（コンテナリセット後、知識トピック内チェックポイントから再開）で発見。
コンテナリセット（2回・infraエラー1回）を挟んだがチェックポイント機構で
進捗は一切喪失しなかった。インスタンスは gen_instances.py（pin
ae072f6b…）で生成（m=65点・7,116 quads・solver/instance_n32.json・
sha256 0104e952…）。

参考: n=31 k=9 の木は 440,682,651n（1550zキット）で、n=32 は約2.3倍。

### 事前ヒューリスティック（参考・結果に影響しない）

出版 k=9 証人7件（n=25..31）シードの d≤3 局所探索（16,690,968候補・
safe 3,407,893・飽和0）では証人は見つからず、新証人は全出版証人から
Hamming距離≥4 離れている（s(32)=9 の決定に完全探索が本質的だったこと
を示す）。

## 4. エピステミック状態

- s(32) = 9: **確定**。下界は証明済み補題（鳩の巣）、上界は構的証人の
  2系統独立検証。いずれも探索エンジンの健全性に依存しない。
- エンジン較正（5インスタンス node-exact）は再現性のための記録であり、
  主張の根拠ではない。
- s(n) 列の現況: s(23)=s(24)=8、s(25)..s(32)=9。k=9 計数可能域は n≤46
  （m−k ≤ C(k,3) より n=47 で k=9 は 85 > 84 で先験的不可能）。
  次の未確定は s(33) ∈ {9, 10}（鳩の巣で s≥9・k=8 は 59 > 56 で不可能）。
  n=33 k=9 の木は n=32 の~1.3-2.3倍と見込まれる（観測比から）。

## 5. ファイル

- `scripts/satcheck2.mjs` — 検索エンジン（Number 3語・チェックポイント付き）
- `scripts/gen_instances.py` — インスタンス生成（1550zキットと pin一致 ae072f6b…）
- `scripts/independent_check_n32.py` — self-contained 検証（系統2）
- `solver/instance_n32.json` — n=32 盤面インスタンス（m=65・7,116 quads）
- `output/witness_n32_k9.jsonl` — 発見行（verify_new_witnesses.py 入力形式）
- `output/verify_n32_output.txt` — 出版検証器の出力（系統1）
- `output/independent_python_check.txt` — self-contained 検証の出力（系統2）
- `output/run_chunks.jsonl` — チャンク実行ログ
- `MANIFEST-sha256` — 全ファイルの sha256
