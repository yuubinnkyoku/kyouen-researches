# q=3 直接幾何検証と K3070 独立検証 (新ゴール round 6 / 丸 328–330, 2026-12-24)

round 6 は (A) q=3 の explicit 立方曲面 4 例での zeta/L 多項式・有理直線数の直接
幾何検証 (K3072; 当初 K3071 仮番号 → 並行レーンと衝突し K3072 に再採番) と
(B) K3070 の DSH subagent 独立再計算 (stats10-verifier) を完了した。

## K3072: q=3 direct geometric check

既存の F3 witnesses (`output/f3_witness*.json`) 4 例 (classes **C4, C9, C5, C10**)
について、改めて smoothness を確認し、`census_f3.count(q, form)` で
N_3,N_9,N_27,N_81 を直接再計算 (F81 は 1 例 ~140–165 s)。t_d=(N_d−1−3^{2d})/3^d を
zeta JSON の trace_word (t_d=tr(g^d|NS)) と比較。

| witness | class | order | trace | cycle_type_27 | N3 | N9 | N27 | N81 | t_d | F3 lines | F9 lines |
|---|---|---:|---:|---|---:|---:|---:|---:|---|---:|---:|
| f3_witness.json | C4 | 4 | 3 | 4^6 1^3 | 19 | 73 | 811 | 7129 | [3,−1,3,7] | 3 | 3 |
| f3_witness_3_3.json | C9 | 3 | 1 | 3^9 | 13 | 91 | 919 | 6643 | [1,1,7,1] | 0 | 0 |
| f3_witness_4_2.json | C5 | 4 | 1 | 4^5 2^3 1 | 13 | 109 | 757 | 7129 | [1,3,1,7] | 1 | 7 |
| f3_witness_6_4_3.json | C10 | 6 | −1 | 6^4 3 | 7 | 91 | 703 | 6643 | [−1,1,−1,1] | 0 | 0 |

- **点カウント**: N_d=3^{2d}+1+3^d t_d が全 4 例・d=1..4 で一致; t_d は trace_word と一致。
- **F3 有理直線**: PG(3,3) の 40 点・130 直線を直接列挙; 各直線の 4 点で F=0 を検査
  (3 次式が 4 点で消えれば恒等 0)。直接数 3,0,1,0 が π27(C)=1-cycles 数=
  1+χ6(row3)+χ20(row11) と一致。
- **F9 有理直線**: PG(3,9) の 820 点・7462 直線を全列挙 (42.9 s); 10 点で F=0 検査。
  直接数 3,0,7,0 が π27(C²)=Σ_{m|2} m c_m と一致 (C5 の既存 f9_lines=7 とも一致)。
- script: `oddq_zeta_check.py`, `f9_lines_oddq.py`; 出力:
  `output/oddq_zeta_check.{json,log}`, `output/f9_lines_oddq.{json,log}`。
- 注意: 4/25 類のみ; q=3; d≤4; 直線数は F3/F9 のみ。45 接平面・72 sixers の直接
  幾何カウントは未実施。独立 subagent 再計算は未実施 (lead direct computation)。
- K 番号: 当初 K3071 で作成 → origin に他レーンの K3071
  (`K3071-oddq-span-t-parametrization.md`) を確認 → **K3072 に再採番**。

## K3070 独立検証 (DSH subagent stats10-verifier)

- `output/subagent_stats10_verify_report.md`, `verify_stats10.py`,
  `output/subagent_stats10_verify_results.json`: **65/65 checks pass, failures [],
  mismatches []**。
- 24 q の 3,360 直接評価 × 2 (再計算/JSON 多項式) 0 mismatch; q=2 の 36 orbit
  (322,560 forms; 30 single + 55 cross + 55 covariance) 0 mismatch; Haar 55 対;
  K3070 の全表・主要 cross 例・相関抜粋・q=2 平均が一致。
- **追加知見 (K3070 に追記)**: 有限 q (24 q) でも全 55 共分散 >0・全相関 >0。
  min covariance 5/16 at q=2 (ds–tri); min finite-q corr ≈0.218404 at q=3
  (tri–sixers); q=2 min corr ≈0.219318。
- doc nitpick 2 件 (K3070 artifact notes) を修正済み。

## 検証・数値

- **826 ゲート 0 失敗** (前回 823 + ODDQ 3)、**503 テスト OK** (前回 500 + 3)。
- K3070/K3072 の knowledge validation エラー 0。
- 新規 K: **K3072** (odd-q direct check); K3070 検証追記・nitpick 修正。
- DSH subagent: stats10-verifier (round6, 65/65 confirmed)。
- opencode deepseek/muse は round6 も free usage limit の見込み (probe せず; round5 で確認済み)。
  flint 等予備は今回は未使用。DSH subagent で代替。

## 残る問い・次の方向

1. **K3072 の独立再検証** (別コードで N/line counts; ただし F81 は重い) と
   **他 F3 クラス (残り 18 類)** への拡張、45 接平面/72 sixers の直接幾何カウント。
2. **E7/E8 の signed rootct** (Carter 表/GAP); F4/G2 は検証済み。
3. **Gassmann 同値・分離能の理論**; 72-sixers が唯一の単独分離 (10 集合中) の理由。
4. **高次モーメント / base-change 相関** E[π_S(C)π_S(C^d)]。
5. **zeta の pullback 関係** (135→45, 216→72, 432→72/36) と incidence 幾何。
6. 旧来: twist/H¹, 他 35 クラス Aut, bounds 改善。

## ファイル

- スクリプト: `oddq_zeta_check.py`, `f9_lines_oddq.py`, `verify_stats10.py`
- 出力: `output/oddq_zeta_check.{json,log}`, `output/f9_lines_oddq.{json,log}`,
  `output/subagent_stats10_verify_report.md`,
  `output/subagent_stats10_verify_results.json`, `output/run_round6_checks.log`
- K 項目: `research/knowledge/items/K3072-oddq-direct-zeta-line-check.md` (新),
  K3070 (検証追記)
