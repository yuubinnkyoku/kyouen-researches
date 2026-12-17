# circle-65-canon-slice-tier4x-1445z-20261217 — m=65-on-65 canon-slice65 検証電池 + tier-4x帯(4e10<e<=1e11) grind

セッション実働 14:29Z〜（開始時刻は推定。同一時間帯の並走 1430z/1500z と区別するため
1445z ラベル）。本READMEは進捗push時点の暫定版であり、セッション完了時に最終化する。

## 主張（帯の分割）

- **tier-4x帯**: 4e10 < e <= 1e11 の79軌道（plan上、e昇順で残る非whale帯の最上位）。
  h=1でnodes≈0.31e（e=5.1e10でnodes 1.46e10〜1.52e10 ≈ 340-355秒）は単一275秒窓でも
  canon-run65既定maxNodes 2.5e9でも完了不能。本セッションがcanon-slice65で攻略する。
- 並走各レーンと帯衝突なし: 1200z=2e9-5e9 / 1230z=5e9-1e10 / 1430z+1500z=whale(e>1e12)。
- 1e10-4e10の208軌道は通常窓で処理可能なため本セッションでは手を出さない。

## canon-slice65 検証電池（0830z実装の初の本格実働・第三レーン独立検証）

1430z（rep 1000）・1500z（rep 1000 + 98822）に続く第三の独立検証で、より広域:

1. **V1 全フィールド一致 7/7**: 1230z進捗pushのband3-records（tier-3 hi・67軌道・
   新鮮なground truth）から h∈{1,2,4,8} × k∈{2,3,4} 全層をカバーする7 rep
   （97554 h1k3 / 271597 h8k2 / 271598 h1k2 / 271602 h2k2 / 271624 h4k2 / 488 h2k4 /
   490 h1k4）を thresh=2e8 でスライス完走し、leaves/closed/closedMultSum/cyclic が
   公刊recordと全フィールド完全一致（h=8でmultSum=8×closed等の多重度も完全）。
2. **V2 resume 10窓**: rep 271598 を budget-ms 4000 の10中断窓+完了窓で完走、
   集計はrecordと完全一致（窓境界非依存）。
3. **V3 決定性**: rep 271602 を別ファイルに2回実行、recordファイルがbyte-identical
   （sha256 c02cbf8f…）。
4. **V4 変異 3/3 KILL**: (A) dpCount need off-by-one → root DP count検査が即発火
   (B) tailDom off-by-one → 未定義域で即crash (C) slice prefix bit反転 →
   集計leaves=0（真値2.93e8）でrecord比較が検出。
5. **V5 thresh非依存**: rep 271602 を thresh 5e7/2e8/1e9 の3値で完走、集計完全同一
   （385/192/138 slices）。
6. root DP count検査（c('')==plan e）は全repで自動発火（census/K2564との接続）。

## 進捗（本ファイルは数軌道ごとに更新・リセット耐性）

output/tier4x-records.jsonl: 完了軌道のgrind形式record（slice集計値・nodesは
done slice recordの総和・slicesはスライス数）。全軌道 cyclic 0。

