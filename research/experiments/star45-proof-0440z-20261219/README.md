# star45-proof-0440z-20261219 — (★)/(P3) の k=4/k=5 全称化 + 一致点センサス CC4/CC5

高速レーン 0440z。認証済み C4（c4-proof-0312z・31 ピース）・
C5（c5-proof-0415z・52 ピース）W/D 地図の上に、K2647/K2648 の
k=3 枠組み（(★)・(P3)・一致点 census）を適用した。

## 主張（すべて機械証明・全称）

- **(★)₄・(★)₅**: すべての有理 t > 1（同値にすべての k=4/k=5
  クラス）で W(t) ≠ 2|H_i(t)|（全 rung i）。W/2 は決して rung
  高さにならない。
- **(P3)₄・(P3)₅**: pos(t) = #{i : 2|H_i(t)| < W(t)} ≤ 2。
  緊密（多数の W-piece で pos = 2 を達成）。k=3 の上界 2 が
  k=4・k=5 でも維持。
- **CC4**: 有効直線上の実一致点（W(t) = 2|H_i(t)| となる実点）は
  ちょうど 10 個、すべて W-piece 内部（'w' 境界一致 0）。
- **CC5**: ちょうど 19 個 = 内部 18 + 境界 1（σ₁ = b13・failure 区間
  内部の勝者交代点・W(σ₁) = 2H₁(σ₁)・i=1・符号 +）。

## 再現

```sh
cd scripts
python3 star45.py 4   # outputs/star4-report.json・約 18 秒
python3 star45.py 5   # outputs/star5-report.json・約 105 秒
```

- 決定性: レポート JSON は fresh 2 回実行で byte 一致
  （sha256 は MANIFEST 参照）。run ログは elapsed 行のみ相違。
- 入力の walk state は原本キットから無変更転載（sha256 は
  c4/c5 各キットの MANIFEST と一致・poly.py は c3/c4/c5 共通 sha）。

## ファイル

- `scripts/star45.py` — 本体（W-piece 構築・原子根分離・(★) 有理根
  検査・CC zone 分類（gcd 同一根テスト + 厳密二分）・pos セル代表点
  （ブレークポイント間の厳密代表点・重なり時は Sturm 二分）・
  スポット brute 検査）。
- `scripts/k4/`, `scripts/k5/` — c4core/k5core2・poly・walk-state
  （無変更転載）。
- `outputs/star4-report.json` / `star5-report.json` — 機械可読報告
  （一致点 census・minpoly・認識・pos 地図・スポット統計）。
- `outputs/k4run.log` / `k5run.log` — 実行ログ。
- `proof.md` — 主張・方法・検証・結果表。
- `MANIFEST-sha256.txt` — 全ファイル sha256。

## 関連

- K2653（(★)/(P3) k=4/k=5・定理）・K2654（CC4/CC5 センサス・命題）
- 依存: K2650（C4 機械証明）・K2652（C5 機械証明）
- 対応: K2647/K2648（k=3 の (★)/(P3)・CC3）

## 追補（同セッション・POSSTRUCT）

- `scripts/posstruct.py` + `outputs/posstruct-report.json` —
  構造追補: CC4 共有多項式の ℚ 上既約性（mod-p 証明書）と
  totally real 根配置、2 点の ℚ 共役性、(P0)₄/₅（rung 0 は
  有効直線上のすべての実点で 2|H₀| > W・i=0 の一致点なし）、
  pos=2 rung ペア census、|H₀| pointwise max の有限サンプル。
  決定性確認済み（レポート byte 一致 ×2）。
