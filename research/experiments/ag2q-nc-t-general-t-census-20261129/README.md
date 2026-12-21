# K1434 kit: NC_t^hyp の一般t閉形式 + q=8 t=6..9 全数検証 (2026-11-29)

高速レーン (AG(2,q) 有限幾何 bookkeeping・11×11 verdict 不消費)。
宣言: `research/log/2026-11-29-ag2q-nc-t-general-t-census-K1434-declaration.md` (commit `39bbd379`, HEAD pin `b9e1543e`)。

## 主成果

1. **[CONDITIONAL 一般偶数q・6≤t≤q+1]** NC_t^hyp(q) = q³(q−1)²/2·C(q+1,t−1) + q³(q²−1)/2·C(q−1,t−1)。
   条件は K1433 §7 と同一 (正則性・conic一意・包含一意)。q≥16 は主張しない。
2. **[EXHAUSTIVE q=8]** NC_6..9^hyp(8) = 1,919,232 / 1,166,592 / 467,712 / 112,896。
   全tで global 多重度1・conic型と非交・conic型対照 1,279,488 / 499,968 / 116,928 / 12,544。
   nucleus 特定は K1433 正則性 census の独立再検証を兼ねる (候補ちょうど1・全32,704)。
3. **[EXHAUSTIVE q=4 対照]** t=6: counted 288 = 6×48・unique 48 = #AG6(4) (包含一意性の崩壊を全構造で再確認)。
   t=4,5: nucleus型はすべて conic に含まれる (既知 NC_t=0 の q=4 での現れ)。

## ファイル

- `PROOF.md` — 導出・開示 (宣言conic型t=8予測の算術誤り、lines_of idバグ含む)。
- `src/nc_t_census.py` — 全実装 (pure Python・GF構築から独立)。
- `out/nc_t_census.json` — 全結果。`out/stdout.txt` — PASS行。
- `fresh_run.sh` — 出版censusをraw CDN pinから取得して再実行 (約15秒)。
- `expected_sha256.txt`, `MANIFEST.json`。

## fresh run

```sh
./fresh_run.sh   # NC-T CENSUS ALL=PASS + sha256 突合
```

byte再現性: 2連続実行で byte-identical 確認済み。

## 11×11

直接の関係なし・bookkeepingのみ。標準11×11空盤・19 roots・二石root・第三手・S2・全closure class は全時点 UNKNOWN・verdict 不消費。

## Addendum (t=10 + q=16 正則分)

- `src/t10_check.py` + `out/t10_check.txt`: [EXHAUSTIVE q=8・t=q+2=10] NC_10^hyp(8)=12,544
  (完全アフィンhyperoval そのもの・多重度1)。一般式の適用範囲は 6≤t≤q+2。
- q=16 正則分の予測 NC_t^hyp,reg(16) = 522,240·C(15,t−1)+460,800·C(17,t−1) を
  PROOF.md §7 に table 化 (q=16 census lane の較正目標)。
