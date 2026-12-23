# 自然 W(E6)-集合間の incidence operators の rank と整数 spectrum (新ゴール round 12 / 丸 342–344, 2026-12-24)

round 12 は統計・base-change から離れ、**incidence operators (Hecke 型の W-同変写像)**
の rank と singular spectrum を調べた (K3086)。10 集合の間の 11 個の自然な
incidence/overlap 行列 M について A=M^T M の全スペクトルを trace powers で厳密検証。

## K3086: incidence operators (incidence_operators.py)

- 11 maps; domain→target sizes: L→P (27→45), L→DS (27→36), S→L (72→27),
  S→P overlap (72→45), P→DS overlap (45→36), I135→P (135→45), F135→P (135→45),
  F135→L (135→27), SF432→P (432→45), SF432→L (432→27), SF432→S (432→72)。
- **rank 21 maps (image = 1 ⊕ χ20(row11); row sums constant)**:
  - L→P: spectrum **15¹, 6²⁰**, rowsum5; kernel_source χ6, kernel_target χ24。
  - L→DS: **192¹, 12²⁰**, rowsum16; kernel χ6 / χ15'。
  - S→P overlap: **1440¹, 36²⁰**, rowsum30; kernel χ6+χ15'+χ30 / χ24。
  - P→DS overlap: **2880¹, 72²⁰**, rowsum48; kernel χ24 / χ15'。
  - F135→P (flag(l,P)→ planes Q with l∈Q): **75¹, 30²⁰**, rowsum5;
    kernel dim114 / χ24。
  - SF432→P: **240¹, 96²⁰**, rowsum5; kernel dim411 / χ24。
- **full rank maps**:
  - S→L: rank27, **96¹, 36⁶, 6²⁰**, image=π_lines=1+χ6+χ20, kernel=χ15'+χ30。
  - I135→P: rank45, **3⁴⁵** (A=3I), image=π_planes, kernel dim90=χ6+χ20+χ64。
  - F135→L: rank27, **5²⁷** (A=5I); SF432→L: **16²⁷**; SF432→S: **6⁷²**。
- **検証**: 非 scalar は tr(A^k) k=1..n (=45,36,27,45,36,45,45) が提案スペクトルの
  power sum と全一致 (Newton → charpoly 一致); scalar は A=cI を直接確認;
  row sums constant; image/kernel 次元一致 — checks all True。
- 観察: 同じ target 45 でも I135→P は rank45 (full) だが F135→P, SF432→P は
  rank21 (image 1+χ20)。target が planes/DS の rank21 maps は χ24/χ15' を落とす。
- **DSH subagent incidence-verifier: PASS — no discrepancies** (report/script/results
  を repo に保存): objects 17/17, Bareiss ranks, nullities(A−λI), exact traces,
  Newton charpoly, equivariance all 11 maps on 6 generators, JSON checks 33/33,
  image=1+χ20, **14/14 structural cross-checks** (A_F135→P=5·A_L→P,
  A_SF432→P=16·A_L→P, A_S→L=16I+5·skew adjacency), negative controls。

## 検証・数値

- **844 ゲート 0 失敗** (前回 841 + INCID 3)、**521 テスト OK** (前回 518 + 3)。
- K3086 validation エラー 0。
- 新規 K: **K3086**。
- 新規 script: `incidence_operators.py`; 出力: `output/incidence_operators.{json,log}`,
  `output/run_round12_checks.log`。
- opencode deepseek/muse は free usage limit 継続; 独立検証は DSH incidence-verifier。

## 残る問い・次の方向

1. **incidence の Hecke 代数全体**: 今回 11 maps の rank/spectrum; 合成や全 W-同変
   写像の次元 (Hom_W 空間)・固有値の全体像。
2. **image が 1+χ20 に落ちる条件**: I135→P は full なのに F135→P/SF432→P は
   rank21; target の χ24 が消える理由。
3. 分布漸近 (K3085) や g45 担い手 (K3075/K3076) の続き。
4. 他 18 F3 クラス・45 接平面/72 sixers 直接カウント (K3072 拡張)。
5. E7/E8 signed rootct, Gassmann/分離能, zeta pullback, twist/H¹。

## ファイル

- `incidence_operators.py`
- `output/incidence_operators.{json,log}`,
  `output/subagent_incidence_verify_report.md` (追記予定),
  `output/run_round12_checks.log`
- K: `research/knowledge/items/K3086-incidence-operators-spectra.md`
