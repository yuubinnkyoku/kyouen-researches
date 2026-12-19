# second-value-2130z: D の第 2 値の法則 (fast lane s11, 2026-12-19 21:30Z)

K2680 の [OBSERVED]「第 2 値 = min{minV, F4 族 box}」を 581 spot で
全数検証し、F4 族 box の閉形式 (両 eps 分岐) を手証明、ep > 0 の
閾値則 (e/φ > τ_s) を確定した。詳細は proof.md。

## 結果

- **[COMPUTED] 定理 A**: 581 spot すべてで second(D) = min{minV, F4box}。
  達成集合: F4 のとき 4 個 (σ/ν 4 変形)、minV のとき 8 個。
- **[PROVED] 定理 B**: F4box = M·2sin2φ·g̃(2φ−e) (ep>0)、
  M·2sin(3φ+e)·g̃(φ) (ep<0)。581/581 formulaMatch <= 1e-12。
- **[PROVED] 命題 C**: ep<0 ⟹ F4box > minV 厳密。
- **[COMPUTED] 定理 D**: ep>0 で F4box < minV ⟺ e/φ > τ_s
  (h(φ) = sin2φ·g̃(2φ−e) − sin(2φ+e) の分岐上唯一根)。
  s=6,8 根なし。τ_s·s ↑ 2π (s=200 で 6.1401)。
- K2680 の F4 族記述は (u,v) 値表記で正しい (idxOf 表記の
  3+2 形と同族、σν 像)。

## ファイル

| ファイル | 内容 |
|---|---|
| proof.md | 結果・表記・閉形式導出・命題C・閾値則・機械検証・残課題 |
| scripts/model.js | K2680/K2681 と同一の model_points 生成 (verbatim, sha256 0819e2...) |
| scripts/second_value.js | 3 モード実行スクリプト (BigInt 厳密) |
| outputs/census.json | 581 spot 全数検証 (D, DT, minV, F4box, second, 達成集合) |
| outputs/crosscheck.json | 閾値則との整合 581/581 |
| outputs/threshold.json | τ_s (s=6..200 偶数) と単調性 |
| MANIFEST-sha256.txt | この表のファイル以外の sha256 |

## 再現

```
node scripts/second_value.js census     # outputs/census.json (約 6 分)
node scripts/second_value.js crosscheck # outputs/crosscheck.json
node scripts/second_value.js threshold   # outputs/threshold.json
```

- Node.js 18+ (BigInt)。依存なし。
- 決定性: 各モード 2 回実行でバイト一致確認済み [OBSERVED]。
- census の探索窓: box < 2·minV、5 点集合の全列挙 (n = 4k+2、
  K2681 kit と同一の枝刈り)。

## 判定ラベル

[PROVED] 手証明 (定理 B・命題 C)、[COMPUTED] 有限全数検証
(定理 A・D、581 spot)、[OBSERVED] 数値記録。check.py / build.py
は未実施 (repo checkout なし、慣例開示)。
