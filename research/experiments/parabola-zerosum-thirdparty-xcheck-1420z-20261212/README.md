# parabola-zerosum third-party xcheck 1420z — K2191 放物線 s(n) キットの独立検証

対象: `research/experiments/parabola-zerosum-20261212/`（commit 744e2d00・K2191 予想
s(n) = 4 + ⌊√(n−3)⌋ の n=15,19,20,21,22 Go 完全探索確定）の第三者検証。
検証環境には Go ツールチェインが無いため、**Python による完全独立実装**
（零和述語と円行列式 rank の二重実装・独立 DFS・鳩の巣原理による構造証明）で
全主張を再現した。出版実装との共有コードはゼロ（出版キットのファイルは
sha256 pin のみで参照し、再実装は出版コードを port していない）。

## 検証軸（P1〜P6・全 PASS）

- **P1 transport pins**: 出版 3 出力（go_search.json 13706179…・results.json
  783214d5…・extension.json 260c1961…）の sha256 が実験 README 記載値と一致。
- **P5 forbidden 再計算**: 零和4点組（禁止 quad）数を独立に全列挙し
  n=15,19,20,21,22 で 715/1467/1714/1988/2289（出版値と一致）。サンプルで
  Fraction 円行列式 rank<4 述語とも一致（禁止 quad は全て rank<4・
  非零和4点組サンプルは全て rank=4、200×5 サンプル）。
- **P2 証人検証**: 出版 witness 6 件（n15 k7・n15 k8・n19..n22 k8）が独立述語で
  safe（零和 quad 不在・行列式述語も一致）かつ saturated（全外部点が覆われる）。
- **P3 鳩の巣原理（構造証明・探索不要）**: 飽和 k 集合は各外部点 t を集合内
  triple（和 = −t）で覆う必要があり、triple は高々 1 点しか覆えないので
  C(k,3) ≥ 2n+1−k が必要。これにより k=6 は n=15,19,20,21,22 全てで・
  k=7 は n=21,22 で**探索なしで不可能**。逆に k=7@n15・k=8@n19..22 は
  計数上可能（証人が実在）。
- **P4 独立完全探索**: 独立 lexicographic DFS（安全性剪定＋スキップ点
  カバレッジ剪定）で n=15 k=7「存在」（nodes=233,820・出版証人と同一 witness
  [-15,-9,-3,0,3,10,11] を再発見）・n=19 k=7「不存在」（nodes=5,484,640）・
  n=20 k=7「不存在」（nodes=8,078,113）を再現。
  **3 探索とも Go 実装とノード数が完全一致**（同一剪定規則の node-for-node 再現）。
- **P6 予想式照合**: 出版 3 ソースから収集した s(n)（n=3..22 全 20 点）が
  4+⌊√(n−3)⌋ と全点一致。移行点しきい値 (s−4)²+3 = 4,7,12,19（次 28）も確認。

## 判定

- K2191 の n=3..22 での exact 値と n=15,19,20,21,22 の Go 確定は
  **第三者検証で全て再現**（P3 により k=6・k=7 の不可能性は構造証明で強化）。
- 予想式そのもの（全 n≥3）は conjectured のまま。n=23 以降は本検証では未確定。

## ファイル

- `scripts/indep_para_check.py` — 独立検証実装（P1〜P6・SKIP_P4=1 で高速軸のみ）
- `published/` — sha256 pin 済みの出版 3 出力（キット自己完結化のため同梱）
- `output/para-run-fast.txt` — SKIP_P4=1 実行トランスクリプト（P1/P2/P3/P5/P6・37 OK・0 FAIL）
- `output/para-run-full.txt` — 全軸実行トランスクリプト（P4 の 3 探索を含む・ALL PASS）
- `output/xcheck-tally.txt` — 全軸の集計
- `MANIFEST-sha256` — 全ファイルの sha256

## 再実行

```
python3 scripts/indep_para_check.py            # P4 探索を含む全軸
SKIP_P4=1 python3 scripts/indep_para_check.py  # 高速軸のみ（〜1 分）
```

実装は published/ を相対参照する（スクリプト先頭の PUB 定数）。
キット同梱版での SKIP_P4=1 再実行を確認済み（ALL PASS・exit 0）。

## 環境開示

- Go ツールチェイン不在（Go 実行の再現は不可・代わりに Python 独立 DFS で
  node-for-node 再現）。repo checkout なし（check.py/build.py 未実行・慣例開示）。
- Python 3.12 標準ライブラリのみ（Fraction・json・hashlib）。
- 標準 11×11 空盤の勝敗は本キットと無関係（UNKNOWN のまま）。
