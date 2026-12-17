# circle-65-d4-orbit-0635z — D4軌道圧縮（K2565）

K2564（m=65-on-65 grind groundwork）・K2556（m=66-on-66 grind）の
direction-pinned 閉包ワークロードに対する対称性構造の測定と検証。
11×11 空盤は UNKNOWN（不変）・verdicts 不消費・閉包主張なし（grind 本体は未着手）。

## 構造

原始ドメイン（全平面・原始ベクトル）は8要素正方群 D4 で閉じる。割当集合は
D4 閉・ノルム・床・予算・t構造・k は不変 → XR2 計数 e は軌道上一定。
閉包幾何も D4 同変で、cyclic==0 判定は軌道代表だけで再現可能
（公刊 run66on65 で closed/cyclic/complete が全163軌道で完全一定を確認）。

## 主数値

| 対象 | 割当 | 軌道 | e不変性 | 割当レベル節約 | 理想 totalE/8 |
|---|---|---|---|---|---|
| m=65-on-65 (K2564) | 565,278 | 71,571 | 不一致0 | 2.0000倍 (repE 2.109e15) | 527,356,984,764,754 ≈ 39.3日/1コア |
| m=66-on-66 (K2556) | 89,797 | 11,589 | 不一致0 | 1.725倍 (repE 8.469e13) | 18,261,686,809,165 |
| run66on65 (K2562・公刊実運転) | 1,009 | 163 | closed/cyclic/complete 全軌道で一定 | — | — |

whale: m=65-on-65 は233割当→46軌道（上位 k=2 extras=[] 1.03e15・size1・|H|=8）。
m=66-on-66 は15割当→6軌道（上位 k=2 extras=[] 4.70e13・size1）。

## ファイル

- `scripts/orbit65.js` — 公刊 grind65_precompute.js（K2564 kit・blob e697ced8）の
  スクラッチ拡張。`orbit65`（census join・e不変性機械検証）と `orbit66`
  （XR2インライン再計算・外部ファイル非依存）の2モード追加。両モード2回実行
  byte-identical（5271e8ba…/9751ca77…）。
  - `node orbit65.js orbit65 --census census65on65-full.jsonl --dump-whales 46`
    （census65on65-full.jsonl は K2564 kit 外の REGENERABLE 16MB 表）
  - `node orbit65.js orbit66 --dump-whales 6`
- `scripts/xr66on65_orbit_check.py` — 独立Python（コード非共有）。公刊
  run66on65.jsonl のみから軌道分割と closed/cyclic/complete 不変性を検証。
  `python3 xr66on65_orbit_check.py run66on65.jsonl --out result.json` → PASS。
- `output/orbit65-summary.json` / `orbit65-whales.jsonl`（46軌道）
- `output/orbit66-summary.json` / `orbit66-whales.jsonl`（6軌道）
- `output/run66on65-orbit-check.json`（独立検証結果・PASS）

## own-bug（出版前修正・開示）

初版 orbit65 の軌道キーに k を含めず、k=4/3/2 の別ブロックの同一形状割当を
マージして eMismatch=21,760 の偽陽性。k は D4 不変なのでキーに含めて修正
（→ 不一致 0・総和公刊値と厳密一致）。

## エピステミック状態

軌道分解と不変性検証は有限計算。totalE/8 は2段階圧縮（割当代表+部分集合
正準化）の理想極限の見積りで、正準列挙の実装は未着手。m=65-on-65 grind
本体は1割当も未処理・maxCircle(65)≤64 は open。11×11 空盤 UNKNOWN・
verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）。
