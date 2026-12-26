# k3pq2gap16 (2026-12-26 0805z fastlane)

## 主張（K3402 PQ2-16-DEATH・全称・手証明）

**M = p·q² の m 奇フレーム（w_A = π̄ρ̄²・w_B = qπ̄・w_C = π̄ρ²）で
k = 3 のクラスは gap-16 A ペア（|A_i − A_j| = 16 のクラス点対）を
一切持たない**。

## 証明の骨格

1. **m 奇フレームで全 rep の Re は奇**（Re(w_B) = qm・q,m 奇;
   Re(w_A) = m(r²−s²) − 2nrs・m 奇・r²−s² 奇・2nrs 偶; Re(w_C) 同様）。
   よって各 rep からのクラス点は A = ±Re(w_f) のみ
   （A = ±Im 回転は S = |Re| 奇 ≢ 0 mod 4 で除外）で **各 rep ≤ 1 点**。
   同一 rep 内の gap-16 は |2Re(w_f)| = 16 を要求するが Re 奇で死。
2. **異 rep 間の gap-16 は 6 方程式に帰着**:
   e1 = Re(w_A)−Re(w_B) = −2s(ms+nr)・e2 = Re(w_A)+Re(w_B) = 2r(mr−ns)・
   e3 = Re(w_B)−Re(w_C) = 2s(ms−nr)・e4 = Re(w_B)+Re(w_C) = 2r(mr+ns)・
   e5 = Re(w_A)−Re(w_C) = −4rsn・e6 = Re(w_A)+Re(w_C) = 2m(r²−s²)。
   gap-16 ⟺ |e_i| = 16（いずれか）。
3. **FAM-PARITY-GEN（K3395 FAM-PARITY の全 pq² フレームへの一般化）**:
   各 rep ≤ 1 点（ステップ1）より k = 3 ⟹ 3 rep すべてが異なる点を供給 ⟹
   ペア B も寄与 ⟹ S_B = |qn| ≡ 0 (mod 4) ⟹ **4 | n**（q 奇）。
4. **6 方程式の解はすべて n ≡ 2 (mod 4)**（r↔s 交換は A/C ラベル交換で
   クラス点集合不変なので WLOG s 偶・r 奇）:
   - e1/e3: |s(ms±nr)| = 8。s 奇死（|ms±nr| = 8 が奇）; |s| = 2 ⟹
     |2m±tn| = 4 ⟹ tn ≡ 2 (mod 4) ⟹ n ≡ 2 (mod 4); |s| = 4 ⟹
     |4m±tn| = 2 ⟹ tn ≡ 2 (mod 4) ⟹ n ≡ 2 (mod 4); |s| = 8 ⟹
     |ms±nr| = 1 偶で死。
   - e2/e4: |r(mr±ns)| = 8。r 奇 ⟹ |mr±ns| = 8 が奇（奇±偶）で死。
   - e5: |rsn| = 4。逆パリティ ⟹ |rs| ∈ {2,4}: |rs| = 2 ⟹
     {|r|,|s|} = {1,2}・|n| = 2 ⟹ n ≡ 2 (mod 4); |rs| = 4 ⟹ |n| = 1
     で n 偶と矛盾。
   - e6: |m(r²−s²)| = 8。m 奇 ⟹ |r²−s²| = 8 が奇（逆パリティ）で死。
5. n ≡ 2 (mod 4) はステップ 3 の 4|n と矛盾 ⟹ **k = 3 クラスに
   gap-16 なし**。∎

## 系: q0 = 4 の D ∈ {4,5} kernel 側の残る可能性

K3398 DX4-NOGAP2 で Dx = 4 ⟹ gap (4,4)/(4, b)（p,q は x 距離 4 の
ペア ⟹ gap-16 A ペア存在）。INERT-FREE-PAIR（c | 16 ⟹ c = 1 ⟹
全 split）+ FORM-REDUCTION ⟹ M ∈ {p⁵, p⁶, pq²}。本項目で pq² が死に、
**q0 = 4・kernel 側・D ≤ 5 は M ∈ {p⁵, p⁶} に帰着**。
残るは P56-16-DEATH（p⁵/p⁶ の gap-16 排除）で、これが成立てば
q0 = 4 の D ∈ {4,5} は端点側（Dx = 0）のみになる
（census: q0 = 4 の violator は B2 端点形 (2,0,3)@M=425 の 2 類のみで
kernel 側 0 と整合）。

## 検証体制

| モード | 範囲 | 期待 | 結果 |
|---|---|---|---|
| eq16 B=40 | m 奇・n 偶・\|r\|,\|s\| ≤ 40・逆パリティ | \|e_i\|=16 の解は全て n ≡ 2 mod 4 | **5,376 解・n≡2 が 5,376・n≡0 が 0・e6 は 0 解・Re 奇 0 違反** ✓ |
| eq16 B=64 | 同・≤ 64 | 同 | **9,600 解・全て n ≡ 2 mod 4** ✓ |
| cls16 B=24 | p,q 素数 1 mod 4・\|m\|,\|n\|,\|r\|,\|s\| ≤ 24・両 w0x | k=3 クラスの gap-16 は 0 | **238,080 クラス（全て k=3）・gap-16 0 件** ✓ |

決定性: eq16/cls16 とも別 cwd 再実行で byte-identical（diff 0 行）。
stdlib のみ・ネットワークなし・乱数なし。

## ファイル

- `scripts/pq2gap16.js`: eq16（6 方程式の代数掃引）/ cls16（クラス全数検査）
- `outputs/pq2gap16-eq16-40.json` / `pq2gap16-eq16-64.json`: eq16 結果
- `outputs/pq2gap16-cls16-24.json`: cls16 結果（B=16 の結果も同梱の
  `pq2gap16-cls16-16.json`）
- `MANIFEST-sha256`: 全ファイルの SHA-256

## 慣例開示

11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py は
repo checkout なしのため未実施。formReps/classPointsFromReps は
K3395 キット（k3pq2kill-0745z-20261226）の k3gap8.js と同一ロジック。
