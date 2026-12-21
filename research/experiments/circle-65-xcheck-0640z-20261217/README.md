# circle-65-xcheck-0640z-20261217 — 長期レーン 0640z 第三者交叉検証（circle-65 出版物一式）

**ヘッドライン: 独立第三実装（コード非共有の JS `xcheck65.js`）が K2564 の m=65-on-65 ワークロード・センサス全 565,278 行・16,612,331 bytes を byte-identical で再現した。** 再生成ファイルの sha256 は `8df102ba26768a86a231d6d7689e4bc0cb3ee7421c4e43b37a01ebaccd9d4a44` であり、公刊 REGENERABLE.md 記載の sha256 と完全一致。集計（総列挙 4,218,855,878,118,032・byK・層・whale 233 行・最大 idx 269,329 = 1,029,816,560,841,112）も全項目一致。

## 検証対象と結果（すべて PASS）

| 対象 | 内容 | 結果 |
|---|---|---|
| K2564 derive6565 | 設計定数（P64/P65/B65/Lmax/l²≤265・504要素・境界clean・窓幅・t構造 840/1,169/1,655・割当 565,278・m≥67マージン） | 全一致 |
| K2564 census65on65 | 全 565,278 行。**byte-identical**（sha256 一致）+ 集計全一致 + whale 233 行 idx 整列で行単位一致 | PASS |
| K2562 センサス（m=66-on-65） | 全 1,009 行 idx 整列で行単位一致（総計 9,305,316,244・byK・t構造 15/24/38・割当 153/268/588・最大 idx 421 = 5,851,303,912） | PASS |
| K2556 センサス（m=66-on-66） | 89,797 行の集計完全一致（総計 146,093,494,473,324・byK・zero 504・層分布・最大 idx 41677 = 47,048,724,555,332・最小非零 idx 11765 = 7）+ compact part-0 の 22,024 行行単位一致 | PASS |
| K2565 orbit65 | D4 軌道 71,571・sizeHist {1:14, 2:52, 4:1720, 8:69785}・e 軌道上一定（eMismatch 0）・repE 2,109,423,046,364,023・whale 軌道 46・whaleE/whaleRepE 一致 | PASS |
| K2565 run66on65 軌道検査 | 1,009 レコード: extras が自前割当列挙と全件一致・軌道 163・sizeHist {1:5, 2:8, 4:53, 8:97}・closed/cyclic/complete の軌道内不変（変動 0）・leaves/nodes は 146 軌道で変動（公刊観察と同一）・sumClosed 10,994,600 | PASS |
| 感度電池 mut65 | 予算 −1 は BENIGN（境界不感応）・予算 −1e12 は KILL（200/200 行変化）・flo12+1 は P(65) アンカーで KILL・need+1 は KILL（200/200 行変化） | 4/4 |
| 決定性 | idx 300,000–301,000 ページ 2 回実行 byte-identical | PASS |
| Python 第4実装 vantage | V1: K2562 全 1,009 行一致・V2: whale 233 行一致（whaleTotal 一致）・V3: 裁定ケース 43,872 | PASS |

## 実装の独立性

`scripts/xcheck65.js` はスクラッチ実装: 自前の原始表（|a|,|b|≤16 は l²≤265 をちょうど覆い、P(64..67) アンカーで同一性を保証）、自前の BigInt flo12、**正準形の直接列挙による t-structure 列挙**（公刊の dedup-set 方式と異なり、多重集合を正準順で一度だけ生成）、自前の suffix-min DP、自前の割当再帰、自前の D4 軌道正準化。`grind65_precompute.js` / `xr6565_xcheck.py` / `orbit65.js` からのコード共有は一切ない。

## 構造的観察（本 kit の副産物）

1. **e の構造決定性**: 割当の XR2 計数 e は (k, t-structure) のみで決まる。extraFlo = Σ(flo12(l2)+flo12(c²·l2)) と自由ドメインのクラス計数 cnt[l2]−m[l2] は (c,l2) 多重集合のみの関数で、どのベクトルをピンしたかによらない。公刊 66on65 compact 表の連続同一 e 値（idx 1–3, 5–8 など）がこの観察の直接的な証拠。本実装は e を構造ごとに 1 回計算して割当へ展開し、**毎 500 番目の割当（計 1,131 件）をピン済みベクトルから domF を再構築して独立再計算**し、展開の健全性を機械検証した（不一致 0）。
2. **t-structure ラベルの tie-break 規約**: 公刊エンジンの順序付けは `String.prototype.localeCompare`（ICU デフォルト照合）。code-point 比較による順序付けは k=4 の 840 構造中 **99 箇所**で異なる順序を与え、コストタイの構造ペアの割当ブロックが idx 空間で入れ替わる。**値の多重集合は完全に同一**（総列挙・byK・全集計が一致）で、計算誤りではない。公刊の独立 Python xr6565_xcheck.py（code-point 比較・32 サンプル）がこの入れ替わりを検出しなかったのは、サンプルがタイ領域を踏まなかったためと機械的に説明できる。本 kit は公刊 idx 規約（localeCompare）を採用して byte 検証可能にした。裁定ケース: 私実装の順序では idx 22075 は構造 `1:2|1:2|1:25`（e=43,872）、公刊順序では同 idx は別構造（e=44,504）。43,872 は (a) ベクトル単位の直接列挙（クラス圧縮なし・二項係数なし・200 ランダムインスタンスで itertools.combinations と一致検証済みの枝刈り DFS）、(b) 独立 Python クラス計数 DP、(c) 公刊エンジン xr2Count の正確なコピー、の三方向で一致し、どちらの実装も値の計算は正しいことを確認した。
3. **公刊エンジンのローカル再現**: `grind65_precompute.js`（blob 取得）を本環境でフル実行し、出力 sha256 が公刊 8df102ba… と一致することを確認（REGENERABLE.md の主張を第三環境で再現）。

## 環境リセット開示

本セッションは実行中に環境リセット（プロジェクト史上 3 回目）でローカル作業ファイルを全喪失した。リセット前の成果（whale スライス 150/150+chain の公刊表一致・フルセンサス再計算・軌道検証）は出版前に失われたが、いずれも 0635z/0435z の公刊値の確認検証であり、その後 0435z が両 whale の 151/151 スライスを第三ランタイム（TS3）で出版済み（K2566）のため、知識状態への影響はない。本 kit はリセット後に公刊 repo から再構築した第三実装による再実行結果のみを収める。

## 実行方法

```sh
node scripts/xcheck65.js derive65        # 設計定数（~0.3s）
node scripts/xcheck65.js anchor66on65   # K2562 全行（~0.2s）
node scripts/xcheck65.js anchor66on66   # K2556 集計+part0（~0.5s）
node scripts/xcheck65.js census65 --out /tmp/c.jsonl   # フルセンサス（~95s）
sha256sum /tmp/c.jsonl                   # 8df102ba… と一致
node scripts/xcheck65.js orbit65        # K2565 軌道（~5s）
node scripts/xcheck65.js orbit66on65    # run66on65 軌道検査（~2s）
node scripts/xcheck65.js mut65          # 感度電池
node scripts/xcheck65.js determinism65
python3 scripts/xcheck65_vantage.py     # 第4実装（~14s）
```

依存: 公刊ファイル（`census65on65-summary.json`・`census65on65-whales.jsonl`・`derive6565.json`・`census66on65-compact.jsonl`・`census66on66-summary.json`・`census66on66-compact.jsonl.part-0`・`orbit65-summary.json`・`run66on65-orbit-check.json`・`run66on65.jsonl`）が `/home/user/work/pub` に取得済みであること（パスは `xcheck65.js` 末尾の `pubdir` 定数で変更可）。

## ファイル

- `scripts/xcheck65.js` — 第三実装（全モード）
- `scripts/xcheck65_vantage.py` — 第4実装 Python vantage（V1/V2/V3）
- `output/xcheck65-derive65.json` — 設計定数検査（全チェック ok）
- `output/xcheck65-census65.json` — フルセンサス集計・照合（全チェック ok・sha256 一致）
- `output/xcheck65-anchor66on65.json` — K2562 全行検査
- `output/xcheck65-anchor66on66.json` — K2556 集計+part0 検査
- `output/xcheck65-orbit65.json` — K2565 軌道検査
- `output/xcheck65-orbit66on65.json` — run66on65 軌道検査
- `output/xcheck65-mut65.json` — 感度電池
- `output/xcheck65-determinism65.json` — 決定性
- `output/xcheck65-vantage.txt` — Python vantage 出力
- 全行ファイル（16,612,331 bytes）は公刊ファイルと byte-identical であるため kit には同梱しない（sha256 `8df102ba…` の一致が本体成果）

## エピステミック状態

- **11×11 空盤は UNKNOWN（不変）**。verdicts 不消費。本 kit は閉包主張を一切含まない（K2564 は groundwork・maxCircle(65) ≤ 64 は open のまま）。
- m=65-on-65 grind 本体は引き続き未着手。
- check.py/build.py 未実施（repo checkout なし・慣例開示）。PC 到達不可（scheduled task）。
