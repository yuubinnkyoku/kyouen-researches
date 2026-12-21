# k3-prelim-0010z-20261219 — k=3（m = p³u）予備調査: 定理 T3a（rung パラメータ化）+ 予想 C3（failure 判定式）

2026-12-19 高速レーン 0010z セッション（2330z 定理 F 出版の直後）。
K2643 resume「k=3 閉形式」の予備段階として、k=3 クラス（m = p³u）の
構造定理（T3a・全称）と failure 判定式の予想（C3）を確定した。

## ハイライト

1. **定理 T3a（全称・手証明+機械検証）**: m = p³u は |B| = 14・rung 4 本。
   x₁ = 2ABp²u（H₁ = (A²−B²)p²u）、x₂ = 4AB(A²−B²)pu
   （H₂ = |A⁴−6A²B²+B⁴|pu）、x₃ = |2AB(10A²B²−3A⁴−3B⁴)|u
   （H₃ = |(A²−B²)(A⁴−14A²B²+B⁴)|u）、x = 0（H₀ = p³u）。
   各列ちょうど 2 点。2549 ユニット（p ≤ 5×10⁴）で 0 不一致。
2. **予想 C3（2549/2549 で厳密検証・未証明）**: k=3 failure ⟺
   2max(x₂,x₃) ≤ min(H₀+H₁, x₁+x₃) ⟺ t = A/B ∈ (α, β)。
   α = t⁵+6t⁴+2t³−20t²+t+6 の (1, 1.5) の唯一根（1.342923・
   Sturm 検証・有理根なし）、β = √(1+2√3/3)（1.467890・x₁+x₃ = 2x₂）、
   勝者交代は x₂ = x₃（t = √(1+2√5/5) = 1.376382）。
   failure では W = D = 2max(x₂,x₃)・勝者は {−x_a, −x_b, 0, x_b, x_a}。
   **k=2（定理 F: t > 2+√5・非有界）と対照的に、k=3 の failure は
   √2 を含む有界区間に集中する**。
3. **(★)・(P3) の k=3 支持**: 2549 ユニットで (★) 違反 0・pos ≤ 2・
   w2 gap ≥ 4（最小 9662）。failure 148 件すべて W ≡ 0 mod 8
   （mod 16 は 2x₂ 側のみ・系 F1 の強化は k=3 に拡張しない）。
4. **PQ 族（m = pq・p<q）の予備観察**: n = 18・rung 5 本・
   failure 27/210（すべて W ≡ 0 mod 8）・(★) 0・pos ≤ 2。
   パラメータ化は未導出。

## 内容

- `proof.md` — T3a の手証明（Z[i] 一意分解 + 偶奇論証）と C3 の導出
  （境界多項式の導出・検証表・エピステミック状態表）。
- `scripts/k3scan.py` — 主走査。P3 族（m = p³・p ≤ P3MAX）と PQ 族
  （m = pq・q ≤ PQMAX）をガウス整数冪で点生成し、C(n,5) 総当たりで
  W/D を直接計算。T3a パラメータ化の assert 検証つき。
  `python3 k3scan.py 20000 200`（21 秒・決定的）。
- `scripts/k3analyze.py` — 予想の整数判定検証
  （W 3 候補・D 1 候補・failure 判定式・区間判定・勝者マップ）。
  k3scan.py が生成する k3prelim.json を読む。
- `scripts/k3out.py` — アウトオブサンプル検証
  （p ∈ (20000, 50000]・1424 ユニット・パラメータ化/判定式/区間/
  W=D=2max/mod 8/(★)/pos/w2 gap の全検査・10 秒）。
- `scripts/k3bounds.py` — 境界多項式の厳密検証（Sturm・有理根定理）。
  α の 5 次式は (1, 1.5) に根をちょうど 1 つ・squarefree・有理根なし。
  β/mid の 4 次式も (1, 1.5) に 1 根。H₀+H₁ = 2x₂ の 3 次式 g の根は
  β の外。
- `scripts/poly.py` — 分数係数多項式機械（failchar kit からの
  無変更コピー・Sturm 根分離・有理根定理）。
- `outputs/k3scan.log` — 主走査ログ（1125 P3 + 210 PQ ユニット）。
- `outputs/k3analyze.log` — 判定式検証ログ（1125/1125・勝者マップ）。
- `outputs/k3out.log` — アウトオブサンプルログ（1424 ユニット・違反 0）。
- `outputs/k3bounds.log` — 境界検証ログ。
- `MANIFEST-sha256` — 上記ファイルの sha256（MANIFEST 自身を除く）。

注: k3scan.py は全ユニット記録の `k3prelim.json`（約 720KB）を
scripts/ に生成するが、決定的に再生成可能なため公開ファイルからは
除外している（`python3 k3scan.py 20000 200` で再生成・
k3analyze.py はこれを入力とする）。

## 再現

```sh
python3 scripts/k3scan.py 20000 200    # 21 秒 (k3prelim.json 生成)
python3 scripts/k3analyze.py          # 1 秒 (k3prelim.json 必要)
python3 scripts/k3out.py 20000 50000  # 10 秒
python3 scripts/k3bounds.py           # 1 秒
```

すべて決定的で、2 回実行は byte-identical（検証済み）。
依存: Python 3 標準ライブラリのみ。

## 他の成果との関係

- K2643（S6/S10/D2/S10f/S10g）の m = p^k u 素数べき族の枠組みの
  k=3 段階。T3a は S10a（k=2 の rung パラメータ化）に対応。
- K2644（定理 F: k=2 failure ⟺ t > 2+√5）と対照的な C3
  （k=3 failure ⟺ t ∈ (α, β)・有界区間）。C3 の機械証明は
  failchar.py と同一方式（セル完全列挙）で閉じられる見込み
  （(α, β) 上の C(14,5) = 2002 部分集合の支配 + D = 2max）。
- K2623（failure ⟹ W ≡ 0 mod 8）は k=3 の 148 failure すべてで支持。
  系 F1 の mod 16 強化は 2x₂ 側のみで k=3 全体には拡張しない
  （2x₃ 側に W ≡ 8 mod 16 の例）。
- 長期レーン（11×11 等）への接続: なし（クラス不変量の値論）。

## エピステミック状態

- 定理 T3a: **全称・手証明 + 機械検証**（Lean 形式化は未実施）。
- 予想 C3: **予想**（2549 ユニットの厳密検証のみ・未証明）。
- 境界多項式の根構造: 全称・機械証明（Sturm）。
- (★)/(P3)/w2 gap の k=3 支持・PQ 族の観察: 有限・決定的。
- 開示: check.py/build.py 未実施（repo checkout なし・慣例開示）・
  verdicts 不消費・11×11 空盤 UNKNOWN 不変。
