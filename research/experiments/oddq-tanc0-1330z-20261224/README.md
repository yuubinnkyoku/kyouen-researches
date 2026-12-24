# oddq-tanc0-1330z-20261224 — TAN-C0（tangent C=0 半ビットの証明、K3185）

1330z fastlane セッション（2026-12-24）。K3181 UNIF-HALFBIT の最後の
verified-only ケースだった tangent C=0 半ビットを、厳密等式
y₀ = Nu/g_{c₀} = A/γ_{c₀}（± なし）経由で代数証明により closed に
する（1100z ノート §8 残課題 3 の解決、K3185）。

## 主張と status

- **TAN-C0（proved）**: C=0 の asym rep 行で (i) 接線類は c₀ = cls(Nu)、
  接線点は u0、F_{c₀} = γ_{c₀}b²、(ii) 厳密等式 y₀ = A/γ_{c₀}、
  (iii) δ_{a,c₀} = χ(y₀) = χ(−1)·χ(det(Y₂,g_{c₀}))。
  証明は 1 行（notes §1、有限計算に依存しない）。
- **モデル橋（本ケースは proved）**: 接線点 p = a·u0、z_stored(p) = a²y₀、
  χ(a²) = 1。他の proved ケースが共有する μ² 不変性の実証的前提が
  本ケースでは不要。
- **K3182 交叉（verified）**: y₀²γ_{c₀}² = A² = A²+BC（ZPCI-UNIF の
  tangent case 1 が C=0 行の接線類で値レベル成立、T6）。

効果: UNIF-HALFBIT の全 4 ケースが proved に（K3181 status 更新）。
ANCHOR-SWAP は未証明のまま。

## 内容物

- `scripts/verify_tan_c0.py` — T0〜T6 検証器（q=5..29、全 C=0 asym rep 行）。
- `outputs/verify_tan_c0.json` — 全検証結果（ALL PASS・失敗 0・exact 13/13）。
- `notes/notes-1330z.md` — 証明ノート（規約・定理・1 行証明・モデル橋・検証表・残課題）。

## 再現

```sh
# 依存スクリプトを既存キットから byte-exact コピー（MANIFEST-dependencies.txt）
python3 scripts/verify_tan_c0.py     # ~70s (1 core)、ALL PASS で終了
```

## 経緈の注記

1130z セッションの「C3 q=61 rows 不一致」は二重起動アーティファクト
（v1 の tuple/list 正規化バグ + 同一ログへの並走書き込み）と確定した。
~12:10Z のサンドボックスリセットで Lite3/fast3 スタックが未出版のまま
喪失したため、1330z セッションが同一仕様で再構築した
（check_q71prep.py C1〜C3、q=71/73 抽出キットは別キットで出版）。
