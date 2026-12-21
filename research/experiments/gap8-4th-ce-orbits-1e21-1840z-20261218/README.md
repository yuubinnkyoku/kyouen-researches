# 族A Pell 軌道の完全延伸（m ≤ 10²¹）・第4反例・gap-0 クラス（1840z）

fast lane 2026-12-18 1840z セッション（s11）。1815z キット
（`gap8-refutation-familyA-1815z-20261218`・K2631、addendum-7・K2632）の
族A センサス（k ≤ 11180, m ≤ 10¹⁴）を **Pell 軌道に沿って m ≤ 10²¹ まで完全延伸**し、
open item (a)「追加反例の存在が示唆される」を **第4の決定的反例で解決（存在する）**。
さらに **初の gap-0 クラス**（w0）を発見・検証し、脅威三分割定理の w2 スコープを
区切る境界例を与える。構造補題 XR・H・M1 は手証明付き（proof.md）。

## 主張表

| # | 主張 | 種別 | 検証 |
|---|---|---|---|
| 1 | **第4反例**: m = 26185229299460965 = 85·F(71)（k=19 列, w = L(71) = 688846502588399）は W = 2w = 1377693005176798 ≡ 2 mod 4・D = W+4・gap = 4 | 機械・決定的・有限 | famA_extend.py（決定チェック+min_span）+ verify_ce.py（独立総当たり・witness 付き） |
| 2 | 族A 15 本の Pell カラム（1815z の12本 + 新規 k=6119, 11691, 109801 = k>11180 を含む s=5/s=13 鎖）の **m ≤ 10²¹ の全クラスを決定**: 180 クラス（出版済64の再検証 + 新規116）、W=2w はちょうど4（すべて反例・gap ちょうど4）、他は W ≠ 2w | 機械・決定的・有限 | famA_extend.py → famA-extend.jsonl（calibrate: 出版64クラスと side・CE 完全一致） |
| 3 | 151 クラス（147 + 反例4）の厳密 W/D: **w2 クラスの gap はすべて ≥ 4**（最小4は反例のみ、次点224）→ 修正予想「w2 ⟹ gap ≥ 4」とこのセンサスで整合 | 機械・決定的・有限 | famA-extend-exact.jsonl + famA-extend.jsonl |
| 4 | **初の gap-0 クラス**: m = 72361670123381105 = 5·F(79)（k=1 列, w0）は W = D = 10324212807412336、gap = 0。最適構成は y 対称の下弧5点（(0,−m), (±a,−y₁), (±b,−y₂)）で span = range_x = 2a、span_rot = 2a（δ=0・回転は一切効かない） | 機械・決定的・有限 | verify_ce.py witness + famA-extend-exact.jsonl |
| 5 | 残り29クラスの決定のみ（|B|>810）: lt 側1クラス（W<2w）は gap ≥ 5、ge 側28クラスは D ≥ 2w+5（gap の下界は 0、三分割定理が w2 なら gap ≤ 2 を排除） | 機械・決定的・有限 | famA-extend.jsonl の decision フィールド |
| 6 | **補題 XR**（全チャネル）: span = range_y なら δ = span_rot − span ≥ \|x(P+)−x(P−)\| | 全称・手証明・初等 | proof.md §1 + xr_census.py（w2 in-zone 2832/2832 構成・違反0） |
| 7 | **補題 H**（半平面バンド）: 上半分（または下半分）に5点があり y 極値が隣接 rung なら矛盾（バンド内の B 点は高々4点） | 全称・手証明・初等 | proof.md §2（1530z の Theorem Q 象限版の半平面への一般化） |
| 8 | **脅威三分割定理**: w2 クラスの in-zone 脅威（span_rot ≤ W+6）は (i) 同一 rung 垂直対 span = 2h(r) ∈ {W, W+4}（Family V）か (ii) 隣接 rung・異符号極値 span = h(a)+h(b)（Family A）に限る。arc/other/top チャネルは追加脅威空間なし | 全称・手証明（W2y は 1530z §10.1 で証明済みを引用） | proof.md §4 + xr_census.py（20k 以下全 w2 クラス・2840 in-zone 構成・違反0） |
| 9 | **A1**（族A 全チャネル パラメータ化）: 異符号隣接 rung 極値は h(a) ≡ h(b) ≡ ±m (mod 8)（同符号、M1）、x± = σ(k·span ± 2)、4m² = (4k²+1)(span²+16)。1815z FA3（case D）のチャネル非依存化 | 全称・手証明・初等 | proof.md §5 + famv_scan_1m.py（m ≤ 10⁶ 全 348665 gap クラス: Family V 候補 0・族A margin-0 w2 は0） |
| 10 | **(f) 帰着のスコープ**: 修正予想「w2 ⟹ gap ≥ 4」⟺「w2 で Family V の 2h=W 実現が存在しない」（族A 実現は gap ちょうど4）。gap-0 クラス（#4）は w0 でスコープ外だが、三分割の w2 仮定が本質的であることを示す境界例 | 全称（w2 スコープ）・手証明 | proof.md §6 |
| 11 | 1815z addendum-7 の famAext/famAkext との交差検証: 重複29クラスの W/D が**29/29 完全一致**（Node.js 実装 vs 本キット Python 実装の独立一致） | 機械・決定的・有限 | crosscheck-1815z-addendum.json |

## 反例の構造（第4）

k=19 列（s=5, a=17、m = 85·F(n), w = L(n)）の反例は **Fibonacci 指数 n = 31, 41, 71**
（m = 85·F(31), 85·F(41), 85·F(71)）に位置する。n ≤ 91 の他の指数（3∤n の奇数）は
すべて非脅威。k=1・k=341 列（同じ s=5 鎖）には n ≤ 91/85 で反例なし。
脅威構成（witness、verify-ce-bruteforce.txt）: 垂直対を rung x₁ = 2kw+2+Δ と
x₂ = 2kw+2 に置き、極値 P+ = (2kw+2, w−4k)、P− = (2kw−2, −(w+4k))。
span = range_y = 2w = W、span_rot = W+4。

## 再現

Python 3.12 のみ（外部パッケージ不要）。scripts/ から実行:

```bash
python3 famA_extend.py calibrate   # 出版64クラス再決定 → 0 mismatch
python3 famA_extend.py extend      # 15カラム m≤1e21 完全決定（チェックポイント付き）
python3 famA_extend.py exact       # D≤2w+2 アラーム・クラスの厳密 W/D
python3 famA_extend.py exactall    # |B|≤810 全クラスの厳密 W/D
python3 verify_ce.py               # 反例4+gap-0 の独立総当たり検証（witness 表示）
python3 xr_census.py               # XR・三分割センサス（w2 ≤ 20000・全 in-zone）
python3 famv_scan_1m.py            # Family V / 族A margin-0 スキャン（m ≤ 10⁶）
python3 family_av_census.py        # 族A/V 脅威形状センサス（w2 ≤ 20000）
```

決定性: すべて決定的（乱数・時刻依存なし・Pollard rho は固定 c=1,2,3,...）。
calibrate は出版値（famA-census-wd.jsonl・K2631/32）と side・CE を照合して
mismatch 0 を確認済み。famA-extend.jsonl は append 型チェックポイント設計。

## ファイル

- `proof.md` — 手証明メモ（XR・H・M1・三分割定理・A1・(f)帰着とスコープ・gap-0 機構）
- `scripts/` — Python 7 本（famA_extend, verify_ce, xr_census, famv_scan_1m,
  family_av_census + 依存ライブラリ kyouen_lib, a4_lib）
- `outputs/` — 7 点:
  - `famA-extend.jsonl` — 180 クラスの決定記録（W/D side・CE・threat box）
  - `famA-extend-exact.jsonl` — 147 クラスの厳密 W/D/gap
  - `verify-ce-bruteforce.txt` — 反例4 + gap-0 の総当たり検証・witness
  - `crosscheck-1815z-addendum.json` — 29/29 交差一致
  - `xr-census-20000.jsonl` — XR/三分割機械検証（w2 ≤ 20000・2840 in-zone）
  - `famV-scan-1000000.jsonl` — m ≤ 10⁶ Family V/margin-0 スキャン（w2 候補0）
  - `family-av-20000.jsonl` — 族A/V 形状センサス
- `MANIFEST-sha256.txt` — 各ファイルの sha256（自己エントリなし）

## エピステミック状態

- 主張 1–5 は有限・決定的列挙（15 カラムの m ≤ 10²¹ 全クラス）。範囲外
  （m > 10²¹・s=5/s=13 鎖の次のカラム k=686105 など）の非存在は主張しない。
  k=19 列の反例の無限性・Fibonacci 指数 {31,41,71,...} の予測は open。
- 主張 6–10 は手証明（proof.md）。W2y は 1530z キット proof.md §10.1 の証明済み
  補題を引用（本キットでは再証明しない）。三分割定理の機械検証は w ≤ 20000。
- gap-0 クラス（主張 4）は w0 であり修正予想（w2 スコープ）に影響しない。
  w0 での gap-0 が既知かどうか: 本キットのセンサス範囲（族A カラム 151 厳密
  クラス）では最小・初出。repo 全体での先行例の有無は未確認（open）。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。実行環境は scheduled task（PC 非到達）。
