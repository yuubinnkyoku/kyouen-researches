# k3dx4nogap2 (2026-12-26 0755z fastlane)

## 主張（K3398 DX4-NOGAP2・全称・手証明）

q0 = 4・k = 3 のクラスで **D_x = 4 ⟹ x-gap は (4,4) または (4, b ≥ 4)**、
すなわち **最小 x-gap = 4**（gap-2 x ペアなし ⟹ gap-8 A ペアなし）。

対偶: q0 = 4・k = 3 で gap-8 A ペア（gap-2 x ペア）を持つクラスは
D_x ≠ 4（族では D_x ∈ {0, 2} ∪ {>10}・機械ヒストグラム）。

## 証明の骨格

1. **gap 場合分け**: EQ-GAP2（K3328: q0=4 で 2 | g・a, b ≥ 2 偶）と
   EQ-CONF（x_p − x_q ∈ {X, a, b, 0, −a, −b, −X}）で
   D_x = X − (x_p − x_q) = 4 ⟺ x_p − x_q = a + b − 4 を解くと、
   解は (a,b) = (2,4)（diff = a = 2）・(2,2)（diff = 0・p = q・X = 4）・
   (4,4)（diff = a = 4）・(4, b ≥ 6)（diff = b）のみ
   （2a+b=4・a+2b=4・2(a+b)=4 は偶 gap で全滅）。
2. **(2,4)/(2,2) は gap-2 x ペアを持つ** ⟹ ある 2 クラス点の A-gap が
   q0·2 = 8（gap-8 A ペア）。
3. **INERT-FREE-PAIR（K3330 INERT-FREE のペア一般化）**: 不活性素因数
   c = ∏q^{h_q} は全クラス点 z に q^{h_q} | z（不活性 q では q | N(z) ⟹
   q | z・v_q(N(z)) = 2h_q ⟹ v_q(z) = h_q）なので **任意の 2 点の A-gap を
   c が割り切る**。gap-8 ⟹ c | 8 ⟹ c = 1（c 奇）⟹ M 全 split。
4. **FORM-REDUCTION（K3330）**: 全 split + クラス点 A 奇・S ≡ 0 (mod 4)
   ⟹ M ≡ 1 or 9 (mod 16) ⟹ 全非軸ペア good ⟹
   k = [∏(e_p+1) − sq]/2 = 3 ⟹ ∏(e_p+1) ∈ {6,7} ⟹ M ∈ {p⁵, p⁶, pq²}。
   （K3330 の D_x = 2 仮定は gap-8 ペアの存在のみに使われていたので
   gap-8 ペアがあれば同じ結論。）
5. **P56-DEATH（K3331）**: p⁵/p⁶ は gap-8 を運ばない ⟹ 死。
6. **PQ2-FORM + FAM-PARITY（K3395）**: pq² で gap-8 ⟹ 族
   {|r|,|s|} = {2,t}・q = t²+4・|2m ± tn| = 2、k = 3 ⟹ 4 | n。
7. **族は D_x = 4 を持たない**: 族のペア間 x 差は {2, 2(tn+1), 2tn}・
   X = 2max(|tn+1|, |tn|) ≥ 8（4 | tn・tn ≠ 0）。D_x = 4 ⟺
   x_p − x_q = X − 4 だが、tn > 0 では 2tn−2 ∉ {0, ±2, ±2tn, ±2(tn+1)}
   （各候補は tn ∈ {0,1,2} か 4tn ∈ {0,2} を要求し 4|tn と矛盾）、
   tn < 0（v = |tn| ≥ 4）では 2v−4 ∉ {0, ±2, ±2(v−1), ±2v}
   （v ∈ {1,2,3} か 4v ∈ {4,6} を要求し矛盾）、p = q では
   D_x = X = 4 < 8 で矛盾。∎

よって (2,4)/(2,2) は矛盾し、D_x = 4 は (4,4)/(4, b) のみ
（最小 x-gap = 4・gap-8 A ペアなし）。

## D ∈ {4,5} 分類への帰着（次セッションへの接続）

q0 = 4・kernel 側で D ≤ 5 は EQ-LEQ5 と EQ-GAP2 から D_x ∈ {2, 4} のみ:

- D_x = 2: FAM-KILL-D11（K3395 系）で D = −z ≥ 11 ⟹ D ≤ 5 は不可。
- D_x = 4: 本項目で gap (4,4)/(4, b)・X ≥ 8 に限定され、
  D = |X − T| + 4 + D_y ≤ 5 ⟹ |X − T| ≤ 1・D_y ≤ 1。
  残るは **gap-16 A ペア領域**（(4,4)/(4,b) の A-gap 16 以上の
  INERT-FREE-PAIR は c | 16 ⟹ c = 1 ⟹ 同じ FORM-REDUCTION チェーンが
  使えるが、pq² 側の gap-16 方程式 |s(ms+nr)| = 8 は
  |s| ∈ {2,4} の 2 族があり新規解析が必要）。

端点側（D_x = 0）は K3329 が D ≤ 3 を排除済みで、D = 4, 5 の端点形
（census violator (2,0,3)@M=425 は B2 端点形）が残る。

## 検証体制

| モード | 範囲 | 期待 | 結果 |
|---|---|---|---|
| hist | 族 t ≤ 301 奇・\|n\| ≤ 6000・4\|n・k=3（452,999 類） | dx4Count = 0 | **0** ✓（ヒストグラム {0: 2999, 2: 3001, >10: 446999}） |
| gaps | 偶 gap a ≤ b ≤ 60・7 候補差の全列挙 | 解は (2,4),(2,2),(4,b) のみ | **31 解・gap2 = {(2,2),(2,4)}・他は全て a=4** ✓ |
| famdx4 | hist と同範囲・非零で exit 1 | exit 0 | **exit 0** ✓ |

決定性: hist/gaps とも別 cwd 再実行で byte-identical（diff 0 行）。
stdlib のみ・ネットワークなし・乱数なし。

## ファイル

- `scripts/dx4hist.js`: 上記 3 モード検証器
- `outputs/dx4hist-301-6000.json`: hist 結果
- `outputs/dx4gaps-60.json`: gaps 結果
- `MANIFEST-sha256`: 全ファイルの SHA-256

## 慣例開示

11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は
repo checkout なしのため未実施。族の閉形式点は K3395 キット
（k3pq2kill-0745z-20261226）の famshape.js と同一ロジック。
