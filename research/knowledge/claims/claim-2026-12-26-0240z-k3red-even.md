# claim 2026-12-26 0240z: k3red-even

- **status: CLOSED**
- session: 2026-12-26 0240z fastlane（K3326 push 後の同一セッション継続）
- lane: 円整数論（K3-RED M 偶数帯の完成とプログラム完全決着）

## claim

K3326 の 3 レジーム分解で最後に残ったレジーム (iii)（M 偶 & q0 奇・
repo 偶数帯）を閉じ、K3-RED プログラムを完全決着する:

1. **L-ODDGAP（全称）**: M ≡ 2 (mod 4) ⟹ 全表現が奇奇 ⟹
   類内の全 2 点間 x 距離が偶数（q0 奇は EQ-0 の対偶）。bad 形
   D_x ∈ {1,3} が強制する奇数距離 1/3 のペア（ソート済み gap
   a, b ≥ 1・X = a+b・x_p − x_q = X − D_x ∈ {±a,±b,0,±X} の
   全ケース解析）と矛盾し即死。奇数帯で 9,216 ケース分割 +
   3.2 億 solves の grind を要した Dx=3 カーネル（K3321/K3324）の
   M 偶数版が 1 行のパリティで閉じる。
2. **EVEN-REDUCE（全称）**: M ≡ 0 (mod 4) ⟹ 全表現偶偶 ⟹
   M/4-類（w0x' = w0x·2⁻¹ mod q0）への k 保存全単射。
   点 = 2×(M/4-類の点) + 一様 x-シフト δ ∈ {0,−1}
   （δ = (w0x − 2w0x')/q0）で (D, z, D_x, D_y) はすべて 2 倍。
   4 を全剥がしで M' ≡ 1 (mod 4)（K3325 で D ≥ 6）または
   M' ≡ 2 (mod 4) に帰着し D(M) = 2^j·D(M') ≥ 6·2^j。
3. **K3-RED-EVEN（合わせ技・全称）**: M 偶 ⟹ q0 奇 ⟹ RED-BAD
   適用。(0,0) = L-CONC・D_x = 0 端点形 = ENDPT（M パリティ不使用）・
   D_x ∈ {1,3} = L-ODDGAP・D_x ∈ {2,4} = XGAP（q0 | 4 / q0 | 8 不可・
   (2,2) 全偶サブケースも距離 2 で死）・D_x ≥ 5 自動。
   **M 偶の k=3 type d 類はすべて D ≥ 6**。
4. **K3-RED-FINAL（二分法）**: **D ≥ 6 ⟺ q0 奇**。
   (⟸) K3325 奇数帯 + 本項目 M 偶。(⟹) K3326 の 10 反例。
   **K3318 の予想を完全決着**。

## 結果（CLOSE 時点）

- meven census（M ≤ 2×10⁷・q0 奇 3..49・決定的・6 秒）:
  M ≡ 2 (mod 4) の k=3 類 73,246 類・idfail 0・oddgapFail 0・
  viol 0・minD 10（M=850 = 2·425・q0=3・(−2,6,0)）。
  K3320 k3d-even.json の偶数帯 minD 10 と一致。
- m4reduce census（M ≤ 2×10⁶・q0 奇 3..49）: M ≡ 0 (mod 4) の
  k=3 類 6,746 類すべてで M/4-類との厳密対応（多重集合・2 倍・
  シフト δ ∈ {0,−1}）を検証し reduceFail 0。
- 両モードとも再実行で出力の逐次一致を確認（決定的）。
- K 番号は K3327 を使用（push 直前に items/ の最新コミットで再確認）。
- K3326 item のレジーム (iii) 記述（open, minD 10 observed）を
  D ≥ 6 PROVED に更新する後続コミットを同セッションで実施。
- 11×11 空盤は UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施
  （repo checkout なし・慣例開示）。
