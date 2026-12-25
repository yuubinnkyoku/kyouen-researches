# emxen-dim25-heavy-2245z-20261225

- session: 2026-12-25 2245z fastlane
- status: laneA (fac + sweep621 + a78) 完了・ALL PASS。
  laneB (sweep1018)・laneC (sweep1215) 実行中 → 完了後に追記出版。
- lane: emxen（claim 2026-12-25 1725z emxen-dim25-heavy・2125z takeover の
  env reset で喪失した回復計画を 2245z takeover #2 として実行）
- 対応 K: K3319（新規・A78-LEM + 重い 3 ケース掃引）
- 依存: K3269 kit `emxen-a56-dim25-1650z-20261225`（全関数逐語移植・
  light case で回帰確認済み）

## 主張

1. **SWEEP-621 / SWEEP-1018 / SWEEP-1215**（computed・有限完全）:
   dim 25 の重い 3 ケース (6,21)（N=126・1731 候補）・
   (10,18)/(12,15)（N=180・255 候補ずつ）の全候補が W_C
   （E_m×E_n 積符号の重量分布）と不一致 → 3 ケースとも非 cyclic。
   **gcd>1 ∧ dim ≤ 25 ⟹ 非 cyclic の有限陈述が 61/61 で確定**
   （K3269 の 58/61 から完結）。THM-GCD-NONCYC（K3276・全称証明）の
   独立ルート（CYC-OBS・重量枚挙子・Aut-free）による計算確認。
2. **A78-LEM**（全称・初等・証明つき・A56-LEM の w=7,8 拡張）:
   - A_7 = #{互いに素な (3-集合, 4-集合): 3-和=4-和} / 35
   - A_8 = #{互いに素な 4-集合対: 4-和相等} / 35
   （零和 7-集合は C(7,3)=35 個の (3-部分集合, 補 4-集合) 対を持ち、
   零和 8-集合は C(8,4)/2=35 個の 4-集合分割を持つ。
   A_2=0 は不要・disjointness を明示的に課す・g=1 零イデアルでも成立）。
   検証: K3269 と同じ 673 符号バッテリー（N ≤ 36・dim ≤ 18・
   A_2>0 の 95 符号を含む）でハッシュ路 A_7/A_8 が全語列挙と完全一致
   （+A_5/A_6 回帰）。割り切れ assert（cnt % 35 == 0）自体が補題の機械検証。
3. **FAC-126/180**: x^126+1 = (x^63+1)^2（13 因子 × mult 2・K3267
   anchor 63 と照合）・x^180+1 = (x^45+1)^4（8 因子 × mult 4）を
   scratch から導出。候補数は指数列挙 × 母関数係数の二重路で
   1731/255/255（K3269 出版 JSON と完全一致）。
4. **PRUNE-YIELD 拡大**: (10,18)/(12,15) の全 255 候補ずつの
   first_diff_w 分布・(6,21) の a56 kill 統計（A_6 値分布込み）を記録。

## ファイル

- `scripts/emxen_dim25_heavy_verify.py`: 検証器（stdlib のみ・決定的・
  K3269 kit 関数の逐語移植 + a78_hash + checkpoint 付き stage 実装）
- `outputs/emxen_dim25_heavy_verify.json`: 全 stage の結果
- `outputs/emxen_dim25_heavy_verify.log`: 実行ログ
- `outputs/MANIFEST-sha256`: 出力ファイルの sha256

## 再現

```sh
python3 scripts/emxen_dim25_heavy_verify.py fac,sweep621,a78 outdir
python3 scripts/emxen_dim25_heavy_verify.py sweep1018 outdir
python3 scripts/emxen_dim25_heavy_verify.py sweep1215 outdir
python3 scripts/emxen_dim25_heavy_verify.py coverage outdir  # stage JSON 結合後
```

決定的（RNG 不使用・候補順は因子分解の決定的順）。2-core 環境で
laneA（fac+sweep621+a78）と laneB（sweep1018）を並列実行、laneA 完了後
laneC（sweep1215）を起動。stage ごとに `ckpt-*.jsonl` へ候補単位の
checkpoint を取り、env reset でプロセスが死んでも処理済み候補は
再計算しない（resume-safe）。

## エピステミック状態

- SWEEP は有限完全列挙（計算結果）であり全称定理ではない。
  全称版は THM-GCD-NONCYC（K3276）が既に別ルートで証明済み。
- A78-LEM は全称・初等証明（K3319 本文）。機械確認は独立実装による
  数値確認で証明の代替ではない。
- 11×11 空盤の勝敗 UNKNOWN は不変・verdicts 不消費。
