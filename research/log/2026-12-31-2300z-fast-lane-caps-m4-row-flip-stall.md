# 2026-12-31 2300z fast lane — caps m4 row flip/stall census (provisional K8363)

## SCOPE CLAIM (pre-publication)

- 対象: CAPS クロス除数問題 m=4 行・行 0..4 の反転点 k*(t0)(a) の停滞年構造。
- 主張 (予定):
  1. C2-ii 単一交叉: v=2 a<=400・v=3 a<=430・行 0..4 全再計算で違反 0 (有限完全列挙)。
  2. L3 停滞法 m(2)(a)=a-5-floor((a-22)/8) は [22,84] で厳密、a=85 で失敗 (m(2)(85)=72 vs 法 73) — K8331 スコープ外ターゲット「L3 全称証明」の否定的解決。真の構造は Sturmian 的。
  3. v=3 行 0 擬周期 s_i=(35i+30)//2 は i<=22 で厳密 (停滞 32..400)、i=23 で 418!=417 と初めて破綻。18 年周期は長い過渡、alpha3~17.55。
  4. v=2 行 0 の 2125z 公式 k*(0)=a-floor((a-3)/8) は [13,49] 限定、a=50 から失敗 (259 回)。
  5. 補題 ROW0-NEWTON (手証明 + 機械対照 17,325 チェック): d_k(0,v) = k!*Delta^(k-M-1)g(M+1)/(k-M-1)!、g = NumL_a(t,v)/t^(M+1)。行 0 の符号構造が g の点 M+1 における Newton 係数列の符号パターンに完全帰着。C2-ii (行 0) は「Newton 係数列は高々 1 回符号変化」と言い換え。
- 検証: verify_row_flip.py 7 ゲート 21,458 チェック ALL PASS (29.9s・決定論的・全範囲をゼロから再計算・fail-closed・stdlib only・厳密整数/Fraction)。
- 等級: 補題は全称 (手証明)。停滞法の反例・適用範囲は有限完全列挙。Sturmian 構造と alpha は観測。11x11 空盤は UNKNOWN のまま・verdicts 不消費・全行 adoption-pending scratch。
- check.py / build.py は未実行 (PC 到達不可・repo tooling への network なし)。
- 進行中: kit → K item → log full でこの claim を置き換える。
