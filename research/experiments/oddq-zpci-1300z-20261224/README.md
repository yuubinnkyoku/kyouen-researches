# oddq-zpci-1300z-20261224 — ZPCI-UNIF（secant/tangent ラベル積の統一閉形式）

1300z fastlane セッション（2026-12-24）。類 c の secant/tangent ラベル積
∏z̃ が κ²（κ = (C_c, B_c, A_c) の最初の非零要素）を介して
デッキの A²+BC で書けるという統一恒等式と、その除法なし終結式証明。

## 主張と status

- **ZPCI-UNIF（proved）**: ∏z̃·κ² = A²+BC（全行タイプ・全類・全奇素数 q）。
  証明は除法なし二元二次形式終結式 Res(F_c,H) = D′²(A²+BC)（§2）。
  secant case 1 は K3176 VIETA と同値、tangent case 1 は K3181
  UNIF-HALFBIT（y₀ = ∓s/α）と同値。**新規**: 統一証明自体、
  case 3（B=0 行の v2 接線、κ = A_c）、twin 行スコープ。
- **a² 同一視（computed/verified）**: z_stored = a²·z̃（870/870 点、q=5..29）。
  K3176「μ²-rescale」注意の exact 版。
- **ALT1/ALT2（refuted）**: τ 同一視した接線ゼロ E の交代性は
  17 素数で ~50% 失敗、否定確定（再探索防止の記録）。

## 内容物

- `scripts/zpci_verify3.py` — 主検証器（q=5..29、全 asym+twin rep 行）。
- `scripts/alt_probe.py` — ALT1/ALT2 否定プローブ（17 素数の抽出データ）。
- `outputs/zpci_verify3.json` — 全検証結果（ALL PASS）。
- `outputs/alt_probe.json` — ALT 失敗数・和/積分布。
- `notes/notes-1300z.md` — 証明ノート（規約・定理・統一証明・検証・残課題）。

## 再現

```sh
# 依存スクリプトを既存キットから byte-exact コピー（MANIFEST-dependencies.txt）
python3 scripts/zpci_verify3.py     # ~70s (1 core)、ALL PASS で終了
python3 scripts/alt_probe.py        # outputs/ の抽出データが必要
```

## K3176/K3181 との関係

K3176（SEC-CHAR）は χ レベルの half-bit δ を錨行列式で閉形式化し、
その副産物として VIETA（secant 積）を証明済み。K3181（ANCHOR-TRANSFER）は
tangent C≠0 を y₀ = ∓s/α で proved にした。本キットは z̃ 積レベルの
統一命題を1本の終結式恒等式で証明し、場合分け（secant/tangent ×
非退化/退化 × κ の選択）を全部吸収する。tangent C=0（K3181 で
verified only）は本チャートでは case 1 tangent に相当し、本恒等式から
z̃ = ±A/γ_{c₀} が即座に出る（K3181 proved 昇格の直接ルート、規約合わせが
残作業。notes §6b）。
