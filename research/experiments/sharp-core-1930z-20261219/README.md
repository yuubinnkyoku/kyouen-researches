# sharp-core-1930z-20261219 — 定理 SHARP-core (family spot で D = D(T)・等号 4 集合) の証明キット

fast lane s11, 2026-12-19 1930z セッション。
claim: research/claims/2026-12-19-1930z-sharp-core-claim.md (CLOSED)。
K item: research/knowledge/items/K2680-sharp-core.md。

## 内容

- **proof.md**: 手証明全文 (定理 SHARP-core・系 SHARP・補題群・機械不等式の
  帰着・ケース木 C0/C1/C2/C5a/C5b・等号分類)。ラベル分離
  [PROVED]/[COMPUTED]/[OBSERVED]。
- **scripts/model.js**: K2678 kit (winner-is-tt-1845z) wtt_verify.js から
  verbatim (rung_coords・model_points・WD_core・WD_full_subsets・mags・box5)。
- **scripts/sharp_core.js**: 探索・検証 (family/rational/enum/nearmin/sweep-repro)。
- **scripts/sharp_core_lemmas.js**: 定理補題検証器 (trig/lemmas/top)。
- **outputs/**: 下表の 14 ファイル。すべて決定的・2 回実行バイト一致
  (MANIFEST-sha256.txt)。

## モード表

| コマンド | outputs | 検証内容 |
|---|---|---|
| `node sharp_core_lemmas.js trig` | trig.json | §6 の 4 不等式 (T2/Tj2/T5a/Δ<1) を φ_max = 22/245 で厳密有理数チェック |
| `node sharp_core_lemmas.js lemmas 130` | lemmas-t130.json | 整数 t ≤ 130 の family spot (s 偶数 ≥ 18) 60 個: スペクトル・L1・e ≤ φ/2・family 構造・D = D(T)・等号分類 (ちょうど 4 集合) |
| `node sharp_core_lemmas.js top 18` (28, 46) | top-t{18,28,46}.json | 等号 4 集合の (rung, 型) 構造ダンプ (T± と σ, ν 像) |
| `node sharp_core.js family 120 130` | family-t120.json | 整数 t ≤ 120 の s 偶数 spot 60 個 (s ≥ 18 は 55 + 域外 5): D = D(T) |
| `node sharp_core.js rational 6 60 60` | rational-B6-A60.json | 有理 t (B ≤ 6, A ≤ 60) 94 spot: D = D(T) |
| `node sharp_core.js enum 13 1 11` / `enum 18 1 15` | enum-t{13,18}.json | WD_core vs 独立全 C(n,5) 列挙の一致 + D = D(T) |
| `node sharp_core.js nearmin 18 1 15 1.0` (28 1 23, thr 1.02) | nearmin-*.json | box < minV は 4 集合のみ (T 符号変形)。< 1.02·minV は 12 (K2679 nearmiss 再現) |
| `node sharp_core.js sweep-repro` | sweep-repro.json | K2679 sweep 39/39 再現 |

## 再現

```sh
node scripts/sharp_core_lemmas.js trig
node scripts/sharp_core_lemmas.js lemmas 130
node scripts/sharp_core_lemmas.js top 18
node scripts/sharp_core.js family 120 130
node scripts/sharp_core.js rational 6 60 60
node scripts/sharp_core.js enum 13 1 11
node scripts/sharp_core.js enum 18 1 15
node scripts/sharp_core.js nearmin 18 1 15 1.0
node scripts/sharp_core.js nearmin 28 1 23 1.02
node scripts/sharp_core.js sweep-repro
```

すべて厳密 BigInt (float は s/e/φ の定義値計算とスペクトル照合のみ)。
決定性: 各モード 2 回実行でバイト一致を確認済み。

## 結果の要約

- 定理 SHARP-core [PROVED]: 有理 family spot (s 偶数 ≥ 18 ⟺ φ ≤ π/35) で
  D = D(T) = M·2 sin2φ(cos e + sin e)、等号集合は TOP3 構成
  T−, T+ = σT−, νT−, νT+ の 4 個のみ。
- 系 SHARP [PROVED]: inf minV/D = 1 (K2679 予想 SHARP を閉じる)。
- 観察 [OBSERVED]: 第 2 値 = min{minV, g[p1] − f[s/2−2]} (F4 族)。

詳細は proof.md。依存: K2678 (V-EXCL・TOP3・SPEC・モデル定義)、
K2679 (β 座標・FAM・LAW・DENSITY)、K2649 (φ/π 無理性)。
