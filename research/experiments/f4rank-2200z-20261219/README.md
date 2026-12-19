# f4rank-2200z: 定理 F4RANK (box_q0 > F4, 偶数 s≥6)

K2685 (2150z) §8 残課題 1 を解決。q0 族の box が F4 族に
偶数 s≥6 両分岐で厳密に勝ることを証明 (定理 F4RANK)。
定理 RANK (box_q0 > minV) と第二値法則 (second = min{minV, F4}) と合わせ、
**q0 族は偶数 s≥6 の全有理 spot で勝者にも第二値にもならない**ことが確定。

## 成果

- **定理 F4RANK [PROVED]**: s≥6 両分岐で box_q0 > F4。
  (a) ep>0: 2cos(5π/22) > 1.511 > (1+√3)sin(2π/11) > F4/M。
  (b) ep<0 s=6: Lemma D0 (差恒等式) が s=6 で θ₂ = π/4・θ₁ = 2φ に退化し
  D = 2√2M·sin(π/6−e/3)[cos(π/4)−sin(π/4−e)] > 0 (e ∈ (0, π/26])。
  (c) ep<0 s≥8: box/M > 1+√2sin(π/8) > 1.541 > 1.421 > F4/M。
- **F4 の整数形 (両分岐)**: ep>0: 4AB·N·[Re+Im]((A+Bi)^(s−2))
  (N 冪は s 非依存、(6,1) s=10 の完全列挙で second として pin)、
  ep<0: 2(A+B)·N²·Re((A+Bi)^(s−3)) (K2685 記録形と代数一致・sweep 全一致)。
- **新観察**: ep=0 境界 (非達成) で s=6 に限り box_q0 = F4 = √3·M の
  共鳴点 (D→0 と整合)。minV = 2Msin(2φ+e) が両分岐で統一。
  s=4 は両分岐で逆転 (box_q0 < F4) しスコープ s≥6 は sharp。
- **[COMPUTED]**: sweep 10310 spot (s≥6 9154 全て box>F4・box>minV、
  最小マージン 8320)、factor grid 672 点 (恒等式 maxErr < 10⁻¹⁵)、
  certify 28 項目 allOK (π・Taylor の BigInt 有理数認証)、
  enum 762 spot 完全列挙 (D < second = min{minV,F4} < third < box_q0、
  box_q0 > third は新規有限検証)。決定性 2 回バイト一致。

## ファイル

- `proof.md` — 証明 (§4 定理 F4RANK・§4.2 Lemma D0・§5 帰結・§6 認証定数)
- `scripts/model.js` — 盤面モデル (2150z kit verbatim)
- `scripts/f4rank.js` — sweep / factor / certify / enum / enummerge の 5 モード
- `outputs/*.json`, `outputs/f4-enum.jsonl` — 検証出力

## 実行方法

```bash
node scripts/f4rank.js sweep        # B<=60 A<=1200 gcd=1 偶数 s 2..30
node scripts/f4rank.js factor      # 恒等式・境界・逆転の float grid (s 4..30)
node scripts/f4rank.js certify     # 認証定数の厳密有理数検証
node scripts/f4rank.js enum 6 1 40 # s=6 完全列挙 (他: enum 8 1 40 / enum 10 1 25)
node scripts/f4rank.js enummerge   # f4-enum.jsonl -> f4-enum.json
```

依存: Node.js (BigInt 標準のみ)。

## 制約 (慣例開示)

repo checkout なし (check.py/build.py 未実施)、PC 到達不可、
11×11 空盤 UNKNOWN 不変、verdicts 不消費、手証明の形式検証未実施。
