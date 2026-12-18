# 定理 T（垂直ペア帰着）・系 (f'') 全称解決・第5反例探索なし・定理 D3（1900z + addendum-1）

fast lane 2026-12-18 1900z セッション（s11）+ addendum-1。1840z キット
（`gap8-4th-ce-orbits-1e21-1840z`・K2633）の open item **(f'')「族A クラスで
W = 2w ⟹ D ≥ 2w+4 の全称証明」を解決**し、**(a') 第5反例探索を
72 新クラス（有限・決定的）で実行して範囲内に反例なし**を確定した。
addendum-1 は **定理 D3（全 mod 8 障害）**で (f'') を Pell 面全体（族B 含む）に拡大した。

中心的な新事実は **定理 T（垂直ペア帰着・全称・初等）**: w2 クラスで
D ≤ W+2 なら、y 極値ペアは必ず同一 rung 上にあり、高さ W/2 の rung が
存在する。これにより修正予想「w2 ⟹ gap ≥ 4」が
「w2 クラスに Family V 実現（2h = W・span_rot ≤ W+2）が存在しない」ことと
**全称的に同値**（系 T'）になり、K2633 (f') の第2枝（族A）は空。
さらに **補題 D**（族A Pell 面で高さ w の rung 不在・w > 2k）が
(f'') を閉じる: 族A の W = 2w クラスはすべて D ≥ 2w+4（無限個のクラスで
修正予想成立・k・m に上限なし）。addendum-1 の **定理 D3** はこの
rung 不在を mod 8 論証だけで Pell 面全体（族B 含む・w > 2k 不要）に拡大する。

## 主張表

| # | 主張 | 種別 | 検証 |
|---|---|---|---|
| 1 | **定理 T**（垂直ペア帰着）: w2 クラスで D ≤ W+2 なら、ある rung r が h(r) = W/2（r²+(W/2)² = m²）を満たし、D 達成 5 点集合の y 極値は (r, ±W/2)。証明: W2y（1530z §10.1）→ span = range_y = W → XR（1840z §1）→ δ ≤ 2 → \|x(P+)−x(P−)\| ≡ 0 mod 4 かつ ≤ 2 → 同一 rung → 2h(r) = W | 全称・手証明・初等 | proof.md §1 + verify_fp.py B/C（含意違反 0） |
| 2 | **系 T'**（全称帰着）: 修正予想 ⟺ w2 クラスに Family V 実現が不在。K2633 (f') の第2枝（族A: W=2w ∧ D≤2w+2）は**全称的に空**（定理 T が同一 rung を強制し、隣接 rung 形状は δ ≥ 4 で排除）。1530z (S0) の「2H = W」排除条件は全チャネルで修正予想本体と同値 | 全称・手証明 | proof.md §2 |
| 3 | **補題 D**: 族A パラメータ面（k 奇 ≥ 1、w > 2k、m² = (4k²+1)(w²+4)）に高さ w の rung は存在しない。(n−kw)(n+kw) = 4k²+1 → 2kw ≤ 4k²+1 → w ≤ 2k で矛盾。コセット条件すら不要（整数解が丸ごと不在） | 全称・手証明・初等 | proof.md §3 + verify_fp.py A（252 クラス直接検査・0 件） |
| 4 | **系 (f'')**: 族A クラスで W = 2w ⟹ D ≥ 2w+4。**1840z open (f'') を解決**。等号は族A 脅威構成の完成時（既知4反例が D = 2w+4 で整合・verify_fp.py D 4/4 ok）。k・m に上限なし。addendum-1 の定理 D3 により族A/B 区別不要で **Pell 面全体**（族B 含む）に拡大（主張 9） | 全称・手証明 | proof.md §4・§7 |
| 5 | **(a') 第5反例探索: なし**。72 新クラス（k=19 列 n = 95..113 の7クラス（m ≤ 1.6e25）+ 新カラム10本36クラス（m ≤ 10²⁴）+ 既存15カラムの 10²¹→10²⁴ 延伸29クラス）すべて CE 0・W = 2w 0・gap ≥ 4。**addendum-2 で全72クラスが厳密 W/D 付き**（最小 gap 2706024412） | 機械・決定的・有限 | famA_extend2.py → famA-extend2.jsonl + census2-summary.json |
| 6 | 厳密化の経路: アラーム17クラスは min_span / span_exact・残り27クラスは addendum-2 bigexact2（span_exact 二分探索）で厳密化。交差検証: span_exact vs min_span は 1840z 厳密センサス 40/40 + bigexact2 の \|B\| ≤ 3000 の18クラス 18/18（独立アルゴリズム）。決定フラグ（W_ge/W_le/D_le4/D_le2）との不整合は72クラス全体で 0 | 機械・決定的・有限 | famA-extend2-exact.jsonl + xcheck2-bigexact2.json + proof.md §5 |
| 7 | **span_exact 交差検証**: 整数二分探索による span_exact は kyouen_lib.min_span（候補全列挙）と独立アルゴリズムで、1840z 厳密センサス40クラスと **40/40 完全一致** | 機械・決定的・有限 | famA_extend2.py xcheck |
| 8 | verify_fp.py 総合検証: 補題 D 252 クラス 0 件・Family V 候補（高さ W/2 の rung）56 w2 厳密クラスで 0・m ≤ 20000 全 6762 クラス（w2 1207）ブルート再計算で定理 T 含意違反 0・w0 gap ≤ 2 は 237 クラスすべて rung 非存在（対称弧機構・系 S' と整合・定理 T の w2 スコープが本質的であることを独立確認） | 機械・決定的・有限 | fpp-verify.json |
| 9 | **定理 D3**（addendum-1・全 mod 8 障害）: Pell 面 m² = (4k²+1)(w²+4)（k・w・m 奇）に高さ w の rung は**全称的に存在しない**。(n−kw)(n+kw) = 4k²+1 ≡ 5 (mod 8) → 2kw ≡ ±4 (mod 8) → w 偶で矛盾（w は奇）。補題 D（w > 2k が必要）を包含し族A/B 区別不要。**系 (f''-surface)**: Pell 面の任意のクラス（族B 含む）で W = 2w ⟹ D ≥ 2w+4。W = 2w に対する Family V 実現は Pell 面上で全称不在（1815z open (g)(h) の族B 側も W = 2w に限れば解決） | 全称・手証明・初等 | proof.md §7 + verify_d3.py（m ≤ 10⁶ 表面 45 クラス[族A 15・族B 30]・独立約数走査・rung 0 件・センサス 253 記録 0 件 + 並走 1915z の m ≤ 10¹² センサス 734 クラス[族A 79・族B 655] 交差検証 0 件） |

## 正誤（1840z キット README・ログの訂正）

1840z の「s=5 鎖の次カラム k=686105」は**誤り**。k=686105 は **s=29 チェーン**
（4k²+1 = 29a²）の次カラム。s=5 の次は k=1970299（s=5, a=1762289）、
s=13 の次は k=15174909（s=13, a=8417525）。本キットの NEW_COLUMNS が
正しい（10本すべて 4k²+1 = s·a² を主張表 5 の生成時に検証済み）。

## 再現

Python 3.12 のみ（外部パッケージ不要）。scripts/ から実行:

```bash
python3 famA_extend2.py k19       # k=19 列 n=95..113（7クラス）
python3 famA_extend2.py newcols  # 新カラム10本・m ≤ 1e24（36クラス）
python3 famA_extend2.py beyond   # 既存15カラム 1e21→1e24（29クラス）
python3 famA_extend2.py exact    # アラームクラスの厳密 W/D（min_span）
python3 famA_extend2.py bigexact # 大きい|B|のアラームクラス（span_exact 二分探索）
python3 famA_extend2.py bigexact2 # addendum-2: 残り全決定クラスの厳密 W/D
python3 famA_extend2.py xcheck   # span_exact vs min_span 40/40
python3 verify_fp.py             # 主張 1/3/4/8 の機械検証
python3 verify_d3.py             # 主張 9（定理 D3）の機械検証（D3CAP 環境変数で CAP 変更・既定 1e6）
python3 verify_d3.py c1915       # 1915z case D センサス（m ≤ 1e12・734クラス）との交差検証（C1915_DIR でソース指定可）
python3 summarize2.py            # census2-summary.json 再生成
python3 probe1.py                # 新カラム（次の解）の導出来歴
python3 probe2.py                # k=19 列 n=95..113 の素因数分解プローブ
```

決定性: すべて決定的（Miller-Rabin 基底固定・Pollard rho は c = 1,2,3,...）。
jsonl は append 型チェックポイント設計（load_done で再実行時に重複スキップ）。
1840z の famA-extend.jsonl / famA-extend-exact.jsonl を入力
（重複除外・xcheck 用）として outputs/ に同梱。

## ファイル

- `proof.md` — 手証明メモ（定理 T・系 T'・補題 D・系 (f'')・補題 P1–P3・
  w0 対比・検証プロトコル）
- `scripts/` — Python 9 本（famA_extend2, verify_fp, verify_d3, summarize2,
  probe1, probe2 + 依存 famA_extend, kyouen_lib）
- `outputs/` — 6 点:
  - `famA-extend2.jsonl` — 72 新クラスの決定記録（side・CE・アラーム・fib_n）
  - `famA-extend2-exact.jsonl` — 59 クラスの厳密 W/D/gap（アラーム32 + addendum-2 の27・bigexact）
  - `census2-summary.json` — 集計（sides {lt+le:18, ge:52, lt:2}・アラーム17・
    CE 0・W=2w 0・厳密45・min gap 2706024412・決定のみ27）
  - `fpp-verify.json` — verify_fp.py の全検証結果（A–D）
  - `d3-verify.json` — 定理 D3 の検証（m ≤ 10⁶ 表面 45 クラス・rung 0 件）
  - `d3-verify-c1915.json` — 1915z センサス（m ≤ 10¹²・734 クラス）との交差検証（0 件・PASS）
  - `xcheck2-bigexact2.json` — addendum-2 の18クラス（|B| ≤ 3000）min_span 交差検証 18/18
  - `famA-extend.jsonl` / `famA-extend-exact.jsonl` — 1840z キットのコピー
    （入力・xcheck 用・内容は 1840z キットが正本）
- `MANIFEST-sha256.txt` — 各ファイルの sha256（自己エントリなし）

## エピステミック状態

- 主張 1–4・9 は全称・手証明（proof.md・初等）。W2y は 1530z proof §10.1、
  XR は 1840z proof §1、補題 0 は K2623 の証明済み補題を引用
  （本キットでは再証明しない）。
- 主張 5–8 は有限・決定的列挙。範囲外（k=19 列 n > 113、m > 10²⁴、
  s=293/365/445 の最初のクラス m ≈ 2.2e24/2.0e25/1.5e26）の非存在は主張しない。
- addendum-2 により 72 新クラスはすべて厳密 W/D 付き（gap ≥ 4 は直接計算で
  証明）。span_exact は min_span と独立アルゴリズムで累計 58/58 一致
  （1840z センサス 40 + bigexact2 の 18）・決定フラグとの不整合 0。
- 11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。実行環境は scheduled task（PC 非到達）。
