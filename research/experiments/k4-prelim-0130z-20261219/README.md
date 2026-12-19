# k4-prelim-0130z-20261219 — k=4（m = p⁴u）rung パラメータ化定理 T4a + 予想 C4

共円ゲーム研究・高速レーン 0130z セッションの成果。k=3 プログラム
（K2643–K2648）の k=4 延長。

**位置づけ**:

- **定理 T4a（新規・手証明+機械検証）**: m = p⁴u のとき
  |B(m)| = 18、rung はちょうど 5 本 {0, x₁..x₄}（rung 0 は 2 点、
  他は各 4 点）、座標は c = A²−B², d = 2AB の多項式で完全決定
  （表は proof.md）。k=3 の T3a（K2645）の k=4 版。
- **予想 C4（新規・強く検証済み）**: failure ⟺ t = A/B ∈
  (1, β₄) ∪ (γ₄, δ₄)。β₄ ≈ 1.138890264606（9t⁶−53t⁴+59t²−7 の
  根）、γ₄ = √((11+4√6)/5)、δ₄ = √((5+√17)/2)。整数判定式
  (P>0∧Q<0)∨(Q>0∧R<0) つき。境界はすべて W 側交差
  （x₁=2|x₄|・x₂=2|x₄|・x₂=2x₃）で、交差多項式の機械導出と
  Sturm 根分離・有理根 0 を認証済み。全称機械証明は次セッション
  （セル完全列挙の設計は proof.md 末尾）。
- 対照: k=2 は非有界、k=3 は有界 1 区間 (α, β)、k=4 は有界 2 区間。
  failure 領域の複雑化の初例。

## 構成

- `proof.md` — T4a の主張と手証明、C4 の主張・導出・境界代数、
  検証プロトコル、エピステミックな状態表。
- `scripts/k4scan.py` — センサス本体（P4 族走査・T4a assert・
  W/D brute・集計）。
- `scripts/k4map.py` — 純 Python float モデル地図（発見専用・
  σx/σy 軌道正規化 2156 reps）。isfail/WD を他から import される。
- `scripts/k4map2.py` — 境界二分+勝者構造表示。
- `scripts/k4analyze.py` — A1–A6 整合検証（T4a 式直接計算との交叉）。
- `scripts/k4out.py` — アウトオブサンプル (2×10⁴, 5×10⁴]。
- `scripts/k4bounds.py` — 交差多項式の機械導出 + Sturm 厳密認証
  （根分離・有理根 0・順序・符号パターン）。
- `scripts/k4farey.py` — Farey 格子上の厳密整数 brute vs 判定式
  （2666 点・float 事前フィルタ+境界近傍厳密）。
- `scripts/poly.py` — 分数係数多項式機械（Sturm 根分離。
  c3-proof-0110z kit と同一・無変更）。
- `outputs/k4prelim-20000-summary.json` — センサス summary
  （全 1125 ユニット軽量+failure 119 全レコード。実体 932KB は
  sha256 参照のみ・1600z 慣例）。
- `outputs/k4prelim-1000.json` — 予備センサス（p ≤ 10³）。
- `outputs/k4map-ivs.json` / `k4map-bounds.json` — float 地図の
  区間と境界二分値（発見用・認証は k4bounds）。
- `outputs/k4farey.json` — Farey 掃引結果。
- `outputs/k4scan-log.txt` / `k4analyze-log.txt` / `k4out-log.txt` /
  `k4bounds-log.txt` — 実行ログ（K4SCAN/K4ANALYZE/K4OUT/K4BOUNDS OK）。
- `MANIFEST-sha256.txt` — sha256。

## 再現

```bash
python3 scripts/k4scan.py 20000     # センサス・決定的（byte-identical）
python3 scripts/k4map.py            # float 地図（発見用）
python3 scripts/k4map2.py           # 境界二分（発見用）
python3 scripts/k4analyze.py        # A1–A6
python3 scripts/k4out.py            # アウトオブサンプル
python3 scripts/k4bounds.py         # Sturm 厳密認証（K4BOUNDS OK）
python3 scripts/k4farey.py          # Farey 厳密掃引（K4FAREY OK）
```

依存: Python 3 標準ライブラリのみ（fractions・json・math）。
k4map2/k4farey は k4map と同じディレクトリから実行する前提。

## エピステミックな位置づけ

- **T4a は全称定理**（Z[i] UFD による手証明 + 2549 ユニットの
  機械検証）。本キットで全称を主張するのは T4a のみ。
- **C4 は予想**（conjecture・verified）: センサス+アウトオブサンプル
  2549 ユニット・Farey 2666 厳密整数点・float 地図で 0 違反。
  境界の多項式と数値は Sturm 認証済み（機械確定）だが、
  「全 t で判定式 ⟺ モデル」という全称部分は未証明。
- 計算結果を全称定理として過大主張しない。証明・有限完全列挙・
  ヒューリスティック・未完探索の区別は proof.md の状態表の通り。
- check.py / build.py 未実施（repo checkout なし・慣例開示）。
  verdicts 不消費。11×11 空盤 UNKNOWN 不変。Lean 形式化未実施。
