# 4行・q=6 m=8 の from-scratch 全部分集合走査: C(32,14)=471,435,600 中に極大安全配置はちょうど16件

作成: 2026-12-05。高速レーン。

同日出版の q=6 μレベル全数センサス（four-row-q6-mu-level-census-20261205）は
m=6, 7 で L4・カタログ・行分解に依拠しない from-scratch 全 σ-部分集合走査
（C(24,12)+C(28,13) = 40,146,316）による直接再現を含むが、**m=8
（C(32,14) ≈ 4.7×10^8）は未実施**だった（同実験 README の次回候補①）。
本実験は m=8 の from-scratch 全走査を実行し、μレベルセンサスの
**N(8,14)=16 件と set equality** を閉じた。

## 主張

4×8 格子の全 C(32,14) = 471,435,600 個の14点部分集合を、円・直線を
一切から再構築した幾何定義（有理外心キー・カタログ定数なし・L4 不使用・
行分解なし）で直接判定し:

- 安全な14点部分集合: 252,562,616 件
- そのうち極大安全: **16 件**
- 16 件は μレベルセンサスの公表全解リスト（census_m8_s14.jsonl）と
  **set equality**

## 手法

`scripts/brute_q6_m8.js` は公表 brute_q6.js（μレベル実験）を基礎に
2点のみ変更（いずれも m=6,7 で公表版と完全一致することを較正）:

1. 安全性・極大性の判定を ≥6 点円・≥6 点直線に限定
   （6 共円点は ≥6 点円を定め、空セルを円ブロックする円は 5石+空セルで
   ≥6 点、6 点を含む直線は 4×m では水平行のみ。m=8 では 35 円+4 行の
   マスク判定で済み、全約600円の走査が不要になる）。
2. 最小要素固定による分割（first=0..18・チャンク f は C(31−f,13) 個）。
   チャンク寸法は C(31−f,13) と機械照合し総和が C(32,14) と一致。

## 検証スタック（全 PASS）

1. **較正（公表 brute との一致）**: m=6 は 2,704,156/1,675,037/12・
   m=7 は 37,442,160/22,492,304/52 が公表 brute_q6.js と
   enumerated/safe/maximal_safe・行リスト完全一致。
2. **較正（公表センサスとの一致）**: m=6・m=7 の行リストが公表
   μレベル全解リスト（12 件・52 件）と set equality。
3. **m=8 全走査**: 19 チャンク（f=0..18）の enumerated 総和 471,435,600 =
   C(32,14)・各チャンク C(31−f,13) と一致・16 件の行リストが公表
   census_m8_s14.jsonl と set equality（チャンク間重複なし）。
4. **決定性**: m=12/m=10 のセンサスと同様、同一ホストで2走 byte-identical
   （チャンク出力は決定的な全走査のため再現は自明だが、リセット前後で
   同一数値を確認済み）。

## 範囲と限界

- m=8 のみ。m=9（C(36,16) ≈ 7×10^9）は本手法では実行不可能。
- 判定の ≥6 点円への限定は上記の根拠によるもので、公表 geom モード
  （全円 ≥3 点を用いる）より弱いように見えるが安全性・極大性の判定としては
  同値（m=6,7 で公表版と完全一致することで も裏付け）。
- 16 件の最小性（μ(4,8)=14 であること）は公表済みの Σ≤13 完全列挙の空結果
  （K1662）に依拠し、本実験は再検証しない。
- repo 慣例の check.py/build.py は未実行（repo clone なし）。

## 再現

```bash
node scripts/brute_q6_m8.js 6 12   # 公表 brute と一致（12 件）
node scripts/brute_q6_m8.js 7 13   # 公表 brute と一致（52 件）
for F in 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18; do
  node scripts/brute_q6_m8.js 8 14 $F
done
python3 - << 'EOF'   # チャンク寸法・総和・set equality の機械照合
import json
from math import comb
chunks = [json.load(open(f'out/brute_m8_s14_f{f}.json')) for f in range(19)]
assert sum(c['enumerated'] for c in chunks) == comb(32, 14)
assert all(c['enumerated'] == comb(31-c['first'], 13) for c in chunks)
assert sum(c['maximal_safe'] for c in chunks) == 16
EOF
```

## ファイル

- `scripts/brute_q6_m8.js` — 分割付き from-scratch 全走査（公表 brute_q6.js
  の ≥6 点限定版・ヘッダに根拠）
- `output/brute_m8_s14_f0..18.json` — 19 チャンクの全出力
- `output/brute_m6_s12.json`・`brute_m7_s13.json`（最適化版）・
  `brute_m6_s12_orig.json`・`brute_m7_s13_orig.json`（公表版の再走） — 較正
- `output/summary.json` — 主張の機械照合（総和・チャンク寸法・set equality・較正）
- `output/checksums.txt` — 本体出力の md5

## 11×11 との接続

なし（μレベル m=8 の L4 依拠の実効性を直接検証する独立系統が主価値）。
