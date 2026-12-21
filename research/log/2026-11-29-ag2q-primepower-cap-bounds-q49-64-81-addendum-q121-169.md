# 2026-11-29 addendum log — q=121/125/128/169 追加境界 (K1416 拡張)

- lane: 高速レーン (fast lane)・本体 kit (82bc62bc) と同一セッションの追加分。
- addendum dir: research/experiments/ag2q-primepower-cap-bounds-q49-64-81-20261129/addendum-q121-125-128-169/
- 結果 (厳密・確定値は開放): AG/PG(2,121) 18..34・AG/PG(2,125) 18..36・
  AG(2,128) 18..32 / PG(2,128) 18..38・AG/PG(2,169) 20..43。
  下界 = field-free 補題 A/C (first-admissible-k 18/18/18/20)、上界 = greedy
  終端 witness 5 個、C census + gf_verify.py 両実装検証 5/5
  (verify_witnesses.log)。
- 体: GF(121)=F11[t]/(t²+1)・GF(125)=F5[t]/(t³+t+1)・GF(128)=F2[t]/(t⁷+t+1)・
  GF(169)=F13[t]/(t²+2)。既約性は gfcap selftest で機械証明 (4/4 field-ok)。
- 構造観察 (有限・非主張): GF(2⁷) の小さい完全cap (32×2・37) は secant 方向
  129 本中 31〜127 本しか被覆しない (偶数標数の方向被覆制限)。PG 転移 D2 には
  all_dirs witness が必須で、q128 では 38-cap が初めて全方向を被覆。
- 環境事故の開示: 本体出版後に sandbox リセットが 2 回発生し作業 tree を再構築
  (本体成果は出版済みで損失なし。再構築は published kit の scripts から行い、
  gfcap.c は main の出版版を再ビルド・q49 selftest で較正)。補題表の全 k 計算は
  q169 で O(q³) DP が重くなるため early-stop 版 (lb_early.py・判定論理は出版
  script と verbatim・最初の admissible k で停止) を使用。
- **標準11×11空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・
  S2・全closure class は全時点 UNKNOWN・verdict 不消費 (本成果もbookkeepingのみ)。**
