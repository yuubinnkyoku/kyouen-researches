# hhiclosed-1115z — h_hi 側 O(1/j) 補定数の閉形式 Λ_hi と T_hi 二次交差定数 γ_hi（K2778）

K2763 次課題3 / K2764 次課題2 をクローズした kit。bandwin-0630z が
観測した rel_hi·j の極限（−1.762 偶 / −1.381 奇・frac 依存）を
60 桁閉形式で確定した。

## 主結果

- T_hi 二次交差定数: **γ_hi = π/(2√2·S) = π/(4√(√2−1))**
  = 1.22033122553794584751261489259089047433620911704239846019121…
- **rel_hi·j → Λ_hi(frac, parity) = (γ_hi−γ)/D − 1 − κ·D − Φ/(C_step·D)**、
  D = c₀−chi0+1−frac、κ = (S+τ(√2−1))/(α*·S) = 0.24671227469601909530946359195996690909113922185031470655863…、
  Φ = 2τ²（偶）/ τ²/2（奇）。定数項 −1 は精確。
- parity gap = −(3τ²/2)/(C_step·D)（精確・frac→1 で −0.38128 = 観測 −0.381）。
- 絶対形式: m_hi·j = C_step·D + R/j + O(j⁻²)、
  R = C_step(γ_hi−γ−D) − H_hi_bb·D²/(2α*²) − Φ。
- 極限値: 偶 frac→1 = −1.761925・奇 frac→1 = −1.380643・
  奇 0.697373 = −1.461072・奇 frac→0 = −1.641487
  （bandwin 観測 −1.762/−1.381/−1.461/−1.641 を完全再現）。
- corrigendum: K2763/K2764 記録の「−1.754 偶」は j=375 の j 有限値。
  真の偶極限は −1.7619。
- 出生点精密化: x_hi = α*j+chi0−γ_hi/j+O(j⁻²)（K2756 追補2 の次項）。
  副産物: d2_hi = +γ_hi 候補 [COMPUTED]。

## ファイル

- `PROOF.md` — 導出（§0 設定・§1 T_hi 展開・§2 三恒等式・§3 交点二次化・
  §4 margin 組立・§5 検証・§6 エピステミック状態・§7 次課題）
- `hhi.py` — 検証スクリプト（60 桁 Decimal・5 mode・決定的）
- `outputs/hhi-run1.txt` — 実行ログ（ALL MODES: ALL OK）
- `outputs/hhi-run2.txt` — 決定性確認用 2 回目（run1 と byte 一致）
- `MANIFEST` — sha256 一覧

## 再現手順

```
python3 hhi.py > outputs/hhi-run1.txt   # 約 40 秒・ALL MODES: ALL OK
md5sum outputs/hhi-run1.txt outputs/hhi-run2.txt   # 7a0644804704dfb418d7453935994a18
```

## エピステミック状態

| 項目 | 状態 |
| --- | --- |
| T_hi 二次展開・γ_hi・Λ_hi・R・κ・Φ・parity gap・定数項 −1 | PROVED級導出 + 60桁 COMPUTED 検証 |
| d2_hi = +γ_hi 候補・R₂ の D 線形構造 | COMPUTED（次課題） |
| corrigendum（−1.754 → −1.7619） | COMPUTED |
| O(j⁻³) 剰余の明示定数 | 未取得 |
| 11×11 空盤 | UNKNOWN 不変・verdicts 不消費 |
| check.py / build.py | 未実施（repo checkout なし・慣例開示） |
| Lean 形式化 | 未実施 |
